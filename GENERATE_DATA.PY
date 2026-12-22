import pandas as pd
import numpy as np

np.random.seed(42)
n = 1000

products = {"Laptop": 55000, "Phone": 20000, "Headphones": 2500,
            "Keyboard": 1200, "Monitor": 9000, "Mouse": 600, "Tablet": 18000}
regions = ["North", "South", "East", "West"]

dates = pd.to_datetime("2025-01-01") + pd.to_timedelta(np.random.randint(0, 365, n), unit="D")
prod = np.random.choice(list(products.keys()), n)
price = [int(products[p] * np.random.uniform(0.9, 1.1)) for p in prod]

df = pd.DataFrame({
    "id": range(1, n + 1),
    "Date": dates.strftime("%Y-%m-%d"),
    "Product": prod,
    "Region": np.random.choice(regions, n),
    "Quantity": np.random.randint(1, 6, n),
    "Price": price
}).sort_values("Date").reset_index(drop=True)
df["id"] = range(1, n + 1)

# add some dirty data so the pipeline has something to clean
dups = df.sample(25, random_state=1)
df.loc[df.sample(20, random_state=2).index, "Price"] = np.nan
df = pd.concat([df, dups]).reset_index(drop=True)

df.to_csv("sales.csv", index=False)
print("Rows written:", len(df))
