import pandas as pd
import sqlite3

df = pd.read_csv("sales.csv")
df = df.drop_duplicates()
df = df.dropna()

conn = sqlite3.connect("sales.db")
df.to_sql("sales", conn, if_exists="replace", index=False)
conn.close()

print("Done. Rows loaded:", len(df))


