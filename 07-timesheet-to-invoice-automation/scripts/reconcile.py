"""
Timesheet-to-Invoice reconciliation (VMS vs internal timesheets).

What it does, in the same order a billing analyst would:
  1. Load the VMS export, internal timesheets, rate card and POs.
  2. Normalise keys (worker + week ending).
  3. Run 8 checks on every line (duplicates, approval, missing records, hours, rate, OT split, PO).
  4. Clean lines -> invoice_lines.csv (ready to bill).  Problem lines -> exceptions.csv (on hold, with owner + action).
  5. Write an invoice summary per client per week and a KPI summary.

Run:  python reconcile.py            (reads ../data, writes ../outputs)
Only needs Python 3.9+ and pandas.
"""
from pathlib import Path
import json
import pandas as pd

BASE = Path(__file__).resolve().parent.parent
DATA, OUT = BASE / "data", BASE / "outputs"

HOURS_TOLERANCE = 0.25      # hours of difference allowed between VMS and internal timesheet
WEEKLY_OT_THRESHOLD = 40.0  # hours above this are overtime (weekly rule)

ACTIONS = {
    "DUPLICATE_ENTRY":   ("Remove duplicate line in VMS / ask client to void it", "Billing analyst"),
    "MISSING_APPROVAL":  ("Send approval reminder to client approver", "Client approver"),
    "MISSING_IN_VMS":    ("Ask client VMS admin to add or release the line", "Account manager"),
    "MISSING_INTERNAL":  ("Chase worker for internal timesheet", "Recruiter"),
    "HOURS_MISMATCH":    ("Confirm hours with worker and client approver", "Recruiter"),
    "RATE_MISMATCH":     ("Check latest SOW/rate change; correct VMS rate", "Account manager"),
    "OT_SPLIT_ERROR":    ("Ask client to re-split regular vs overtime hours", "Billing analyst"),
    "PO_MISSING":        ("Get PO number from client procurement", "Account manager"),
    "PO_OVER_LIMIT":     ("Request PO increase / change order from client", "Account manager"),
}


def load():
    vms = pd.read_csv(DATA / "vms_export.csv", dtype={"po_number": str}).fillna({"po_number": ""})
    ts = pd.read_csv(DATA / "internal_timesheets.csv")
    card = pd.read_csv(DATA / "rate_card.csv")
    pos = pd.read_csv(DATA / "purchase_orders.csv")
    return vms, ts, card, pos


def reconcile(vms, ts, card, pos):
    vms = vms.sort_values("vms_line_id").reset_index(drop=True)
    vms["key"] = vms["worker_id"] + "|" + vms["week_ending"]
    ts["key"] = ts["worker_id"] + "|" + ts["week_ending"]

    vms = vms.merge(card[["worker_id", "worker_name", "pay_rate", "bill_rate", "ot_multiplier"]]
                    .rename(columns={"bill_rate": "card_bill_rate"}), on="worker_id", how="left")
    vms = vms.merge(ts[["key", "timesheet_id", "total_hours"]].rename(columns={"total_hours": "internal_hours"}),
                    on="key", how="left")
    vms["vms_hours"] = vms["reg_hours"] + vms["ot_hours"]

    exceptions = []

    def flag(row, etype, detail, amount):
        action, owner = ACTIONS[etype]
        exceptions.append({
            "record_id": row["vms_line_id"], "source": "VMS", "client": row["client"],
            "worker_id": row["worker_id"], "worker_name": row["worker_name"], "week_ending": row["week_ending"],
            "error_type": etype, "detail": detail, "amount_on_hold": round(amount, 2),
            "suggested_action": action, "owner": owner,
        })

    # value of each line at the CONTRACT rate with the CORRECT OT split = what should be billed
    exp_reg = vms["vms_hours"].clip(upper=WEEKLY_OT_THRESHOLD)
    exp_ot = (vms["vms_hours"] - WEEKLY_OT_THRESHOLD).clip(lower=0)
    vms["correct_value"] = exp_reg * vms["card_bill_rate"] + exp_ot * vms["card_bill_rate"] * vms["ot_multiplier"]

    seen = set()
    po_left = dict(zip(pos["po_number"], pos["po_limit"] - pos["spent_before_nov"]))
    vms = vms.sort_values(["week_ending", "vms_line_id"]).reset_index(drop=True)
    status = []

    for _, r in vms.iterrows():
        amt = r["correct_value"]
        # checks run in order; the first failure puts the line on hold
        if r["key"] in seen:
            flag(r, "DUPLICATE_ENTRY", f"same worker + week already exported (cost center {r['cost_center']})", amt)
        elif r["approval_status"] != "Approved":
            flag(r, "MISSING_APPROVAL", f"status '{r['approval_status']}'", amt)
        elif pd.isna(r["internal_hours"]):
            flag(r, "MISSING_INTERNAL", "no internal timesheet for this worker + week", amt)
        elif abs(r["vms_hours"] - r["internal_hours"]) > HOURS_TOLERANCE:
            flag(r, "HOURS_MISMATCH", f"VMS {r['vms_hours']:g} h vs internal {r['internal_hours']:g} h", amt)
        elif abs(r["bill_rate"] - r["card_bill_rate"]) > 0.001:
            flag(r, "RATE_MISMATCH", f"VMS rate {r['bill_rate']:.2f} vs rate card {r['card_bill_rate']:.2f}", amt)
        elif (r["vms_hours"] > WEEKLY_OT_THRESHOLD and abs(r["ot_hours"] - (r["vms_hours"] - WEEKLY_OT_THRESHOLD)) > 0.001) \
                or (r["reg_hours"] > WEEKLY_OT_THRESHOLD):
            under = (r["vms_hours"] - WEEKLY_OT_THRESHOLD) * r["card_bill_rate"] * (r["ot_multiplier"] - 1)
            flag(r, "OT_SPLIT_ERROR", f"{r['reg_hours']:g} reg + {r['ot_hours']:g} OT; expected "
                 f"{WEEKLY_OT_THRESHOLD:g} reg + {r['vms_hours'] - WEEKLY_OT_THRESHOLD:g} OT (under-billing {under:.2f})", amt)
        elif r["po_number"] == "":
            flag(r, "PO_MISSING", "no PO number on the VMS line", amt)
        elif amt > po_left.get(r["po_number"], 0) + 0.001:
            flag(r, "PO_OVER_LIMIT", f"{r['po_number']} has {po_left.get(r['po_number'], 0):,.2f} left; line is {amt:,.2f}", amt)
        else:
            po_left[r["po_number"]] -= amt
            status.append(r["vms_line_id"])
        seen.add(r["key"])

    # internal timesheets with no VMS line at all
    vms_keys = set(vms["key"])
    names = dict(zip(card["worker_id"], card["worker_name"]))
    clients = dict(zip(card["worker_id"], card["client"]))
    rates = card.set_index("worker_id")
    for _, t in ts[~ts["key"].isin(vms_keys)].iterrows():
        rc = rates.loc[t["worker_id"]]
        reg, ot = min(t["total_hours"], WEEKLY_OT_THRESHOLD), max(t["total_hours"] - WEEKLY_OT_THRESHOLD, 0)
        amt = reg * rc["bill_rate"] + ot * rc["bill_rate"] * rc["ot_multiplier"]
        action, owner = ACTIONS["MISSING_IN_VMS"]
        exceptions.append({
            "record_id": t["timesheet_id"], "source": "Internal", "client": clients[t["worker_id"]],
            "worker_id": t["worker_id"], "worker_name": names[t["worker_id"]], "week_ending": t["week_ending"],
            "error_type": "MISSING_IN_VMS", "detail": f"{t['total_hours']:g} h submitted, no VMS line",
            "amount_on_hold": round(amt, 2), "suggested_action": action, "owner": owner,
        })

    clean = vms[vms["vms_line_id"].isin(status)].copy()
    clean["reg_amount"] = clean["reg_hours"] * clean["bill_rate"]
    clean["ot_amount"] = clean["ot_hours"] * clean["bill_rate"] * clean["ot_multiplier"]
    clean["invoice_amount"] = clean["reg_amount"] + clean["ot_amount"]
    clean["pay_cost"] = clean["reg_hours"] * clean["pay_rate"] + clean["ot_hours"] * clean["pay_rate"] * clean["ot_multiplier"]
    clean["gross_margin"] = clean["invoice_amount"] - clean["pay_cost"]
    cols = ["vms_line_id", "timesheet_id", "client", "worker_id", "worker_name", "week_ending", "cost_center", "po_number",
            "reg_hours", "ot_hours", "bill_rate", "reg_amount", "ot_amount", "invoice_amount", "pay_cost", "gross_margin"]
    clean = clean[cols].round(2)
    exc = pd.DataFrame(exceptions).sort_values(["week_ending", "error_type", "record_id"]).reset_index(drop=True)
    return clean, exc, len(vms), len(ts)


def summaries(clean, exc, n_vms, n_ts):
    inv = (clean.groupby(["client", "week_ending"], as_index=False)
           .agg(lines=("vms_line_id", "count"), hours=("reg_hours", "sum"), ot_hours=("ot_hours", "sum"),
                invoice_amount=("invoice_amount", "sum"), gross_margin=("gross_margin", "sum")))
    inv["hours"] = inv["hours"] + inv["ot_hours"]
    inv = inv.drop(columns="ot_hours").round(2)

    total_records = n_vms + int((exc["source"] == "Internal").sum())
    kpi = {
        "vms_lines": n_vms,
        "internal_timesheets": n_ts,
        "records_checked": total_records,
        "clean_lines_ready_to_bill": len(clean),
        "exception_records": len(exc),
        "touchless_rate_pct": round(100 * len(clean) / total_records, 1),
        "amount_ready_to_invoice": round(clean["invoice_amount"].sum(), 2),
        "amount_on_hold": round(exc["amount_on_hold"].sum(), 2),
        "gross_margin_ready": round(clean["gross_margin"].sum(), 2),
        "gross_margin_pct": round(100 * clean["gross_margin"].sum() / clean["invoice_amount"].sum(), 1),
        "exceptions_by_type": exc["error_type"].value_counts().sort_index().to_dict(),
    }
    return inv, kpi


def main():
    OUT.mkdir(exist_ok=True)
    vms, ts, card, pos = load()
    clean, exc, n_vms, n_ts = reconcile(vms, ts, card, pos)
    inv, kpi = summaries(clean, exc, n_vms, n_ts)
    clean.to_csv(OUT / "invoice_lines.csv", index=False)
    exc.to_csv(OUT / "exceptions.csv", index=False)
    inv.to_csv(OUT / "invoice_summary_by_client_week.csv", index=False)
    (OUT / "kpi_summary.json").write_text(json.dumps(kpi, indent=2))
    write_flow_table(exc)
    print(json.dumps(kpi, indent=2))


def write_flow_table(exc):
    """Exceptions as an Excel table named tblExceptions, so a Power Automate flow
    (Excel Online (Business) > 'List rows present in a table') can read it. Needs openpyxl."""
    try:
        from openpyxl import Workbook
        from openpyxl.worksheet.table import Table, TableStyleInfo
        from openpyxl.utils import get_column_letter
    except ImportError:
        print("openpyxl not installed - skipped exceptions_for_flow.xlsx")
        return
    wb = Workbook()
    ws = wb.active
    ws.title = "Exceptions"
    ws.append(list(exc.columns))
    for row in exc.itertuples(index=False):
        ws.append(list(row))
    ref = f"A1:{get_column_letter(len(exc.columns))}{len(exc) + 1}"
    t = Table(displayName="tblExceptions", ref=ref)
    t.tableStyleInfo = TableStyleInfo(name="TableStyleMedium2", showRowStripes=True)
    ws.add_table(t)
    wb.save(OUT / "exceptions_for_flow.xlsx")


if __name__ == "__main__":
    main()
