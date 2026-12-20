# Business Case and KPIs

All figures come from the dummy data (4 billing weeks, Nov 2026, USD). Time and cost figures are **estimates** built from the assumptions in the tracker's **Inputs** sheet. Change those cells and the numbers update.

## Result of the automated run

| KPI | Value |
|---|---|
| Records checked | 484 (479 VMS lines + 5 timesheets missing from the VMS) |
| Ready to bill (touchless) | 439 lines, **90.7%** |
| On hold (exceptions) | 45 records |
| Amount ready to invoice | $627,153.08 |
| Amount on hold | $69,226.60 (9.9% of the total value) |
| Gross margin on ready lines | $212,842.08 (33.9%) |
| Planted errors caught | **45 of 45, 0 false flags** |

## Exceptions by type

| Error type | Count | Amount on hold | Owner |
|---|---|---|---|
| Hours mismatch | 9 | $13,506.60 | Recruiter |
| Missing approval | 8 | $12,061.95 | Client approver |
| Rate mismatch | 7 | $9,450.00 | Account manager |
| OT booked as regular | 6 | $9,906.45 | Billing analyst |
| Missing in VMS | 5 | $7,360.00 | Account manager |
| Duplicate entry | 4 | $6,905.60 | Billing analyst |
| PO missing | 3 | $4,636.00 | Account manager |
| PO over limit | 3 | $5,400.00 | Account manager |
| **Total** | **45** | **$69,226.60** | |

**What these errors would have cost if they had been billed as exported:**
- **Duplicates:** $6,905.60 billed twice. The client would reject the invoice.
- **Overtime booked as regular time:** $482.15 under-billed (the 0.5× OT premium on 6 lines).
- **Wrong VMS rates:** $300.00 over-billed on 3 lines and $320.00 under-billed on 4 lines.
- **PO over limit / missing PO:** $10,036.00 in lines most VMS platforms would reject.

## Manual vs automated (per 4-week month)

| | Manual | Automated | Change |
|---|---|---|---|
| Checking hours | 24.2 | 1.0 | −23.2 |
| Exception hours | 18.75 | 7.5 | −11.25 |
| **Total analyst hours** | **42.95** | **8.5** | **−34.45 (−80%)** |
| Analyst cost at $30/h | $1,288.50 | $255.00 | −$1,033.50 |
| Days from week end to invoice | 5 | 1 | −4 |

**Assumptions:** 3 min to check each record by hand; 25 min to investigate each exception by hand; 15 min a week to run and review the automation; 10 min per exception once the script names the cause and owner; $30/h loaded analyst cost. Days to invoice assume the client accepts partial invoices for clean lines.

The bigger benefit is cash: about $157k of invoices a week going out four days sooner, with fewer rejections.

## KPI definitions

| KPI | Formula | Target |
|---|---|---|
| Touchless rate | Ready lines ÷ records checked | ≥ 85% |
| Exception rate | Exceptions ÷ records checked | ≤ 15% |
| Amount on hold % | On hold ÷ (ready + on hold) | ≤ 10% |
| Error catch rate (test) | Planted errors caught ÷ planted errors | 100% |
| False flag rate (test) | Flags not in the answer key ÷ flags | 0% |
| Exceptions resolved within SLA | Resolved on time ÷ exceptions | ≥ 90% |
| Days week end → invoice | Invoice date − week-ending date | ≤ 1 business day |
| Analyst hours per month | From the tracker's Business_Case sheet | −75% vs baseline |

## How success is proved

1. **It works:** `test_reconcile.py` compares the script's exceptions with `answer_key_planted_errors.csv`. The script never reads the answer key. Result: PASS (45/45 caught, 0 false flags, 0 clean lines with a wrong rate or OT split).
2. **It is worth it:** the before/after table above, and the KPIs tracked weekly in the dashboard.
