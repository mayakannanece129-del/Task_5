# Interactive Sales Dashboard – Store Sales India

## Project overview
An interactive dashboard that shows the key sales and profit insights of an Indian retail store at a glance.
Built in **Looker Studio** (replace with Tableau Public / Power BI if you used those).

**Live dashboard:** `PASTE YOUR "Anyone with the link can view" URL HERE`

## Dataset
File: `store_sales_india.csv` (cleaned version: `store_sales_clean.csv`)
Note: if you use the sample file from this package, it is synthetic (5,000 orders, Jan 2023 – Dec 2024). If you use the official Project file, your numbers will differ.

| Column | Description |
|---|---|
| Order ID | Unique order number |
| Order Date | Date of the order (DD-MM-YYYY) |
| Region | North / South / East / West |
| State | Indian state |
| Category | Technology, Furniture, Office Supplies |
| Sub-Category | Product group within the category |
| Quantity | Units sold |
| Discount | Discount applied (0–0.30) |
| Sales | Revenue in ₹ after discount |
| Profit | Profit in ₹ |

Added by `prepare_data.py`: Year, Month, Month Name, Quarter, Profit Margin %.

## KPIs (top row)
1. Total Sales (₹)
2. Total Profit (₹)
3. Total Orders
4. Profit Margin % (`SUM(Profit) / SUM(Sales)`)
5. Sales growth vs previous period

## Charts
| # | Chart | Question it answers |
|---|---|---|
| 1 | Line – Sales by month | Are sales growing, and when do they peak? |
| 2 | Bar – Sales by category | Which category drives revenue? |
| 3 | Bar/Donut – Profit by region | Which region earns the most profit? |
| 4 | Bar – Top 10 states by sales | Where are the best markets? |

## Filters
Date range, Region, Category. All apply to every KPI and chart (same data source, page-level controls).

## Key insights (sample dataset)
- Sales grew about 26% from 2023 to 2024.
- Sales peak in Oct–Nov (festive season) and are lowest in Jan–Feb.
- Technology brings about 67% of sales, but profit margin overall is only about 5%.
- South and West together earn about 60% of profit; East is the smallest region.
- Higher discounts (20–30%) cut profit margins sharply.

## How to reproduce
1. `pip install pandas`
2. `python prepare_data.py store_sales_india.csv`
3. Upload `store_sales_clean.csv` to Looker Studio and follow `dashboard_guide.md`.

## Files
- `README.md` – this file
- `dashboard_guide.md` – step-by-step build guide
- `prepare_data.py` – data cleaning script
- `store_sales_india.csv` – raw dataset
- `store_sales_clean.csv` – cleaned dataset for upload
- `screenshots/` – dashboard screenshots (add yours)
