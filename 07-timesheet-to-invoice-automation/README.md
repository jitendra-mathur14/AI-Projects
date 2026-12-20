# Timesheet-to-Invoice Automation: Catch Billing Errors Before the Client Does

**A staffing firm can't bill until the client's VMS hours match its own timesheets. This project automates that weekly check: 484 records checked, 45 billing errors caught, and 90.7% of lines ready to invoice with no human touch.**

Staffing firms bill clients from the hours approved in the client's Vendor Management System (VMS). Before invoicing, a billing analyst compares that export line by line with the workers' own timesheets and the contract rate card. The two rarely agree: rates change late, overtime gets booked as regular time, approvers forget to approve, and lines go missing or appear twice. Because clients usually want every timesheet for the week on one invoice, one bad line holds up the whole bill.

## How it works

![Timesheet-to-invoice automation flow](process-flow.svg)

Every week, three files go in: the client's VMS export, the workers' own timesheets, and the rate card with purchase orders. A Python script runs 8 checks on every line. Clean lines go straight to invoicing. Every problem line goes on hold with its error, its owner and the fix written out, and the owner gets an email. Once the owner fixes it, the next run checks the line again and moves it to billing. Power BI tracks both paths.

## What's in this folder

| File | What it is |
|---|---|
| [`process-flow.svg`](process-flow.svg) | The workflow diagram above |
| [`Timesheet-to-Invoice-Tracker.xlsx`](Timesheet-to-Invoice-Tracker.xlsx) | Weekly tracker: VMS lines, exceptions with owners, invoice summary, KPIs and a manual-vs-automated business case (all formulas; edit the yellow input cells) |
| [`scripts/reconcile.py`](scripts/reconcile.py) | The automation: runs 8 checks on every line and splits them into ready-to-bill and on-hold |
| [`scripts/test_reconcile.py`](scripts/test_reconcile.py) | Proof test: compares what the script caught with the answer key |
| [`scripts/generate_dummy_data.py`](scripts/generate_dummy_data.py) | Rebuilds the dummy data, with the planted errors (same result every run) |
| [`data/`](data/) | VMS export, internal timesheets, rate card, purchase orders, and the answer key of 45 planted errors |
| [`outputs/`](outputs/) | What the script produces: invoice lines, exceptions, invoice summary, KPIs, and an Excel table for Power Automate |
| [`docs/01-Project-Charter.md`](docs/01-Project-Charter.md) | Objectives, scope, RACI, timeline, risks |
| [`docs/02-Process-Map-and-SOP.md`](docs/02-Process-Map-and-SOP.md) | As-is vs to-be process maps, the 8 checks, the weekly SOP |
| [`docs/03-Business-Case-and-KPIs.md`](docs/03-Business-Case-and-KPIs.md) | Results, cost of each error type, before vs after, KPI definitions |
| [`docs/04-Tool-Stack-and-Costs.md`](docs/04-Tool-Stack-and-Costs.md) | Every tool, free vs paid, with current prices and what was tested |
| [`automation/`](automation/) | Power Automate flow steps, n8n alternative, and email templates for each owner |
| [`powerbi/`](powerbi/) | DAX measures (with expected values) and a Power BI build guide |
| [`requirements.txt`](requirements.txt) | Python packages: pandas, openpyxl |

**To download a file:** click it, then click the download button (↓) at the top right.

> **The data is fictional.** Kestrelpoint Staffing and its clients (Orvanta Logistics, Medivale Health Systems, Brightforge Manufacturing) are made-up companies. 120 workers, 4 billing weeks (Nov 2026), amounts in USD.

## Results

| KPI | Value |
|---|---|
| Records checked | 484 (479 VMS lines + 5 timesheets missing from the VMS) |
| Ready to bill, no human touch | 439 lines (**90.7%**) |
| On hold for a fix | 45 records |
| Amount ready to invoice | $627,153.08 |
| Amount on hold | $69,226.60 |
| Planted errors caught | **45 of 45, 0 false flags** |

| Error caught | Count | Who fixes it |
|---|---|---|
| Hours don't match | 9 | Recruiter |
| Not approved yet | 8 | Client approver |
| Wrong bill rate in VMS | 7 | Account manager |
| Overtime booked as regular time | 6 | Billing analyst |
| Timesheet missing from VMS | 5 | Account manager |
| Same hours exported twice | 4 | Billing analyst |
| PO missing | 3 | Account manager |
| PO over its limit | 3 | Account manager |

**Manual vs automated (per month, estimate):** 42.95 → 8.5 analyst hours (**−80%**), and clean lines invoiced 1 day after week end instead of 5. The assumptions behind these figures are in the tracker's **Inputs** sheet; change them to match your team.

## What was tested and what wasn't

| Part | Status |
|---|---|
| Python reconciliation + proof test | ✅ Run on the dummy data: PASS |
| Excel tracker | ✅ All 3,006 formulas recalculated with 0 errors; totals match the script |
| Power Automate flow, n8n workflow | 📄 Steps written from official docs, not run here |
| Power BI measures | 📄 Not run here; expected values given so you can check your build |
| Paid tools | 💰 Marked in [`docs/04-Tool-Stack-and-Costs.md`](docs/04-Tool-Stack-and-Costs.md); a free route exists for every step |

## Two ways to use it

### Option A: Open the finished files

1. Download `Timesheet-to-Invoice-Tracker.xlsx` and open it in Excel (or free LibreOffice).
2. Start with **KPIs**, then **Exceptions** (who fixes what) and **Business_Case**.
3. Change the yellow cells in **Inputs** to your own times and costs.

### Option B: Run the automation yourself

1. Install Python 3.9+, then: `pip install -r requirements.txt`
2. Download the `data` and `scripts` folders, keeping the same folder layout.
3. Run:
   ```
   cd scripts
   python reconcile.py
   python test_reconcile.py
   ```
4. You should see `RESULT: PASS`, and fresh files in `outputs/`.
5. Add the notifications ([`automation/`](automation/)) and the dashboard ([`powerbi/`](powerbi/)).

## The logic

```
For every VMS line (in week order), the first failed check puts it on hold:
 1. Duplicate        same worker + week already exported
 2. Approval         status must be "Approved"
 3. Missing internal no internal timesheet for that worker + week
 4. Hours            |VMS hours - internal hours| > 0.25
 5. Rate             VMS bill rate must equal the rate card
 6. OT split         hours above 40 must be booked as overtime (1.5x)
 7. PO missing       PO number must be filled
 8. PO limit         line value must fit in the PO's remaining balance
Plus: internal timesheets with no VMS line at all -> "Missing in VMS"

Invoice amount = reg hours x bill rate + OT hours x bill rate x 1.5
Touchless rate = ready lines / records checked
```
