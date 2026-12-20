# Project Charter: Timesheet-to-Invoice Automation

**Company:** Kestrelpoint Staffing (fictional) · **Function:** Billing / Finance Operations · **Version:** 1.0, Dec 2026

## 1. Background

Kestrelpoint places about 120 contract workers with three clients. Each client approves hours in its own Vendor Management System (VMS). Before Kestrelpoint can bill, a billing analyst downloads each VMS export and checks it line by line against the workers' own timesheets and the contract rate card in Excel.

The two sources rarely agree on the first pass. Rates change late, overtime gets booked as regular time, approvers forget to approve, and lines go missing or appear twice. Because most clients want every timesheet for the week on one invoice, one problem line holds up the whole invoice. Invoices go out late, some get rejected, and cash comes in later than it should.

## 2. Problem statement

Weekly reconciliation is manual, slow (about 43 analyst hours a month) and catches errors late. Errors that slip through become rejected or disputed invoices.

## 3. Objectives (measurable)

| # | Objective | Target | Result on the dummy data |
|---|---|---|---|
| 1 | Catch every rule break before the invoice goes out | 100% of planted errors, 0 false flags | 45 of 45 caught, 0 false flags |
| 2 | Raise the share of lines that need no human touch | ≥ 85% touchless | 90.7% |
| 3 | Cut analyst hours on reconciliation | ≥ 75% fewer hours | 80% fewer (42.95 → 8.5 h a month, estimate) |
| 4 | Invoice clean lines faster | Next business day after week end | 1 day (from 5), assumption |
| 5 | Give every exception an owner and an action | 100% routed | 45 of 45 routed |

## 4. Scope

**In scope**
- Weekly VMS export vs internal timesheet reconciliation for 3 clients
- 8 checks: duplicates, approval status, missing lines (both sides), hours, bill rate, overtime split, PO missing, PO over limit
- Ready-to-bill invoice lines, exception list with owner and action, invoice summary, KPIs
- Exception notifications (Power Automate or n8n) and a Power BI KPI dashboard

**Out of scope**
- Payroll processing and pay-rate checks
- Posting invoices into the ERP (the output is an import-ready file)
- Changing client VMS settings
- State-specific daily overtime rules (the weekly 40-hour rule is used; see the SOP)

## 5. Deliverables

| Deliverable | File |
|---|---|
| Reconciliation script + proof test | `scripts/reconcile.py`, `scripts/test_reconcile.py` |
| Dummy data + answer key | `data/` |
| Weekly tracker (Excel) | `Timesheet-to-Invoice-Tracker.xlsx` |
| Process map + SOP | `docs/02-Process-Map-and-SOP.md` |
| Business case + KPIs | `docs/03-Business-Case-and-KPIs.md` |
| Tool stack + costs | `docs/04-Tool-Stack-and-Costs.md` |
| Notification flow (Power Automate / n8n) | `automation/` |
| Power BI measures + build guide | `powerbi/` |

## 6. Stakeholders and roles (RACI)

| Activity | Billing analyst | Billing manager (sponsor) | Account managers | Recruiters | Client approvers | IT / automation |
|---|---|---|---|---|---|---|
| Run weekly reconciliation | **R** | A | I | I | | C |
| Fix duplicates, OT splits | **R** | A | | | C | |
| Fix rate and PO issues | C | A | **R** | | C | |
| Confirm disputed hours | C | A | | **R** | C | |
| Approve pending time | | I | C | | **R** | |
| Maintain script and flow | C | A | | | | **R** |

R = Responsible, A = Accountable, C = Consulted, I = Informed

## 7. Timeline (6 weeks)

| Week | Phase | Output |
|---|---|---|
| 1 | Discover | As-is map, baseline hours and error counts |
| 2 | Design | Matching rules, tolerance, exception owners, to-be map |
| 3 | Build | Script, tracker, notification flow |
| 4 | Test | Planted-error test passes; parallel run with the manual process |
| 5 | Pilot | One client live; daily check-ins |
| 6 | Roll out | All 3 clients; dashboard live; SOP signed off |

## 8. Risks and mitigations

| Risk | Impact | Mitigation |
|---|---|---|
| VMS export format changes | Script fails or mis-reads columns | Column check at load; alert on failure |
| Rate card out of date | False rate flags | Rate card owned by account managers; updated within 1 day of any SOW change |
| Client requires daily overtime (e.g. some US states) | OT under-billing missed | Make the OT rule configurable per client before go-live |
| Partial invoicing not allowed by a client | "Bill clean lines next day" not possible | Agree with each client; otherwise hold until exceptions clear |
| Over-trust in automation | Real issues slip through | Monthly sample audit of 20 clean lines |

## 9. Assumptions

- Hours in the VMS export are the client's approved hours.
- The rate card is the source of truth for bill rates.
- Overtime = hours above 40 in a week, billed at 1.5×.
- Time estimates in the business case are assumptions, editable in the tracker's **Inputs** sheet.

## 10. Sign-off

| Role | Name | Date |
|---|---|---|
| Sponsor (Billing manager) | | |
| Finance controller | | |
| IT / automation lead | | |
