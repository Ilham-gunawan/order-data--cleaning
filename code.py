# Copyright (c) 2026 Ilham Gunawan. All Rights Reserved. 
# This code is provided solely for portfolio evaluation purposes.
# Unauthorized copying, modification, distribution, or use of this code is strictly prohibited.
# Provided "AS IS", without warranty of any kind, express or implied. for any damages arising from its use.


import pandas as pd
import numpy as np
from pathlib import Path

BASE = Path(__file__).resolve().parent
df = pd.read_csv(BASE / "data_pesanan_kotor.csv")

missing_before = df.isna().sum()

print("Total Missing Values & Quantity Anomalies")
print("Missing values:", df.isna().sum().sum())
print("Quantity <= 0:", (df["quantity"] <= 0).sum())
print("Quantity > 100:", (df["quantity"] > 100).sum())
print("Duplicates:", df.duplicated().sum())

print("Rows before:", len(df))
df = df.drop_duplicates(keep="first")
print("Rows after:", len(df))

string_cols = ["customer_name", "email", "city", "product", "category", "status"]
for col in string_cols:
    df[col] = df[col].str.strip()

df["price"] = df["price"].astype(str).str.replace(r"[Rp\s\.]", "", regex=True)
df["price"] = pd.to_numeric(df["price"], errors="coerce")

df["customer_name"] = df["customer_name"].str.title()
df["city"] = df["city"].str.title()
df["status"] = df["status"].str.title()

df["phone"] = df["phone"].astype(str)
df["phone"] = df["phone"].str.replace(r"[+\-\s]", "", regex=True)
df["phone"] = df["phone"].str.replace(r"^62", "0", regex=True)
df["phone"] = df["phone"].replace("nan", np.nan)

df.loc[
    (~df["email"].str.contains("@", na=False)) & (df["email"] != "No Email"), "email"
] = "No Email"

d = df["order_date"].astype(str).str.strip()
iso = pd.to_datetime(d, format="%Y-%m-%d", errors="coerce")
dmy = pd.to_datetime(d, format="%d/%m/%Y", errors="coerce")
mdy = pd.to_datetime(d, format="%B %d, %Y", errors="coerce")
df["order_date"] = iso.fillna(dmy).fillna(mdy).dt.strftime("%Y-%m-%d")

df["payment_method"] = df["payment_method"].str.upper().str.strip()
df["payment_method"] = (
    df["payment_method"]
    .str.replace("EWALLET", "E-WALLET")
    .str.replace("CREDIT CARD", "KARTU KREDIT")
    .str.replace("TRANSFER BANK", "TRANSFER")
)

df.loc[df["quantity"] <= 0, "quantity"] = np.nan
df.loc[df["quantity"] > 100, "quantity"] = np.nan

fsop = {
    "customer_name": "Unknown",
    "email": "Not Provided",
    "city": "Unknown",
    "order_date": "Unknown Date",
    "phone": "Not Provided",
    "quantity": df["quantity"].median(),
}

df["price"] = df["price"].fillna(df.groupby("product")["price"].transform("median"))

df_clean = df.fillna(fsop)

email_mask = df_clean["email"].str.contains("@", na=False)
df_clean.loc[email_mask, "email"] = df_clean.loc[email_mask, "email"].str.replace(
    r"@.*$", "@example.com", regex=True
)

phone_mask = (df_clean["phone"] != "Not Provided") & (df_clean["phone"].str.len() >= 8)
df_clean.loc[phone_mask, "phone"] = df_clean.loc[phone_mask, "phone"].apply(
    lambda x: str(x)[:4] + "XXXX" + str(x)[-4:]
)

print(
    pd.DataFrame(
        {
            "before": missing_before,
            "after_coerce": df.isna().sum(),
            "after_fillna": df_clean.isna().sum(),
        }
    )
)

print(df_clean.isna().sum())
print("\nStatus Category Accomplished:", df_clean["status"].unique())

total_status = df_clean.groupby("status").size().sort_values(ascending=False)
print(total_status)

df_clean.to_excel(BASE / "Sales_Report_Cleaned.xlsx", index=False)
print(df_clean)
print("Done:)")
