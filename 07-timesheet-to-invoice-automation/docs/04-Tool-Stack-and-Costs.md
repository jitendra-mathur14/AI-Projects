# Tool Stack and Costs

The workflow is not tied to one tool. Each step has a free option and a paid option. Prices are list prices checked in December 2026; check the vendor page before you buy, because prices change.

**Status key:** ✅ Tested = run and checked on the dummy data · 📄 Documented = steps written from official documentation, not run in this project · 💰 Paid = needs a paid licence

| Step | Tool (free option) | Paid alternative | Status |
|---|---|---|---|
| 1. Get hours from the client | VMS export to CSV (client's VMS, e.g. SAP Fieldglass, Beeline) | VMS API integration | 📄 Exports simulated with dummy CSVs |
| 2. Get internal timesheets | Export from your timesheet / ATS system | Direct integration | 📄 Simulated with dummy CSVs |
| 3. Reconcile (8 checks) | **Python + pandas** (free) | Commercial VMS reconciliation tools | ✅ Tested: 45/45 errors caught |
| 4. Weekly tracker | **Excel** (opens in free LibreOffice too) | Excel is part of Microsoft 365 (💰) | ✅ Tested: 3,006 formulas, 0 errors |
| 5a. Run the script on a schedule | Windows Task Scheduler (free) | Power Automate Desktop unattended: Power Automate Process, $150 per bot/month 💰 | 📄 |
| 5b. Or: n8n self-hosted | n8n Community Edition (free, you pay for the server) | n8n Cloud, from about €20/month 💰 | 📄 |
| 6. Send each owner their exceptions | Power Automate cloud flow with **standard** connectors (included in Microsoft 365 business plans) | Power Automate Premium, $15 (₹1,250) per user/month, only if you add premium connectors 💰 | 📄 |
| 7. KPI dashboard | **Power BI Desktop** (free) | Power BI Pro, $14 (₹1,165) per user/month, to publish and share 💰 | 📄 Measures provided; expected values listed |
| 8. Draft reminder emails | Email templates in `automation/email-templates.md` (free) | AI drafting with Copilot or Claude 💰 (optional) | 📄 |

## Fully free route

Python + Excel/LibreOffice + Windows Task Scheduler + Outlook rules or n8n Community Edition + Power BI Desktop (local only).

## Typical company route

Python on a shared server + Power Automate standard connectors (already in Microsoft 365) + Power BI Pro for the billing manager and team.

## Notes found while checking

- **Power Automate:** Microsoft 365 business plans include cloud flows with standard connectors only. The connectors used in this flow (Excel Online (Business), Office 365 Outlook, Approvals, Microsoft Teams) are listed by Microsoft as **standard**.
- **n8n 2.0 and later:** the **Execute Command** node (used to run the Python script) is disabled by default for security. To use it on your own server, set the environment variable `NODES_EXCLUDE="[]"` (or list only the nodes you still want blocked) and restart n8n. Only do this on a server you control.
- **Power BI:** Desktop is free for building reports. Sharing a report with others needs Pro (or a Premium capacity).

## Sources

- Power Automate pricing: https://www.microsoft.com/power-platform/products/power-automate/pricing
- Power BI pricing: https://www.microsoft.com/power-platform/products/power-bi/pricing
- Excel Online (Business) connector (standard): https://learn.microsoft.com/connectors/excelonlinebusiness/
- Approvals connector (standard): https://learn.microsoft.com/connectors/approvals/
- n8n deployment options: https://docs.n8n.io/choose-how-to-use-n8n
