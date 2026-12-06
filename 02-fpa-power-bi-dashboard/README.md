# FP&A Power BI Dashboard: Monthly Management Pack

**A 20-tab Excel month-end FP&A pack rebuilt as a 7-page Power BI dashboard, with Claude and the Power BI MCP.**

One Month slicer drives every page: pick any month and see the month and year-to-date against budget (AOP), forecast and last year. Every number ties back to the Excel pack.

![Executive summary](screenshots/1-executive-summary.jpg)

## What's in this folder

| File | What it is |
|---|---|
| [`FS13.pbix`](FS13.pbix) | The finished Power BI dashboard: 7 pages, 122 measures, star schema |
| [`Kestrelon-FPA-Monthly-Pack-Nov-2026.xlsx`](Kestrelon-FPA-Monthly-Pack-Nov-2026.xlsx) | The Excel pack the dashboard replaces, with all the source data tabs |
| [`prompts.md`](prompts.md) | Step-by-step prompts: connect Claude to Power BI, build the model, plan the pages |
| [`FS13-Power-BI-Report-Layout-Plan.pdf`](FS13-Power-BI-Report-Layout-Plan.pdf) | Page-by-page build guide: every visual and the exact fields to drag onto it |
| [`dax-measures.md`](dax-measures.md) | All 122 DAX measures as copyable text, with a description for each |
| [`screenshots/`](screenshots/) | Pictures of the dashboard pages |

**To download a file:** click it, then click the download button (↓) at the top right.

> **The data is fictional.** Kestrelon Technologies Group is a made-up company, and every number is dummy data created for training. The structure mirrors a typical month-end pack from a Global Capability Centre (GCC) finance team.

## Two ways to use it

### Option A: Explore the finished dashboard

1. Download `FS13.pbix` **and** the Excel file into the same folder on your computer.
2. Open `FS13.pbix` in [Power BI Desktop](https://powerbi.microsoft.com/desktop) (free, Windows).
3. ✏️ Point the dashboard at **your** copy of the Excel file. It was built on another computer, so the file path inside it will not match yours:
   **Home → Transform data → Data source settings → Change Source…** → **Browse** to where you saved `Kestrelon-FPA-Monthly-Pack-Nov-2026.xlsx` → **OK** → **Close** → **Refresh**.
4. Pick a month on the Month slicer and explore.

### Option B: Build it yourself with AI

Follow [`prompts.md`](prompts.md) in order:

1. **Connect** Claude to Power BI Desktop through the Power BI MCP.
2. **Build** the star schema, the 122 measures and a tie-out check against the Excel pack.
3. **Review** the model and get the page-by-page layout plan.
4. **Build the pages** from the [layout plan PDF](FS13-Power-BI-Report-Layout-Plan.pdf).

Use the Excel file from this folder to practise, or swap in your own pack. The prompts show what to change.

## How 7 pages replace 20 Excel tabs

| Page | Replaces these Excel tabs | What it shows |
|---|---|---|
| 1 Executive summary | Exec Summary | Month and YTD cards for revenue, EBITDA and net income vs AOP and last year; operating KPIs; revenue and EBITDA margin trend |
| 2 P&L vs AOP | P&L Month, P&L YTD, Budget vs Actual, Gross Margin | Full P&L matrix, month and YTD vs AOP; variance waterfall; gross margin trend |
| 3 Business units and regions | BU P&Ls (Cloud, Data, Services), Region | BU and region slicers, BU P&Ls side by side, scorecards |
| 4 Opex and cost centres | Opex by Department, Cost Centre BvA | Spend by function, department, cost centre and GL nature |
| 5 People | Headcount, Cost per Head | Headcount vs plan, open roles, annualised cost per head |
| 6 ARR and customers | Revenue / ARR | ARR, active, new and churned customers, bookings |
| 7 Forecast, YoY and FX | FY Forecast, YoY, FX Impact | Forecast 9+3 vs AOP, year-on-year by line, FX impact at constant currency |

## Tie-out: Power BI vs Excel (Nov-2026, USD thousands)

| | Excel pack | Power BI | Difference |
|---|---|---|---|
| Revenue (Month) | 16,586.5 | 16,586.5 | 0.0 |
| EBITDA (Month) | 2,832.7 | 2,832.7 | 0.0 |
| Net income (Month) | 1,973.1 | 1,973.1 | 0.0 |
| Revenue (YTD) | 166,958.5 | 166,958.5 | 0.0 |
| EBITDA (YTD) | 23,819.5 | 23,819.5 | 0.0 |
| Net income (YTD) | 15,370.1 | 15,370.1 | 0.0 |

## More screenshots

| | |
|---|---|
| ![P&L vs AOP](screenshots/2-pl-vs-aop.jpg) | ![Business units and regions](screenshots/3-business-units-and-regions.jpg) |
| ![Opex and cost centres](screenshots/4-opex-and-cost-centres.jpg) | ![People](screenshots/5-people.jpg) |
| ![Forecast, YoY and FX](screenshots/7-forecast-yoy-fx.jpg) | |

---

Made by **Jitendra Mathur**. Free to use and share under the [MIT License](../LICENSE) — keep the credit.
