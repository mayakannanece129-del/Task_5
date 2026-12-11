"""
Cleans store_sales_india.csv and adds helper columns for the dashboard.
Usage:  python prepare_data.py store_sales_india.csv
Output: store_sales_clean.csv  (upload THIS to Looker Studio / Tableau / Power BI)

If your column names differ, edit the CANDIDATES lists below.
"""
import sys
import pandas as pd

CANDIDATES = {
    "date":     ["order date", "date", "order_date", "invoice date"],
    "sales":    ["sales", "revenue", "amount", "total sales"],
    "profit":   ["profit", "net profit"],
    "region":   ["region", "zone", "state"],
    "category": ["category", "product category", "segment"],
    "order_id": ["order id", "order_id", "invoice no", "transaction id"],
    "quantity": ["quantity", "qty", "units"],
}

def find(df, key):
    cols = {c.lower().strip(): c for c in df.columns}
    for name in CANDIDATES[key]:
        if name in cols:
            return cols[name]
    return None

def main(path):
    df = pd.read_csv(path)
    df.columns = [c.strip() for c in df.columns]
    m = {k: find(df, k) for k in CANDIDATES}
    print("Detected columns:", m)

    if m["date"] is None or m["sales"] is None:
        sys.exit("Could not find a date and/or sales column. Edit CANDIDATES.")

    df = df.drop_duplicates()
    df[m["date"]] = pd.to_datetime(df[m["date"]], errors="coerce", dayfirst=True)
    df = df.dropna(subset=[m["date"], m["sales"]])
    df[m["sales"]] = pd.to_numeric(df[m["sales"]], errors="coerce")
    if m["profit"]:
        df[m["profit"]] = pd.to_numeric(df[m["profit"]], errors="coerce")

    d = df[m["date"]]
    df["Year"] = d.dt.year
    df["Month"] = d.dt.to_period("M").dt.to_timestamp()   # first day of month, good for trend charts
    df["Month Name"] = d.dt.strftime("%b %Y")
    df["Quarter"] = "Q" + d.dt.quarter.astype(str) + " " + d.dt.year.astype(str)
    if m["profit"]:
        df["Profit Margin %"] = (df[m["profit"]] / df[m["sales"]] * 100).round(2)

    df.to_csv("store_sales_clean.csv", index=False)
    print(f"Saved store_sales_clean.csv with {len(df)} rows")

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "store_sales_india.csv")
