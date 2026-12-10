import pandas as pd
from pathlib import Path

BASE = Path(__file__).resolve().parent

raw = pd.read_csv(BASE / "data_pesanan_kotor.csv").drop_duplicates(keep="first")
out = pd.read_excel(BASE / "Sales_Report_Cleaned.xlsx")

d = raw["order_date"].astype(str).str.strip()
expected = (
    pd.to_datetime(d, format="%Y-%m-%d", errors="coerce")
    .fillna(pd.to_datetime(d, format="%d/%m/%Y", errors="coerce"))
    .fillna(pd.to_datetime(d, format="%B %d, %Y", errors="coerce"))
    .dt.strftime("%Y-%m-%d")
    .fillna("Unknown Date")
)
check = pd.DataFrame({"order_id": raw["order_id"], "expected": expected})
m = check.merge(out[["order_id", "order_date"]], on="order_id")

print("Rows compared:", len(m))
print("Mismatch:", (m["expected"] != m["order_date"]).sum())
print(m[m["expected"] != m["order_date"]])

print(out.groupby("product")["price"].unique())
