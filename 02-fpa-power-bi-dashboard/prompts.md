# FP&A Power BI Dashboard — Copy-Paste Prompts

The prompts used to build this dashboard with Claude and the Power BI MCP server.
Run them in order. Open the Power BI file in Power BI Desktop first, so Claude can connect to the model.

---

## Step 1 · Connect Claude to Power BI (MCP)

Uses Microsoft's free [Power BI Modeling MCP server](https://github.com/microsoft/powerbi-modeling-mcp) (public preview, Windows). It lets Claude read and change your Power BI model directly.

**One-time setup**

1. Install [Node.js](https://nodejs.org) (LTS version), [Power BI Desktop](https://powerbi.microsoft.com/desktop) and [Claude Desktop](https://claude.com/download).
2. In Claude Desktop, open **Settings → Developer → Edit Config** and paste this into `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "powerbi-modeling-mcp": {
      "command": "npx",
      "args": ["-y", "@microsoft/powerbi-modeling-mcp@latest", "--start"]
    }
  }
}
```

3. Save the file and restart Claude Desktop.

**Every time you start**

Open your own Power BI file in Power BI Desktop and keep it open. Then paste this into Claude:

```
Connect to '[YOUR FILE NAME]' in Power BI Desktop.
List all tables in the model with their row counts, and confirm you can read and change the model.
```

> ✏️ **Before you send it:** replace `[YOUR FILE NAME]` with the name of **your** Power BI file, without `.pbix`, exactly as it shows in the Power BI Desktop title bar.
> Example: if your file is `Sales Report.pbix`, type `Connect to 'Sales Report' in Power BI Desktop.`
> (If you downloaded the example file from this folder, its name is `FS13`.)

When Claude lists the tables, you are connected. Claude asks before each change to your model; approve them as it works.

> **Tip:** Save a backup copy of your `.pbix` before you start. The MCP makes real changes to the model.

---

## Step 2 · Build the star schema and measures

Rebuilds a 20-tab Excel FP&A pack as a Power BI model: date table, dimensions, relationships, measures, and a tie-out check against the Excel numbers.

```
Rebuild my 20-tab Excel FP&A pack as a star schema in this Power BI model using the MCP.
Rules from the pack:
- Use the "Reporting USD" columns (signs are already flipped: revenue and costs are positive).
  Show all amounts in USD thousands.
- Data_Budget has two versions in [Version]: "AOP 2026" and "Forecast 9+3".
- Data_PriorYear is FY2025 actuals, used for YoY.
- P&L logic: Gross margin = Revenue - COGS; EBITDA = Gross margin - Opex;
  EBIT = EBITDA - D&A; PBT = EBIT + Interest income - FX (gain)/loss; Net income = PBT - Tax.
- Variance is favourable/(adverse): income = Actual - AOP, costs = AOP - Actual.
- The report must work for any month I pick on a slicer, showing month and YTD.
Do this:
1. Create a Date table (2025-2026), mark it as a date table, and add Month, Quarter and Year columns with sort orders.
2. Build the dimensions (Cost centre, GL, P&L report line with a P&L sort order, Business unit,
   Region, Entity) and all relationships. Hide technical columns.
3. Create measures in display folders: P&L (Actual, AOP, Forecast, Prior Year, Variance, Var %,
   YoY %, for month and YTD), KPIs (Revenue, Gross margin %, Opex, EBITDA, EBITDA %, Net income),
   Headcount (actual, plan, open roles, avg heads, annualised cost per head from GL 6000-6030),
   ARR (ARR, customers, new, churned, bookings), FX (Revenue and costs at AOP rate, FX impact).
   Format every measure.
4. Check your work with DAX queries for Nov-2026. It must match the Excel pack:
   Month: Revenue 16,586.5 | EBITDA 2,832.7 | Net income 1,973.1
   YTD: Revenue 166,958.5 | EBITDA 23,819.5 | Net income 15,370.1
   Show me a tie-out table (Excel vs Power BI vs difference). If anything doesn't match, fix it and re-check.
```

> ✏️ **Using the example Excel file from this folder?** Paste the prompt as it is. The check numbers already match it.
>
> **Using your own Excel pack?** Before you send it, change these to match **your** file:
> - the number of tabs and the table names (`Data_Budget`, `Data_PriorYear`, the `Reporting USD` columns)
> - the version names (`AOP 2026`, `Forecast 9+3`), the years, and the P&L rules if yours differ
> - the check numbers in point 4: take Revenue, EBITDA and Net income for one month and YTD from **your** pack
>
> Always keep the tie-out step: it is how you know the AI got the numbers right.

---

## Step 3 · Review the model and plan the report pages

Cleans up the model and produces the page-by-page build guide (see `FS13 Power BI report layout plan.pdf` for the result).

```
Review the model: add a description to every measure, rename anything unclear, and confirm
there are no unused or duplicate measures. Then give me a page-by-page layout plan
(about 7 pages) that replaces all 20 Excel tabs, listing the exact visual and the measures/fields
to drag onto each one.
```

---

## Step 4 · Build the pages

Follow the layout plan PDF page by page in Power BI Desktop: add each visual and drag on the fields it lists.
