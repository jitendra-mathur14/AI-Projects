"""
Generate fictional dummy data for the Timesheet-to-Invoice (VMS reconciliation) case.

Company: Kestrelpoint Staffing (fictional). Clients are fictional too.
Output (in ../data):
  rate_card.csv            one row per placed worker (pay rate, bill rate, PO)
  purchase_orders.csv      client POs with spend limits
  vms_export.csv           client-approved hours exported from the client VMS
  internal_timesheets.csv  hours the workers submitted in Kestrelpoint's own system
  answer_key_planted_errors.csv   every error planted on purpose (used to test the script)

Run:  python generate_dummy_data.py
The random seed is fixed, so every run produces exactly the same files.
"""
import csv
import random
from pathlib import Path

SEED = 42
DATA = Path(__file__).resolve().parent.parent / "data"
WEEKS = ["2026-11-07", "2026-11-14", "2026-11-21", "2026-11-28"]  # week-ending Saturdays

CLIENTS = {
    "Orvanta Logistics":       {"code": "ORV", "workers": 50, "roles": [("Warehouse Associate", 17, 25.5), ("Forklift Operator", 20, 29.0), ("Shift Lead", 24, 37.2)]},
    "Medivale Health Systems": {"code": "MED", "workers": 40, "roles": [("Medical Coder", 28, 43.4), ("Patient Access Rep", 19, 27.5), ("IT Support Analyst", 32, 49.6)]},
    "Brightforge Manufacturing": {"code": "BRF", "workers": 30, "roles": [("Machine Operator", 21, 30.45), ("QA Inspector", 23, 34.5), ("Maintenance Tech", 30, 45)]},
}
FIRST = ["Aarav", "Maya", "Liam", "Sofia", "Noah", "Zara", "Ethan", "Priya", "Lucas", "Amara", "Mason", "Leah", "Kabir", "Nina",
         "Owen", "Ira", "Ryan", "Tara", "Diego", "Anya", "Caleb", "Meera", "Jonah", "Elena", "Rohan", "Grace", "Isaac", "Sana"]
LAST = ["Patel", "Garcia", "Nguyen", "Kim", "Okafor", "Silva", "Reyes", "Shah", "Brooks", "Mehta", "Lopez", "Chen", "Hughes",
        "Rao", "Turner", "Ali", "Evans", "Joshi", "Foster", "Das", "Morgan", "Iyer", "Bennett", "Kapoor"]

OT_MULT = 1.5


def r2(x):
    return round(x + 1e-9, 2)


def main():
    rnd = random.Random(SEED)
    DATA.mkdir(parents=True, exist_ok=True)

    # ---------- rate card + POs ----------
    workers, pos = [], []
    wid = 1001
    for client, cfg in CLIENTS.items():
        code = cfg["code"]
        # one main PO per client with a large limit
        main_po = f"PO-{code}-2026-01"
        pos.append({"po_number": main_po, "client": client, "po_limit": 0, "spent_before_nov": 0})
        for i in range(cfg["workers"]):
            role, pay, bill = rnd.choice(cfg["roles"])
            workers.append({
                "worker_id": f"W{wid}",
                "worker_name": f"{rnd.choice(FIRST)} {rnd.choice(LAST)}",
                "client": client,
                "job_title": role,
                "pay_rate": pay,
                "bill_rate": bill,
                "ot_multiplier": OT_MULT,
                "po_number": main_po,
                "cost_center": f"{code}-CC{rnd.randint(1, 4)}",
            })
            wid += 1

    # a small, separate PO for 3 Brightforge maintenance contractors -> will run out in the last week
    small_po = "PO-BRF-2026-07"
    brf_workers = [w for w in workers if w["client"] == "Brightforge Manufacturing"]
    small_po_workers = brf_workers[:3]
    for w in small_po_workers:
        w["po_number"] = small_po
        w["job_title"], w["pay_rate"], w["bill_rate"] = "Maintenance Tech", 30, 45
        w["cost_center"] = "BRF-CC9"

    # ---------- hours per worker per week ----------
    lines = []  # dicts with internal + vms values
    for week in WEEKS:
        for w in workers:
            p = rnd.random()
            if w["po_number"] == small_po:
                total = 40.0           # keep the small-PO workers simple and clean
            elif p < 0.15:
                total = rnd.choice([42, 44, 45, 46, 48, 50])   # overtime week
            elif p < 0.25:
                total = rnd.choice([24, 28, 32, 36])            # part week
            else:
                total = 40.0
            lines.append({"w": w, "week": week, "total": float(total)})

    # ---------- build clean records ----------
    vms, internal = [], []
    for n, ln in enumerate(lines, start=1):
        w, total = ln["w"], ln["total"]
        reg, ot = min(total, 40.0), max(total - 40.0, 0.0)
        vms.append({
            "vms_line_id": f"VMS-{n:05d}",
            "client": w["client"],
            "worker_id": w["worker_id"],
            "week_ending": ln["week"],
            "cost_center": w["cost_center"],
            "reg_hours": reg,
            "ot_hours": ot,
            "bill_rate": w["bill_rate"],
            "approval_status": "Approved",
            "po_number": w["po_number"],
        })
        internal.append({
            "timesheet_id": f"TS-{n:05d}",
            "worker_id": w["worker_id"],
            "week_ending": ln["week"],
            "total_hours": total,
            "submitted_by": "Worker",
        })

    # ---------- plant errors (one error per line, never on the small-PO workers) ----------
    key = []
    used = set()
    small_ids = {w["worker_id"] for w in small_po_workers}
    eligible = [i for i, v in enumerate(vms) if v["worker_id"] not in small_ids]

    def pick(cond=lambda i: True):
        while True:
            i = rnd.choice(eligible)
            if i not in used and cond(i):
                used.add(i)
                return i

    # 1) hours mismatch: worker says more/less than the client approved
    for _ in range(9):
        i = pick()
        delta = rnd.choice([-8, -4, -2, 2, 4, 6, 8])
        internal[i]["total_hours"] = max(vms[i]["reg_hours"] + vms[i]["ot_hours"] + delta, 0)
        key.append({"record_id": vms[i]["vms_line_id"], "error_type": "HOURS_MISMATCH",
                    "detail": f"internal {internal[i]['total_hours']} vs VMS {vms[i]['reg_hours'] + vms[i]['ot_hours']}"})

    # 2) bill rate in VMS differs from the contract rate card
    for _ in range(7):
        i = pick()
        card = vms[i]["bill_rate"]
        vms[i]["bill_rate"] = r2(card + rnd.choice([-4, -2.5, -1.5, 1.5, 2, 3.5]))
        key.append({"record_id": vms[i]["vms_line_id"], "error_type": "RATE_MISMATCH",
                    "detail": f"VMS {vms[i]['bill_rate']} vs card {card}"})

    # 3) overtime booked as regular time (client pays less than it owes)
    for _ in range(6):
        i = pick(lambda i: vms[i]["ot_hours"] > 0)
        vms[i]["reg_hours"] = vms[i]["reg_hours"] + vms[i]["ot_hours"]
        vms[i]["ot_hours"] = 0.0
        key.append({"record_id": vms[i]["vms_line_id"], "error_type": "OT_SPLIT_ERROR",
                    "detail": f"{vms[i]['reg_hours']} h all booked as regular"})

    # 4) client approver has not approved yet
    for _ in range(8):
        i = pick()
        vms[i]["approval_status"] = "Pending Approval"
        key.append({"record_id": vms[i]["vms_line_id"], "error_type": "MISSING_APPROVAL", "detail": "status Pending Approval"})

    # 5) PO number missing on the VMS line
    for _ in range(3):
        i = pick()
        vms[i]["po_number"] = ""
        key.append({"record_id": vms[i]["vms_line_id"], "error_type": "PO_MISSING", "detail": "blank PO"})

    # 6) worker submitted a timesheet but the line is missing from the VMS export
    missing = []
    for _ in range(5):
        i = pick()
        missing.append(i)
        key.append({"record_id": internal[i]["timesheet_id"], "error_type": "MISSING_IN_VMS",
                    "detail": f"{internal[i]['worker_id']} week {internal[i]['week_ending']}"})

    # 7) the same hours exported twice under a different cost center
    dups = []
    next_id = len(vms) + 1
    for _ in range(4):
        i = pick()
        d = dict(vms[i])
        d["vms_line_id"] = f"VMS-{next_id:05d}"
        cc_num = int(d["cost_center"][-1])
        d["cost_center"] = d["cost_center"][:-1] + str(cc_num % 4 + 1)
        next_id += 1
        dups.append(d)
        key.append({"record_id": d["vms_line_id"], "error_type": "DUPLICATE_ENTRY",
                    "detail": f"duplicates {vms[i]['vms_line_id']}"})

    vms_final = [v for k, v in enumerate(vms) if k not in set(missing)] + dups

    # ---------- PO limits ----------
    def line_value(v, ot_mult=OT_MULT):
        return v["reg_hours"] * v["bill_rate"] + v["ot_hours"] * v["bill_rate"] * ot_mult

    for po in pos:
        total = sum(line_value(v) for v in vms_final if v["po_number"] == po["po_number"])
        po["spent_before_nov"] = round(rnd.uniform(150000, 400000), -3)
        po["po_limit"] = round(po["spent_before_nov"] + total * 1.5, -3)   # plenty of headroom

    # small PO: weeks 1-3 fit, every week-4 line breaches the limit
    small_lines = [v for v in vms_final if v["po_number"] == small_po]
    first3 = sum(line_value(v) for v in small_lines if v["week_ending"] != WEEKS[-1])
    spent_before = 20000.0
    pos.append({"po_number": small_po, "client": "Brightforge Manufacturing",
                "po_limit": spent_before + first3 + 500.0,  # 500 left < any single line (1,800)
                "spent_before_nov": spent_before})
    for v in small_lines:
        if v["week_ending"] == WEEKS[-1]:
            key.append({"record_id": v["vms_line_id"], "error_type": "PO_OVER_LIMIT",
                        "detail": f"{small_po} has 500.00 left, line is {line_value(v):.2f}"})

    # ---------- write ----------
    def write(name, rows, fields):
        with open(DATA / name, "w", newline="", encoding="utf-8") as f:
            wr = csv.DictWriter(f, fieldnames=fields)
            wr.writeheader()
            wr.writerows(rows)

    write("rate_card.csv", workers, list(workers[0].keys()))
    write("purchase_orders.csv", pos, ["po_number", "client", "po_limit", "spent_before_nov"])
    write("vms_export.csv", vms_final, list(vms[0].keys()))
    write("internal_timesheets.csv", internal, list(internal[0].keys()))
    key.sort(key=lambda r: (r["error_type"], r["record_id"]))
    write("answer_key_planted_errors.csv", key, ["record_id", "error_type", "detail"])

    print(f"workers {len(workers)} | VMS lines {len(vms_final)} | internal timesheets {len(internal)} | planted errors {len(key)}")


if __name__ == "__main__":
    main()
