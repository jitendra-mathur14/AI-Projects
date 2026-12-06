# DAX Measures — FP&A Power BI Dashboard

All 122 measures from the `_Measures` table of `FS13.pbix`, grouped by display folder. Amounts are in USD thousands.

> To reuse a measure in your own model: copy the formula, then in Power BI Desktop click **New measure** and paste. Change the table and column names (e.g. `Data_Actuals[Reporting USD]`) to match **your** model.

## Folders

- [KPIs / Actual / Month](#kpis--actual--month) (14)
- [KPIs / Actual / YTD](#kpis--actual--ytd) (14)
- [KPIs / AOP / Month](#kpis--aop--month) (7)
- [KPIs / AOP / YTD](#kpis--aop--ytd) (7)
- [KPIs / Prior year / Month](#kpis--prior-year--month) (7)
- [KPIs / Prior year / YTD](#kpis--prior-year--ytd) (7)
- [KPIs / Variance / Month](#kpis--variance--month) (8)
- [KPIs / Variance / YTD](#kpis--variance--ytd) (8)
- [P&L / Month](#pl--month) (7)
- [P&L / YTD](#pl--ytd) (7)
- [P&L / Full year](#pl--full-year) (4)
- [Headcount](#headcount) (10)
- [ARR](#arr) (10)
- [FX](#fx) (12)

## KPIs / Actual / Month

### Revenue (Month)
Actual revenue (P&L section Revenue) for the selected month, USD k.

```dax
Revenue (Month) =
CALCULATE([Actual (Month)], 'Dim Report Line'[P&L section] = "Revenue")
```
Format: `#,##0.0;(#,##0.0);-`

### COGS (Month)
Actual cost of goods sold, incl. delivery & support staff costs, for the selected month, USD k.

```dax
COGS (Month) =
CALCULATE([Actual (Month)], 'Dim Report Line'[P&L section] = "COGS")
```
Format: `#,##0.0;(#,##0.0);-`

### Gross margin (Month)
Revenue - COGS, actual, selected month, USD k.

```dax
Gross margin (Month) =
[Revenue (Month)] - [COGS (Month)]
```
Format: `#,##0.0;(#,##0.0);-`

### Gross margin % (Month)
Gross margin / Revenue, actual, selected month.

```dax
Gross margin % (Month) =
DIVIDE([Gross margin (Month)], [Revenue (Month)])
```
Format: `0.0%;(0.0%);-`

### Opex (Month)
Actual operating expenses (R&D, S&M, G&A) for the selected month, USD k.

```dax
Opex (Month) =
CALCULATE([Actual (Month)], 'Dim Report Line'[P&L section] = "Opex")
```
Format: `#,##0.0;(#,##0.0);-`

### EBITDA (Month)
Gross margin - Opex, actual, selected month, USD k.

```dax
EBITDA (Month) =
[Gross margin (Month)] - [Opex (Month)]
```
Format: `#,##0.0;(#,##0.0);-`

### EBITDA % (Month)
EBITDA / Revenue, actual, selected month.

```dax
EBITDA % (Month) =
DIVIDE([EBITDA (Month)], [Revenue (Month)])
```
Format: `0.0%;(0.0%);-`

### D&A (Month)
Actual depreciation & amortisation for the selected month, USD k.

```dax
D&A (Month) =
CALCULATE([Actual (Month)], 'Dim Report Line'[P&L section] = "D&A")
```
Format: `#,##0.0;(#,##0.0);-`

### EBIT (Month)
EBITDA - D&A, actual, selected month, USD k.

```dax
EBIT (Month) =
[EBITDA (Month)] - [D&A (Month)]
```
Format: `#,##0.0;(#,##0.0);-`

### Interest income (Month)
Actual interest income for the selected month, USD k.

```dax
Interest income (Month) =
CALCULATE([Actual (Month)], 'Dim Report Line'[Report line] = "Interest income")
```
Format: `#,##0.0;(#,##0.0);-`

### FX (gain) / loss (Month)
Actual FX (gain)/loss for the selected month, USD k. Positive = loss, negative = gain.

```dax
FX (gain) / loss (Month) =
CALCULATE([Actual (Month)], 'Dim Report Line'[Report line] = "FX (gain) / loss")
```
Format: `#,##0.0;(#,##0.0);-`

### PBT (Month)
EBIT + Interest income - FX (gain)/loss, actual, selected month, USD k.

```dax
PBT (Month) =
[EBIT (Month)] + [Interest income (Month)] - [FX (gain) / loss (Month)]
```
Format: `#,##0.0;(#,##0.0);-`

### Tax (Month)
Actual income tax expense for the selected month, USD k.

```dax
Tax (Month) =
CALCULATE([Actual (Month)], 'Dim Report Line'[P&L section] = "Tax")
```
Format: `#,##0.0;(#,##0.0);-`

### Net income (Month)
PBT - Tax, actual, selected month, USD k.

```dax
Net income (Month) =
[PBT (Month)] - [Tax (Month)]
```
Format: `#,##0.0;(#,##0.0);-`


## KPIs / Actual / YTD

### Revenue (YTD)
Actual revenue year to date, USD k.

```dax
Revenue (YTD) =
CALCULATE([Revenue (Month)], DATESYTD('Date'[Date]))
```
Format: `#,##0.0;(#,##0.0);-`

### COGS (YTD)
Actual COGS year to date, USD k.

```dax
COGS (YTD) =
CALCULATE([COGS (Month)], DATESYTD('Date'[Date]))
```
Format: `#,##0.0;(#,##0.0);-`

### Gross margin (YTD)
Revenue - COGS, actual, year to date, USD k.

```dax
Gross margin (YTD) =
CALCULATE([Gross margin (Month)], DATESYTD('Date'[Date]))
```
Format: `#,##0.0;(#,##0.0);-`

### Gross margin % (YTD)
Gross margin / Revenue, actual, year to date.

```dax
Gross margin % (YTD) =
CALCULATE([Gross margin % (Month)], DATESYTD('Date'[Date]))
```
Format: `0.0%;(0.0%);-`

### Opex (YTD)
Actual opex year to date, USD k.

```dax
Opex (YTD) =
CALCULATE([Opex (Month)], DATESYTD('Date'[Date]))
```
Format: `#,##0.0;(#,##0.0);-`

### EBITDA (YTD)
Gross margin - Opex, actual, year to date, USD k.

```dax
EBITDA (YTD) =
CALCULATE([EBITDA (Month)], DATESYTD('Date'[Date]))
```
Format: `#,##0.0;(#,##0.0);-`

### EBITDA % (YTD)
EBITDA / Revenue, actual, year to date.

```dax
EBITDA % (YTD) =
CALCULATE([EBITDA % (Month)], DATESYTD('Date'[Date]))
```
Format: `0.0%;(0.0%);-`

### D&A (YTD)
Actual D&A year to date, USD k.

```dax
D&A (YTD) =
CALCULATE([D&A (Month)], DATESYTD('Date'[Date]))
```
Format: `#,##0.0;(#,##0.0);-`

### EBIT (YTD)
EBITDA - D&A, actual, year to date, USD k.

```dax
EBIT (YTD) =
CALCULATE([EBIT (Month)], DATESYTD('Date'[Date]))
```
Format: `#,##0.0;(#,##0.0);-`

### Interest income (YTD)
Actual interest income year to date, USD k.

```dax
Interest income (YTD) =
CALCULATE([Interest income (Month)], DATESYTD('Date'[Date]))
```
Format: `#,##0.0;(#,##0.0);-`

### FX (gain) / loss (YTD)
Actual FX (gain)/loss year to date, USD k. Positive = loss.

```dax
FX (gain) / loss (YTD) =
CALCULATE([FX (gain) / loss (Month)], DATESYTD('Date'[Date]))
```
Format: `#,##0.0;(#,##0.0);-`

### PBT (YTD)
EBIT + Interest income - FX (gain)/loss, actual, year to date, USD k.

```dax
PBT (YTD) =
CALCULATE([PBT (Month)], DATESYTD('Date'[Date]))
```
Format: `#,##0.0;(#,##0.0);-`

### Tax (YTD)
Actual income tax year to date, USD k.

```dax
Tax (YTD) =
CALCULATE([Tax (Month)], DATESYTD('Date'[Date]))
```
Format: `#,##0.0;(#,##0.0);-`

### Net income (YTD)
PBT - Tax, actual, year to date, USD k.

```dax
Net income (YTD) =
CALCULATE([Net income (Month)], DATESYTD('Date'[Date]))
```
Format: `#,##0.0;(#,##0.0);-`


## KPIs / AOP / Month

### Revenue AOP (Month)
AOP 2026 revenue for the selected month, USD k.

```dax
Revenue AOP (Month) =
CALCULATE([AOP (Month)], 'Dim Report Line'[P&L section] = "Revenue")
```
Format: `#,##0.0;(#,##0.0);-`

### Gross margin AOP (Month)
AOP revenue - AOP COGS, selected month, USD k.

```dax
Gross margin AOP (Month) =
[Revenue AOP (Month)] - CALCULATE([AOP (Month)], 'Dim Report Line'[P&L section] = "COGS")
```
Format: `#,##0.0;(#,##0.0);-`

### Gross margin % AOP (Month)
AOP gross margin / AOP revenue, selected month.

```dax
Gross margin % AOP (Month) =
DIVIDE([Gross margin AOP (Month)], [Revenue AOP (Month)])
```
Format: `0.0%;(0.0%);-`

### Opex AOP (Month)
AOP 2026 opex for the selected month, USD k.

```dax
Opex AOP (Month) =
CALCULATE([AOP (Month)], 'Dim Report Line'[P&L section] = "Opex")
```
Format: `#,##0.0;(#,##0.0);-`

### EBITDA AOP (Month)
AOP gross margin - AOP opex, selected month, USD k.

```dax
EBITDA AOP (Month) =
[Gross margin AOP (Month)] - [Opex AOP (Month)]
```
Format: `#,##0.0;(#,##0.0);-`

### EBITDA % AOP (Month)
AOP EBITDA / AOP revenue, selected month.

```dax
EBITDA % AOP (Month) =
DIVIDE([EBITDA AOP (Month)], [Revenue AOP (Month)])
```
Format: `0.0%;(0.0%);-`

### Net income AOP (Month)
AOP EBITDA - D&A + Interest income - FX (gain)/loss - Tax, selected month, USD k.

```dax
Net income AOP (Month) =
[EBITDA AOP (Month)]
    - CALCULATE([AOP (Month)], 'Dim Report Line'[P&L section] = "D&A")
    + CALCULATE([AOP (Month)], 'Dim Report Line'[Report line] = "Interest income")
    - CALCULATE([AOP (Month)], 'Dim Report Line'[Report line] = "FX (gain) / loss")
    - CALCULATE([AOP (Month)], 'Dim Report Line'[P&L section] = "Tax")
```
Format: `#,##0.0;(#,##0.0);-`


## KPIs / AOP / YTD

### Revenue AOP (YTD)
AOP 2026 revenue year to date, USD k.

```dax
Revenue AOP (YTD) =
CALCULATE([Revenue AOP (Month)], DATESYTD('Date'[Date]))
```
Format: `#,##0.0;(#,##0.0);-`

### Gross margin AOP (YTD)
AOP gross margin year to date, USD k.

```dax
Gross margin AOP (YTD) =
CALCULATE([Gross margin AOP (Month)], DATESYTD('Date'[Date]))
```
Format: `#,##0.0;(#,##0.0);-`

### Gross margin % AOP (YTD)
AOP gross margin / AOP revenue, year to date.

```dax
Gross margin % AOP (YTD) =
CALCULATE([Gross margin % AOP (Month)], DATESYTD('Date'[Date]))
```
Format: `0.0%;(0.0%);-`

### Opex AOP (YTD)
AOP 2026 opex year to date, USD k.

```dax
Opex AOP (YTD) =
CALCULATE([Opex AOP (Month)], DATESYTD('Date'[Date]))
```
Format: `#,##0.0;(#,##0.0);-`

### EBITDA AOP (YTD)
AOP EBITDA year to date, USD k.

```dax
EBITDA AOP (YTD) =
CALCULATE([EBITDA AOP (Month)], DATESYTD('Date'[Date]))
```
Format: `#,##0.0;(#,##0.0);-`

### EBITDA % AOP (YTD)
AOP EBITDA / AOP revenue, year to date.

```dax
EBITDA % AOP (YTD) =
CALCULATE([EBITDA % AOP (Month)], DATESYTD('Date'[Date]))
```
Format: `0.0%;(0.0%);-`

### Net income AOP (YTD)
AOP net income year to date, USD k.

```dax
Net income AOP (YTD) =
CALCULATE([Net income AOP (Month)], DATESYTD('Date'[Date]))
```
Format: `#,##0.0;(#,##0.0);-`


## KPIs / Prior year / Month

### Revenue prior year (Month)
FY2025 revenue for the same month last year, USD k.

```dax
Revenue prior year (Month) =
CALCULATE([Prior year (Month)], 'Dim Report Line'[P&L section] = "Revenue")
```
Format: `#,##0.0;(#,##0.0);-`

### Gross margin prior year (Month)
FY2025 gross margin for the same month last year, USD k.

```dax
Gross margin prior year (Month) =
[Revenue prior year (Month)] - CALCULATE([Prior year (Month)], 'Dim Report Line'[P&L section] = "COGS")
```
Format: `#,##0.0;(#,##0.0);-`

### Gross margin % prior year (Month)
FY2025 gross margin % for the same month last year.

```dax
Gross margin % prior year (Month) =
DIVIDE([Gross margin prior year (Month)], [Revenue prior year (Month)])
```
Format: `0.0%;(0.0%);-`

### Opex prior year (Month)
FY2025 opex for the same month last year, USD k.

```dax
Opex prior year (Month) =
CALCULATE([Prior year (Month)], 'Dim Report Line'[P&L section] = "Opex")
```
Format: `#,##0.0;(#,##0.0);-`

### EBITDA prior year (Month)
FY2025 EBITDA for the same month last year, USD k.

```dax
EBITDA prior year (Month) =
[Gross margin prior year (Month)] - [Opex prior year (Month)]
```
Format: `#,##0.0;(#,##0.0);-`

### EBITDA % prior year (Month)
FY2025 EBITDA % for the same month last year.

```dax
EBITDA % prior year (Month) =
DIVIDE([EBITDA prior year (Month)], [Revenue prior year (Month)])
```
Format: `0.0%;(0.0%);-`

### Net income prior year (Month)
FY2025 net income for the same month last year, USD k.

```dax
Net income prior year (Month) =
[EBITDA prior year (Month)]
    - CALCULATE([Prior year (Month)], 'Dim Report Line'[P&L section] = "D&A")
    + CALCULATE([Prior year (Month)], 'Dim Report Line'[Report line] = "Interest income")
    - CALCULATE([Prior year (Month)], 'Dim Report Line'[Report line] = "FX (gain) / loss")
    - CALCULATE([Prior year (Month)], 'Dim Report Line'[P&L section] = "Tax")
```
Format: `#,##0.0;(#,##0.0);-`


## KPIs / Prior year / YTD

### Revenue prior year (YTD)
FY2025 revenue for the same Jan-to-month period, USD k.

```dax
Revenue prior year (YTD) =
CALCULATE([Revenue prior year (Month)], DATESYTD('Date'[Date]))
```
Format: `#,##0.0;(#,##0.0);-`

### Gross margin prior year (YTD)
FY2025 gross margin for the same Jan-to-month period, USD k.

```dax
Gross margin prior year (YTD) =
CALCULATE([Gross margin prior year (Month)], DATESYTD('Date'[Date]))
```
Format: `#,##0.0;(#,##0.0);-`

### Gross margin % prior year (YTD)
FY2025 gross margin % for the same Jan-to-month period.

```dax
Gross margin % prior year (YTD) =
CALCULATE([Gross margin % prior year (Month)], DATESYTD('Date'[Date]))
```
Format: `0.0%;(0.0%);-`

### Opex prior year (YTD)
FY2025 opex for the same Jan-to-month period, USD k.

```dax
Opex prior year (YTD) =
CALCULATE([Opex prior year (Month)], DATESYTD('Date'[Date]))
```
Format: `#,##0.0;(#,##0.0);-`

### EBITDA prior year (YTD)
FY2025 EBITDA for the same Jan-to-month period, USD k.

```dax
EBITDA prior year (YTD) =
CALCULATE([EBITDA prior year (Month)], DATESYTD('Date'[Date]))
```
Format: `#,##0.0;(#,##0.0);-`

### EBITDA % prior year (YTD)
FY2025 EBITDA % for the same Jan-to-month period.

```dax
EBITDA % prior year (YTD) =
CALCULATE([EBITDA % prior year (Month)], DATESYTD('Date'[Date]))
```
Format: `0.0%;(0.0%);-`

### Net income prior year (YTD)
FY2025 net income for the same Jan-to-month period, USD k.

```dax
Net income prior year (YTD) =
CALCULATE([Net income prior year (Month)], DATESYTD('Date'[Date]))
```
Format: `#,##0.0;(#,##0.0);-`


## KPIs / Variance / Month

### Revenue var vs AOP (Month)
Revenue - Revenue AOP, selected month, USD k. Positive = favourable.

```dax
Revenue var vs AOP (Month) =
[Revenue (Month)] - [Revenue AOP (Month)]
```
Format: `#,##0.0;(#,##0.0);-`

### Gross margin var vs AOP (Month)
Gross margin - Gross margin AOP, selected month, USD k. Positive = favourable.

```dax
Gross margin var vs AOP (Month) =
[Gross margin (Month)] - [Gross margin AOP (Month)]
```
Format: `#,##0.0;(#,##0.0);-`

### Opex var vs AOP (Month)
Opex AOP - Opex actual, selected month, USD k. Positive = favourable (underspend).

```dax
Opex var vs AOP (Month) =
[Opex AOP (Month)] - [Opex (Month)]
```
Format: `#,##0.0;(#,##0.0);-`

### EBITDA var vs AOP (Month)
EBITDA - EBITDA AOP, selected month, USD k. Positive = favourable.

```dax
EBITDA var vs AOP (Month) =
[EBITDA (Month)] - [EBITDA AOP (Month)]
```
Format: `#,##0.0;(#,##0.0);-`

### Net income var vs AOP (Month)
Net income - Net income AOP, selected month, USD k. Positive = favourable.

```dax
Net income var vs AOP (Month) =
[Net income (Month)] - [Net income AOP (Month)]
```
Format: `#,##0.0;(#,##0.0);-`

### Revenue YoY % (Month)
Revenue growth vs the same month of FY2025.

```dax
Revenue YoY % (Month) =
DIVIDE([Revenue (Month)] - [Revenue prior year (Month)], ABS([Revenue prior year (Month)]))
```
Format: `0.0%;(0.0%);-`

### EBITDA YoY % (Month)
EBITDA growth vs the same month of FY2025.

```dax
EBITDA YoY % (Month) =
DIVIDE([EBITDA (Month)] - [EBITDA prior year (Month)], ABS([EBITDA prior year (Month)]))
```
Format: `0.0%;(0.0%);-`

### Net income YoY % (Month)
Net income growth vs the same month of FY2025.

```dax
Net income YoY % (Month) =
DIVIDE([Net income (Month)] - [Net income prior year (Month)], ABS([Net income prior year (Month)]))
```
Format: `0.0%;(0.0%);-`


## KPIs / Variance / YTD

### Revenue var vs AOP (YTD)
Revenue - Revenue AOP, year to date, USD k. Positive = favourable.

```dax
Revenue var vs AOP (YTD) =
CALCULATE([Revenue var vs AOP (Month)], DATESYTD('Date'[Date]))
```
Format: `#,##0.0;(#,##0.0);-`

### Gross margin var vs AOP (YTD)
Gross margin - Gross margin AOP, year to date, USD k. Positive = favourable.

```dax
Gross margin var vs AOP (YTD) =
CALCULATE([Gross margin var vs AOP (Month)], DATESYTD('Date'[Date]))
```
Format: `#,##0.0;(#,##0.0);-`

### Opex var vs AOP (YTD)
Opex AOP - Opex actual, year to date, USD k. Positive = favourable (underspend).

```dax
Opex var vs AOP (YTD) =
CALCULATE([Opex var vs AOP (Month)], DATESYTD('Date'[Date]))
```
Format: `#,##0.0;(#,##0.0);-`

### EBITDA var vs AOP (YTD)
EBITDA - EBITDA AOP, year to date, USD k. Positive = favourable.

```dax
EBITDA var vs AOP (YTD) =
CALCULATE([EBITDA var vs AOP (Month)], DATESYTD('Date'[Date]))
```
Format: `#,##0.0;(#,##0.0);-`

### Net income var vs AOP (YTD)
Net income - Net income AOP, year to date, USD k. Positive = favourable.

```dax
Net income var vs AOP (YTD) =
CALCULATE([Net income var vs AOP (Month)], DATESYTD('Date'[Date]))
```
Format: `#,##0.0;(#,##0.0);-`

### Revenue YoY % (YTD)
YTD revenue growth vs FY2025 YTD.

```dax
Revenue YoY % (YTD) =
DIVIDE([Revenue (YTD)] - [Revenue prior year (YTD)], ABS([Revenue prior year (YTD)]))
```
Format: `0.0%;(0.0%);-`

### EBITDA YoY % (YTD)
YTD EBITDA growth vs FY2025 YTD.

```dax
EBITDA YoY % (YTD) =
DIVIDE([EBITDA (YTD)] - [EBITDA prior year (YTD)], ABS([EBITDA prior year (YTD)]))
```
Format: `0.0%;(0.0%);-`

### Net income YoY % (YTD)
YTD net income growth vs FY2025 YTD.

```dax
Net income YoY % (YTD) =
DIVIDE([Net income (YTD)] - [Net income prior year (YTD)], ABS([Net income prior year (YTD)]))
```
Format: `0.0%;(0.0%);-`


## P&L / Month

### Actual (Month)
Actual amount for the month selected on the slicer, Reporting USD (income and costs both positive), USD k. Use with Dim Report Line rows.

```dax
Actual (Month) =
DIVIDE(SUM(Data_Actuals[Reporting USD]), 1000)
```
Format: `#,##0.0;(#,##0.0);-`

### AOP (Month)
Budget version 'AOP 2026' for the selected month, Reporting USD, USD k.

```dax
AOP (Month) =
DIVIDE(CALCULATE(SUM(Data_Budget[Reporting USD]), KEEPFILTERS(Data_Budget[Version] = "AOP 2026")), 1000)
```
Format: `#,##0.0;(#,##0.0);-`

### Forecast (Month)
Budget version 'Forecast 9+3' for the selected month, Reporting USD, USD k.

```dax
Forecast (Month) =
DIVIDE(CALCULATE(SUM(Data_Budget[Reporting USD]), KEEPFILTERS(Data_Budget[Version] = "Forecast 9+3")), 1000)
```
Format: `#,##0.0;(#,##0.0);-`

### Prior year (Month)
FY2025 actuals for the same month last year (Data_PriorYear), Reporting USD, USD k.

```dax
Prior year (Month) =
DIVIDE(CALCULATE(SUM(Data_PriorYear[Reporting USD]), SAMEPERIODLASTYEAR('Date'[Date])), 1000)
```
Format: `#,##0.0;(#,##0.0);-`

### Var vs AOP (Month)
Favourable/(adverse) vs AOP for the selected month, USD k. Income lines = Actual - AOP; cost lines = AOP - Actual. Summed across all lines it equals the net income variance.

```dax
Var vs AOP (Month) =
SUMX(
    VALUES('Dim Report Line'[Variance sign]),
    'Dim Report Line'[Variance sign] * ([Actual (Month)] - [AOP (Month)])
)
```
Format: `#,##0.0;(#,##0.0);-`

### Var % vs AOP (Month)
Var vs AOP (Month) as a % of |AOP (Month)|. Positive = favourable.

```dax
Var % vs AOP (Month) =
DIVIDE([Var vs AOP (Month)], ABS([AOP (Month)]))
```
Format: `0.0%;(0.0%);-`

### YoY % (Month)
Growth vs the same month of FY2025: (Actual - Prior year) / |Prior year|. On cost lines a positive value means costs rose.

```dax
YoY % (Month) =
DIVIDE([Actual (Month)] - [Prior year (Month)], ABS([Prior year (Month)]))
```
Format: `0.0%;(0.0%);-`


## P&L / YTD

### Actual (YTD)
Actual from January to the selected month, Reporting USD, USD k.

```dax
Actual (YTD) =
CALCULATE([Actual (Month)], DATESYTD('Date'[Date]))
```
Format: `#,##0.0;(#,##0.0);-`

### AOP (YTD)
AOP 2026 from January to the selected month, USD k.

```dax
AOP (YTD) =
CALCULATE([AOP (Month)], DATESYTD('Date'[Date]))
```
Format: `#,##0.0;(#,##0.0);-`

### Forecast (YTD)
Forecast 9+3 from January to the selected month, USD k.

```dax
Forecast (YTD) =
CALCULATE([Forecast (Month)], DATESYTD('Date'[Date]))
```
Format: `#,##0.0;(#,##0.0);-`

### Prior year (YTD)
FY2025 actuals for the same Jan-to-month period last year, USD k.

```dax
Prior year (YTD) =
CALCULATE([Prior year (Month)], DATESYTD('Date'[Date]))
```
Format: `#,##0.0;(#,##0.0);-`

### Var vs AOP (YTD)
Favourable/(adverse) vs AOP year to date, USD k. Income = Actual - AOP; costs = AOP - Actual.

```dax
Var vs AOP (YTD) =
CALCULATE([Var vs AOP (Month)], DATESYTD('Date'[Date]))
```
Format: `#,##0.0;(#,##0.0);-`

### Var % vs AOP (YTD)
Var vs AOP (YTD) as a % of |AOP (YTD)|. Positive = favourable.

```dax
Var % vs AOP (YTD) =
DIVIDE([Var vs AOP (YTD)], ABS([AOP (YTD)]))
```
Format: `0.0%;(0.0%);-`

### YoY % (YTD)
YTD growth vs FY2025 YTD: (Actual - Prior year) / |Prior year|. On cost lines a positive value means costs rose.

```dax
YoY % (YTD) =
DIVIDE([Actual (YTD)] - [Prior year (YTD)], ABS([Prior year (YTD)]))
```
Format: `0.0%;(0.0%);-`


## P&L / Full year

### AOP (Full year)
AOP 2026 for the full calendar year of the selected month (Jan-Dec), USD k.

```dax
AOP (Full year) =
CALCULATE([AOP (Month)], DATESYTD(ENDOFYEAR('Date'[Date])))
```
Format: `#,##0.0;(#,##0.0);-`

### Forecast (Full year)
Forecast 9+3 for the full calendar year (9 months actual + 3 months forecast), USD k.

```dax
Forecast (Full year) =
CALCULATE([Forecast (Month)], DATESYTD(ENDOFYEAR('Date'[Date])))
```
Format: `#,##0.0;(#,##0.0);-`

### Prior year (Full year)
FY2025 full-year actuals, USD k.

```dax
Prior year (Full year) =
CALCULATE([Prior year (Month)], DATESYTD(ENDOFYEAR('Date'[Date])))
```
Format: `#,##0.0;(#,##0.0);-`

### Var forecast vs AOP (Full year)
Favourable/(adverse) full-year Forecast 9+3 vs AOP, USD k. Income = Forecast - AOP; costs = AOP - Forecast.

```dax
Var forecast vs AOP (Full year) =
SUMX(
    VALUES('Dim Report Line'[Variance sign]),
    'Dim Report Line'[Variance sign] * ([Forecast (Full year)] - [AOP (Full year)])
)
```
Format: `#,##0.0;(#,##0.0);-`


## Headcount

### Headcount (month-end)
Actual headcount at the last month in the selection (snapshot, not summed across months).

```dax
Headcount (month-end) =
VAR _last = MAX(Headcount_Data[Period])
RETURN CALCULATE(SUM(Headcount_Data[Actual headcount]), 'Date'[Period key] = _last)
```
Format: `#,##0`

### Headcount plan (month-end)
Budget headcount at the last month in the selection (snapshot).

```dax
Headcount plan (month-end) =
VAR _last = MAX(Headcount_Data[Period])
RETURN CALCULATE(SUM(Headcount_Data[Budget headcount]), 'Date'[Period key] = _last)
```
Format: `#,##0`

### Headcount vs plan (month-end)
Actual headcount - plan at the last month in the selection. Negative = below plan.

```dax
Headcount vs plan (month-end) =
[Headcount (month-end)] - [Headcount plan (month-end)]
```
Format: `#,##0;(#,##0);-`

### Open roles (month-end)
Open roles at the last month in the selection (snapshot).

```dax
Open roles (month-end) =
VAR _last = MAX(Headcount_Data[Period])
RETURN CALCULATE(SUM(Headcount_Data[Open roles]), 'Date'[Period key] = _last)
```
Format: `#,##0`

### Avg heads (Month)
Average of monthly heads across the months in the selection; equals month-end heads for a single month.

```dax
Avg heads (Month) =
AVERAGEX(
    SUMMARIZE(Headcount_Data, Headcount_Data[Period]),
    CALCULATE(SUM(Headcount_Data[Avg heads helper]))
)
```
Format: `#,##0.0`

### Avg heads (YTD)
Average monthly heads from January to the selected month.

```dax
Avg heads (YTD) =
CALCULATE([Avg heads (Month)], DATESYTD('Date'[Date]))
```
Format: `#,##0.0`

### People cost (Month)
Actual GL 6000-6030 (salaries, bonus, benefits, payroll taxes) for the selected month, across COGS and Opex, USD k.

```dax
People cost (Month) =
CALCULATE([Actual (Month)], 'Dim GL'[GL account] >= 6000, 'Dim GL'[GL account] <= 6030)
```
Format: `#,##0.0;(#,##0.0);-`

### People cost (YTD)
Actual GL 6000-6030 year to date, USD k.

```dax
People cost (YTD) =
CALCULATE([People cost (Month)], DATESYTD('Date'[Date]))
```
Format: `#,##0.0;(#,##0.0);-`

### Cost per head annualised (Month)
People cost / number of months x 12 / Avg heads, selected month, USD k per head per year.

```dax
Cost per head annualised (Month) =
VAR _months = COUNTROWS(SUMMARIZE(Headcount_Data, Headcount_Data[Period]))
RETURN DIVIDE(DIVIDE([People cost (Month)], _months) * 12, [Avg heads (Month)])
```
Format: `#,##0.0`

### Cost per head annualised (YTD)
YTD people cost / months elapsed x 12 / YTD avg heads, USD k per head per year.

```dax
Cost per head annualised (YTD) =
CALCULATE([Cost per head annualised (Month)], DATESYTD('Date'[Date]))
```
Format: `#,##0.0`


## ARR

### ARR (month-end)
Annual recurring revenue at the last month in the selection (snapshot), USD k.

```dax
ARR (month-end) =
VAR _last = MAX(Revenue_KPIs[Period])
RETURN DIVIDE(CALCULATE(SUM(Revenue_KPIs[ARR (USD)]), 'Date'[Period key] = _last), 1000)
```
Format: `#,##0.0`

### Active customers (month-end)
Active customers at the last month in the selection (snapshot).

```dax
Active customers (month-end) =
VAR _last = MAX(Revenue_KPIs[Period])
RETURN CALCULATE(SUM(Revenue_KPIs[Active customers]), 'Date'[Period key] = _last)
```
Format: `#,##0`

### New customers (Month)
Customers won in the selected month.

```dax
New customers (Month) =
SUM(Revenue_KPIs[New customers])
```
Format: `#,##0`

### Churned customers (Month)
Customers lost in the selected month.

```dax
Churned customers (Month) =
SUM(Revenue_KPIs[Churned customers])
```
Format: `#,##0`

### Net new customers (Month)
New - churned customers in the selected month.

```dax
Net new customers (Month) =
[New customers (Month)] - [Churned customers (Month)]
```
Format: `#,##0;(#,##0);-`

### Bookings (Month)
Bookings signed in the selected month, USD k.

```dax
Bookings (Month) =
DIVIDE(SUM(Revenue_KPIs[Bookings (USD)]), 1000)
```
Format: `#,##0.0`

### New customers (YTD)
Customers won from January to the selected month.

```dax
New customers (YTD) =
CALCULATE([New customers (Month)], DATESYTD('Date'[Date]))
```
Format: `#,##0`

### Churned customers (YTD)
Customers lost from January to the selected month.

```dax
Churned customers (YTD) =
CALCULATE([Churned customers (Month)], DATESYTD('Date'[Date]))
```
Format: `#,##0`

### Net new customers (YTD)
New - churned customers, year to date.

```dax
Net new customers (YTD) =
CALCULATE([Net new customers (Month)], DATESYTD('Date'[Date]))
```
Format: `#,##0;(#,##0);-`

### Bookings (YTD)
Bookings year to date, USD k.

```dax
Bookings (YTD) =
CALCULATE([Bookings (Month)], DATESYTD('Date'[Date]))
```
Format: `#,##0.0`


## FX

### Revenue at AOP rate (Month)
Actual revenue translated at AOP FX rates (constant currency), selected month, USD k.

```dax
Revenue at AOP rate (Month) =
DIVIDE(CALCULATE(SUM(Data_Actuals[Reporting USD @ AOP rate]), 'Dim Report Line'[P&L section] = "Revenue"), 1000)
```
Format: `#,##0.0;(#,##0.0);-`

### Costs at actual rate (Month)
Actual COGS + Opex at actual FX rates, selected month, USD k.

```dax
Costs at actual rate (Month) =
CALCULATE([Actual (Month)], 'Dim Report Line'[P&L section] IN {"COGS", "Opex"})
```
Format: `#,##0.0;(#,##0.0);-`

### Costs at AOP rate (Month)
Actual COGS + Opex translated at AOP FX rates (constant currency), selected month, USD k.

```dax
Costs at AOP rate (Month) =
DIVIDE(CALCULATE(SUM(Data_Actuals[Reporting USD @ AOP rate]), 'Dim Report Line'[P&L section] IN {"COGS", "Opex"}), 1000)
```
Format: `#,##0.0;(#,##0.0);-`

### FX impact on revenue (Month)
Revenue at actual rate - revenue at AOP rate, selected month, USD k. Positive = favourable.

```dax
FX impact on revenue (Month) =
[Revenue (Month)] - [Revenue at AOP rate (Month)]
```
Format: `#,##0.0;(#,##0.0);-`

### FX impact on costs (Month)
Costs at AOP rate - costs at actual rate, selected month, USD k. Positive = favourable.

```dax
FX impact on costs (Month) =
[Costs at AOP rate (Month)] - [Costs at actual rate (Month)]
```
Format: `#,##0.0;(#,##0.0);-`

### FX impact on EBITDA (Month)
FX impact on revenue + FX impact on costs, selected month, USD k. Positive = favourable.

```dax
FX impact on EBITDA (Month) =
[FX impact on revenue (Month)] + [FX impact on costs (Month)]
```
Format: `#,##0.0;(#,##0.0);-`

### Revenue at AOP rate (YTD)
Actual revenue at AOP FX rates, year to date, USD k.

```dax
Revenue at AOP rate (YTD) =
CALCULATE([Revenue at AOP rate (Month)], DATESYTD('Date'[Date]))
```
Format: `#,##0.0;(#,##0.0);-`

### Costs at actual rate (YTD)
Actual COGS + Opex at actual FX rates, year to date, USD k.

```dax
Costs at actual rate (YTD) =
CALCULATE([Costs at actual rate (Month)], DATESYTD('Date'[Date]))
```
Format: `#,##0.0;(#,##0.0);-`

### Costs at AOP rate (YTD)
Actual COGS + Opex at AOP FX rates, year to date, USD k.

```dax
Costs at AOP rate (YTD) =
CALCULATE([Costs at AOP rate (Month)], DATESYTD('Date'[Date]))
```
Format: `#,##0.0;(#,##0.0);-`

### FX impact on revenue (YTD)
FX impact on revenue year to date, USD k. Positive = favourable.

```dax
FX impact on revenue (YTD) =
CALCULATE([FX impact on revenue (Month)], DATESYTD('Date'[Date]))
```
Format: `#,##0.0;(#,##0.0);-`

### FX impact on costs (YTD)
FX impact on COGS + Opex year to date, USD k. Positive = favourable.

```dax
FX impact on costs (YTD) =
CALCULATE([FX impact on costs (Month)], DATESYTD('Date'[Date]))
```
Format: `#,##0.0;(#,##0.0);-`

### FX impact on EBITDA (YTD)
FX impact on EBITDA year to date, USD k. Positive = favourable.

```dax
FX impact on EBITDA (YTD) =
CALCULATE([FX impact on EBITDA (Month)], DATESYTD('Date'[Date]))
```
Format: `#,##0.0;(#,##0.0);-`
