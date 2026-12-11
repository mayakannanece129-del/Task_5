# Geospatial Data Analysis: Expansion Opportunities in India

Maps sales by state and finds areas with **high demand but low presence** that suit expansion.

## Files
| File | Purpose |
|---|---|
| `geospatial_analysis.py` | Full pipeline: aggregation, maps, opportunity scoring, report draft |
| `data/store_sales_india.csv` | Order-level sales data (see data note) |
| `data/city_coordinates.csv` | City, State, Latitude, Longitude (used for the fallback map) |
| `data/generate_sample_data.py` | Script that created the sample data |
| `output/` | Created when you run the script (maps, `state_summary.csv`, `report_draft.md`) |

## Data note
The CSVs in `data/` are **synthetic sample data** I generated so the pipeline can be tested.
For your internship submission, **replace them with the real `store_sales_india.csv` and
`city_coordinates.csv` from your task's Project files** (or the Kaggle "Sample Superstore" data),
then re-run. The script auto-detects columns named like State, City, Sales, Profit, Order ID,
Customer ID, Order Date. If detection is wrong, edit the `COLS` dictionary at the top of the script.

## How to run
```bash
pip install pandas plotly kaleido tabulate
python geospatial_analysis.py data/store_sales_india.csv data/city_coordinates.csv
```
(The state map downloads an India GeoJSON; offline, it falls back to a bubble map.)

## Method
1. Clean data; aggregate **sales, profit, orders, customers** by state.
2. **Presence** = unique customers per state.
3. **Demand** = sales per customer (and year-on-year sales growth when dates exist).
4. Classify each state against the medians: high demand + low presence = **expand**; low demand + low presence = **avoid**.
5. Opportunity score = demand percentile rank − presence percentile rank.
   Expansion picks must have positive profit and growth no worse than −10%; if fewer than 3 qualify, the next-best score is added (check it manually).
6. Avoid picks = lowest profit margin among low-demand states.

## Outputs
- `map_sales_by_state` (legend + yellow→red scale), `map_opportunity` (green = expand, red = avoid), `quadrant_chart`
- `report_draft.md`: paste into Google Docs, add the PNG maps, set sharing to "Anyone with the link can view".

## Limitation
Presence is measured by customer counts from transactions, ignoring state population and market size,
so a state with few customers may simply be small rather than under-served.

## Submission checklist
- [ ] Map has a legend and clear colour scale
- [ ] Demand and presence definitions written in the doc
- [ ] Each recommendation has numbers
- [ ] Google Doc link set to "Anyone with the link can view"
- [ ] GitHub repo link added
