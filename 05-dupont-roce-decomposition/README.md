# DuPont & ROCE Decomposition: Is a Rising ROE Good News?

**A company's return on equity (ROE) rose from 14% to 18%. This Power BI dashboard breaks that number into its parts and shows whether it was good news.**

ROE can rise for three very different reasons: the business earns more per sale, it uses its assets better, or it simply borrows more. Only the first two are real improvements. The headline number does not tell you which one happened, so the dashboard splits it.

## What's in this folder

| File | What it is |
|---|---|
| [`FS11-DuPont-ROCE.pbix`](FS11-DuPont-ROCE.pbix) | The finished Power BI dashboard: 5 visuals on one page |
| [`DuPont_ROCE_demo_data.xlsx`](DuPont_ROCE_demo_data.xlsx) | 5 years of financial data (FY21–FY25), the answer key, formula reference, DAX measures and a visuals guide |
| [`DuPont_ROCE_measures.dax`](DuPont_ROCE_measures.dax) | All 25 DAX measures and the 2 bridge tables as copyable text |

**To download a file:** click it, then click the download button (↓) at the top right.

> **The data is fictional.** Sahyadri Industries Ltd is a made-up company, and every number is dummy data created for training. Amounts are in INR crore.

## What the dashboard shows

| | FY21 | FY25 | What it means |
|---|---|---|---|
| **ROE** | 14.14% | 18.19% | The headline: up about 4 points |
| Net margin (profit per sale) | 10.55% | 9.58% | **Down.** The business earns less on each sale |
| Asset turnover (sales per asset) | 0.99 | 1.00 | Flat |
| Equity multiplier (assets per equity = borrowing) | 1.35 | 1.90 | **Up sharply.** More of the business is funded by debt |
| ROCE (return on all capital) | 17.66% | 18.31% | Almost flat: the business itself did not get better |

**What moved ROE, FY21 → FY25 (3-step bridge, in percentage points):**

| Starting ROE | Net margin | Asset turnover | Equity multiplier | Ending ROE |
|---|---|---|---|---|
| 14.1% | −1.6 | +0.2 | **+5.4** | 18.2% |

**The FY24 buyback:** a one-time ₹78 crore share buyback (10% of opening equity) shrank equity and lifted ROE by about 0.8 points that year, with no change in the business.

**Verdict:** ROE rose because of borrowing and a buyback, not because the business improved. Whenever ROE jumps, break it into its parts before you trust it.

## Two ways to use it

### Option A: Explore the finished dashboard

1. Download `FS11-DuPont-ROCE.pbix` **and** `DuPont_ROCE_demo_data.xlsx` into the same folder on your computer.
2. Open the `.pbix` file in [Power BI Desktop](https://powerbi.microsoft.com/desktop) (free, Windows).
3. ✏️ Point the dashboard at **your** copy of the Excel file. It was built on another computer, so the file path inside it will not match yours:
   **Home → Transform data → Data source settings → Change Source…** → **Browse** to where you saved `DuPont_ROCE_demo_data.xlsx` → **OK** → **Close** → **Refresh**.

### Option B: Build it yourself

1. Load the `Financials` table from `DuPont_ROCE_demo_data.xlsx` into Power BI Desktop.
2. Create the measures from [`DuPont_ROCE_measures.dax`](DuPont_ROCE_measures.dax). Set margins, ROE and ROCE to percent, and turnover and multiplier to decimal.
3. Check `ROE` against `ROE Check` and the **Answer Key** sheet. They must match for every year.
4. Build the five visuals using the **Visuals Guide** sheet in the Excel file: the DuPont table, the 3-step and 5-step bridges, the buyback chart, and ROE vs ROCE.

## The formulas

```
ROE = Net margin × Asset turnover × Equity multiplier
    = (PAT ÷ Revenue) × (Revenue ÷ Avg total assets) × (Avg total assets ÷ Avg equity)

5-step: ROE = Tax burden × Interest burden × EBIT margin × Asset turnover × Equity multiplier
ROCE = EBIT margin × Capital turnover = EBIT ÷ (Avg equity + Avg debt)
```
