# n8n alternative (self-hosted, free)

📄 **Documented, not run in this project.** Uses n8n Community Edition on your own server or PC (free; you pay only for the server).

> **n8n 2.0 and later:** the **Execute Command** node is disabled by default for security. On a server you control, set `NODES_EXCLUDE="[]"` (or list only the nodes you want to keep blocked) and restart n8n. If you prefer not to enable it, run the script with Windows Task Scheduler or cron and start the workflow at step 3.

## Nodes

| # | Node | Settings |
|---|---|---|
| 1 | **Schedule Trigger** | Every week, Monday 11:00 |
| 2 | **Execute Command** | `cd /path/to/project/scripts && python3 reconcile.py` |
| 3 | **Read/Write Files from Disk** | Read `/path/to/project/outputs/exceptions.csv` |
| 4 | **Extract from File** | Operation: Extract from CSV (first row = headers) |
| 5 | **Switch** | Route on `owner`: Account manager / Billing analyst / Client approver / Recruiter |
| 6 | **Aggregate** (one per branch) | Aggregate all items into one list |
| 7 | **Send Email** (SMTP) or **Gmail** / **Microsoft Outlook** node (one per branch) | To: that owner's address. Body: the list plus the template from `email-templates.md` |
| 8 | **Read/Write Files from Disk** + **Extract from File** (JSON) | Read `kpi_summary.json` |
| 9 | **Slack** or **Microsoft Teams** node | Post: records checked, touchless rate, amount on hold |

## Check

Point every email at yourself first. You should get 4 emails with 45 rows in total (18 / 10 / 9 / 8).
