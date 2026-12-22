import pandas as pd
import json

# load the raw file (utf-8-sig removes the strange characters before order_id)
df = pd.read_csv("data/superstore_raw.csv", encoding="utf-8-sig")

df["order_date"] = pd.to_datetime(df["order_date"], format="%m/%d/%Y")
df["ship_date"] = pd.to_datetime(df["ship_date"], format="%m/%d/%Y")

print(df.isna().sum().sum(), "missing values")
print(df.duplicated().sum(), "duplicate rows")   # kept, could be two same items in one order

df.to_csv("data/superstore_clean.csv", index=False, date_format="%Y-%m-%d")

# put the needed columns inside the web dashboard
ids = {o: i for i, o in enumerate(df["order_id"].unique())}
rows = [[d.year, d.month, r, c, s, sc, round(sa, 2), round(p, 2), ids[o]]
        for d, r, c, s, sc, sa, p, o in zip(df.order_date, df.region, df.category,
            df.segment, df.subcategory, df.sales, df.profit, df.order_id)]

html = open("dashboard_template.html").read()
open("dashboard.html", "w").write(html.replace("__DATA__", json.dumps(rows, separators=(",", ":"))))
print("dashboard.html created")
