# Power Automate flow: send each owner their exceptions

📄 **Documented, not run in this project.** Built only from standard connectors, which Microsoft 365 business plans include.

## What it does

Every Monday after the script runs, the flow reads the exceptions table, groups it by owner and emails each owner their list with the suggested action. Client approvers get an approval reminder. A summary goes to the billing Teams channel.

## Before you start

1. `reconcile.py` writes `outputs/exceptions_for_flow.xlsx`. It holds an Excel table called **tblExceptions**.
2. Save (or sync) the `outputs` folder to OneDrive for Business or a SharePoint library.
3. Keep a small Excel table **tblOwners** (in any workbook) that maps each owner role to an email address:

| owner | email |
|---|---|
| Account manager | am.team@yourcompany.com |
| Billing analyst | billing@yourcompany.com |
| Client approver | (client approver's email) |
| Recruiter | recruiting@yourcompany.com |

## Flow steps

| # | Action (connector) | Settings |
|---|---|---|
| 1 | **Recurrence** (built-in) | Weekly, Monday, 11:30 (after the script runs at 11:00) |
| 2 | **List rows present in a table** (Excel Online (Business)) | File: `exceptions_for_flow.xlsx`, Table: `tblExceptions`. Turn on **Pagination** in Settings so all rows come back |
| 3 | **List rows present in a table** (Excel Online (Business)) | Table: `tblOwners` |
| 4 | **Apply to each** over `tblOwners` rows | |
| 4a | → **Filter array** (Data Operation) | From: rows of step 2. Condition: `owner` equals current owner |
| 4b | → **Condition** | `length(body('Filter_array'))` is greater than 0 |
| 4c | → **Create HTML table** (Data Operation) | From: Filter array output. Columns: record_id, worker_name, week_ending, error_type, detail, amount_on_hold, suggested_action |
| 4d | → **Send an email (V2)** (Office 365 Outlook) | To: current owner's email. Subject: `Billing exceptions to fix - week ending …`. Body: the HTML table plus the matching template from `email-templates.md` |
| 5 | **Filter array** | Rows where `error_type` equals `MISSING_APPROVAL` |
| 6 | **Apply to each** over step 5 | |
| 6a | → **Start and wait for an approval** (Approvals), or simply **Send an email (V2)** | Ask the client approver to approve the listed hours in the VMS |
| 7 | **Post message in a chat or channel** (Microsoft Teams) | Billing channel: number of exceptions, amount on hold, top 3 types (from `kpi_summary.json` or by counting step 2 rows) |

## Running the Python script

Power Automate cloud flows cannot run Python directly. Pick one:
- **Free:** Windows Task Scheduler runs `python reconcile.py` every Monday at 11:00 on a machine that syncs `outputs` to OneDrive.
- **Power Automate Desktop (attended):** a desktop flow with **Run DOS command** → `python C:\path\scripts\reconcile.py`. Unattended runs need the paid Power Automate Process licence ($150 per bot/month).

## Test it safely

Set every email address in `tblOwners` to your own address first. Run the flow once and check you get 4 emails (one per owner) with 45 rows in total: Account manager 18, Billing analyst 10, Recruiter 9, Client approver 8.
