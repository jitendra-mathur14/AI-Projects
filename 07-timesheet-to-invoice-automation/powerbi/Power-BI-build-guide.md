# Power BI build guide

📄 **Documented, not run in this project.** Power BI Desktop is free (Windows). Sharing the report needs Power BI Pro.

## 1. Load the data

**Home → Get data → Text/CSV**, and load these three files:

| Table name | File |
|---|---|
| InvoiceLines | `outputs/invoice_lines.csv` |
| Exceptions | `outputs/exceptions.csv` |
| POs | `data/purchase_orders.csv` |

In Power Query, make sure `week_ending` is a **Date**, money and hours columns are **Decimal number**, and `po_number` is **Text**.

## 2. Add the measures

Create each measure in [`Timesheet-to-Invoice-measures.dax`](Timesheet-to-Invoice-measures.dax) (**Modeling → New measure**). Format the rates and percentages as %, and money as currency.

## 3. Check your build

Every measure has its expected value in a comment. If yours match, the model is right:

| Measure | Expected |
|---|---|
| Records Checked | 484 |
| Touchless Rate | 90.7% |
| Amount Ready | $627,153.08 |
| Amount On Hold | $69,226.60 |
| Gross Margin % | 33.9% |
| Hours Billed | 17,482 |

## 4. Suggested page (one page)

| Visual | Fields |
|---|---|
| 4 cards | Touchless Rate, Amount Ready, Amount On Hold, Exception Count |
| Clustered bar | Exceptions[error_type] by Exception Count |
| Donut | Exceptions[owner] by Amount On Hold |
| Line chart | InvoiceLines[week_ending] by Amount Ready |
| Table | InvoiceLines[client], Amount Ready, Gross Margin % |
| Table | Exceptions: record_id, worker_name, error_type, detail, owner, suggested_action |
| Slicer | client |

## 5. Refresh every week

Run `reconcile.py`, then **Home → Refresh**. If you move the files, use **Home → Transform data → Data source settings → Change Source… → Browse → OK → Close → Refresh**.
