# Interactive Dashboard – Build Guide (Looker Studio, free, no install)

Dataset: `store_sales_india.csv`. Names below assume columns like Order Date, Sales, Profit, Region, Category, Order ID.
Rename to match your file.

## 0. Prepare data
1. `pip install pandas` then `python prepare_data.py store_sales_india.csv`
2. This creates `store_sales_clean.csv` (adds Month, Quarter, Profit Margin %).

## 1. Connect
1. Go to lookerstudio.google.com → Create → Report → Add data → **File Upload** → upload `store_sales_clean.csv`.
2. Check field types: Order Date = Date, Month = Date (Year Month), Sales/Profit = Number (Sum).

## 2. Layout (landscape, 1200 x 900)
```
+--------------------------------------------------------------+
| Title: Store Sales India – Sales & Profit Overview           |
| [Date range filter]   [Region filter]   [Category filter]    |
+---------+---------+---------+---------+----------------------+
| KPI 1   | KPI 2   | KPI 3   | KPI 4   | KPI 5                |
| Sales   | Profit  | Orders  | Margin% | MoM Growth           |
+---------+---------+---------+---------+----------------------+
| Line: monthly sales trend (wide)       | Bar: sales by       |
|                                        | category            |
+----------------------------------------+---------------------+
| Bar/Pie: profit by region              | Table/Bar: top 10   |
|                                        | states or products  |
+----------------------------------------+---------------------+
```
Top-left = most important number (Total Sales).

## 3. KPIs (scorecards)
| KPI | How |
|---|---|
| Total Sales | Scorecard, metric SUM(Sales) |
| Total Profit | SUM(Profit) |
| Total Orders | COUNT_DISTINCT(Order ID) |
| Profit Margin % | Calculated field: `SUM(Profit) / SUM(Sales)` → format Percent |
| Sales Growth | Scorecard on SUM(Sales) with **Comparison date range = Previous period**, show % change |

## 4. Charts (title = the insight; fill in with your real numbers)
1. **Time series** – Dimension: Month, Metric: SUM(Sales). Title: "Sales peak in [month] and dip in [month]". Turn on data labels.
2. **Bar chart** – Dimension: Category, Metric: SUM(Sales), sort descending. Title: "[Category] drives X% of sales". Data labels on.
3. **Bar or donut** – Dimension: Region, Metric: SUM(Profit). Title: "[Region] earns the most profit". Data labels on.
4. **Table with bars / bar chart** – Top 10 State/City/Product by Sales. Title: "Top 10 [x] generate Y% of sales".
Use ONE colour (e.g. blue) for sales, ONE for profit (e.g. green), same on every chart. Use red only for negative profit.

## 5. Filters (Add a control)
1. **Date range control** (Order Date)
2. **Drop-down list** – Region
3. **Drop-down list** – Category (bonus)
All controls and charts must use the **same data source**, so every chart responds. Put controls at page level (not group level).

## 6. Test checklist (do this before submitting)
- [ ] Pick one Region → all 5 KPIs and all 4 charts change
- [ ] Pick a short date range → all change
- [ ] Every chart has a title that states the insight
- [ ] Data labels on all charts
- [ ] Number format: ₹ currency, no long decimals
- [ ] A new person can get the main insight in 10 seconds (add one text box: "Key insight: ...")

## 7. Submit
1. Share → Manage access → **Anyone with the link → Viewer**.
2. Copy the link. Open it in an incognito window to confirm it works.
3. (Optional) File → Download as PDF and take screenshots.

## Alternative tools
- **Tableau Public**: upload CSV, one sheet per chart, combine on a Dashboard, add Filters → "Apply to all worksheets", Publish.
- **Power BI**: Get Data → Text/CSV, build visuals, add Slicers (Format → Edit interactions to check), save .pbix to Drive with screenshots.
