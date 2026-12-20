# Process Map and SOP: Timesheet-to-Invoice

![Weekly flow](../process-flow.svg)

## As-is (manual)

```mermaid
flowchart TD
    A[Worker submits timesheet<br/>internal system] --> C
    B[Client approver approves hours<br/>in the client VMS] --> C[Billing analyst downloads VMS export]
    C --> D[Copy into Excel, compare line by line<br/>with timesheets and rate card]
    D --> E{Every line matches?}
    E -- No --> F[Email recruiter / account manager / client<br/>to find the cause]
    F --> G[Wait for replies]
    G --> D
    E -- Yes --> H[Create invoice for the whole week]
    H --> I{Client accepts?}
    I -- No: rate, OT, PO or duplicate issue --> J[Invoice rejected, rework]
    J --> D
    I -- Yes --> K[Payment, DSO clock keeps running]
```

**Pain points:** every line is checked by hand; the cause of each mismatch has to be hunted down; one bad line holds the whole invoice; errors are often found by the client, not by Kestrelpoint.

## To-be (automated)

```mermaid
flowchart TD
    A[VMS export + internal timesheets<br/>saved to /data every Monday] --> B[reconcile.py runs<br/>8 checks per line]
    B --> C{Line passes all checks?}
    C -- Yes, about 91% --> D[invoice_lines.csv<br/>ready to bill]
    D --> E[Invoice clean lines next business day]
    C -- No --> F[exceptions.csv / tblExceptions<br/>type, detail, owner, action]
    F --> G[Power Automate or n8n<br/>sends each owner their list]
    G --> H[Owner fixes in VMS or confirms hours]
    H --> I[Status set to Resolved in tracker]
    I --> B
    D --> J[Power BI KPIs:<br/>touchless rate, amount on hold, by owner]
    F --> J
```

## The 8 checks (run in this order; the first failure puts the line on hold)

| # | Check | Rule | Owner if it fails |
|---|---|---|---|
| 1 | Duplicate | Same worker + week already in the export | Billing analyst |
| 2 | Approval | VMS status must be `Approved` | Client approver |
| 3 | Missing internal | VMS line has no internal timesheet | Recruiter |
| 4 | Hours | VMS hours vs internal hours differ by more than 0.25 h | Recruiter |
| 5 | Rate | VMS bill rate must equal the rate card | Account manager |
| 6 | OT split | Hours above 40 must be booked as overtime | Billing analyst |
| 7 | PO missing | Every line needs a PO number | Account manager |
| 8 | PO limit | Line value must fit in the PO's remaining balance | Account manager |
| + | Missing in VMS | Internal timesheet with no VMS line at all | Account manager |

## SOP: weekly run

**Cadence:** every Monday by 11:00 for the week that ended on Saturday.
**Inputs:** VMS export per client (CSV), internal timesheets (CSV), rate card, PO list.

| Step | Who | What | Control |
|---|---|---|---|
| 1 | Billing analyst | Save the VMS exports and the timesheet export into `/data` with the standard file names | File names and columns checked by the script on load |
| 2 | Scheduler / analyst | Run `python scripts/reconcile.py` (or let the scheduled flow run it) | Run log kept in `/outputs` |
| 3 | Billing analyst | Open `kpi_summary.json` or the dashboard; check record counts match the exports | Records checked = VMS lines + internal-only timesheets |
| 4 | Billing analyst | Send `invoice_lines.csv` to invoicing (ERP import) | Only lines with status Ready |
| 5 | Flow | Email each owner their exceptions with the suggested action | Every exception has an owner |
| 6 | Owners | Fix the cause (VMS correction, approval, PO change order, hours confirmation) | Target: approvals within 24 h, others within 2 business days (assumption) |
| 7 | Billing analyst | Mark items Resolved in the tracker; rerun the script on corrected exports | Resolved lines move to Ready on rerun |
| 8 | Billing manager | Monthly: review KPIs and audit 20 random clean lines | Sign-off recorded in the tracker |

## Rules you can change

| Setting | Where | Default |
|---|---|---|
| Hours tolerance | `HOURS_TOLERANCE` in `reconcile.py` | 0.25 h |
| Overtime threshold | `WEEKLY_OT_THRESHOLD` in `reconcile.py` | 40 h per week |
| OT multiplier | `ot_multiplier` column in the rate card | 1.5 |
| Owners and actions | `ACTIONS` in `reconcile.py` | See the table above |

> Some US states (for example California) also have daily overtime rules. If a client needs them, add a daily check before go-live.
