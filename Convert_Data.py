import os
import pandas as pd 
df = pd.read_csv("sales.csv")
df.to_json("sales.json", orient="records", lines=True)
df.to_parquet("sales.parquet", index=False)
for f in ["sales.csv", "sales.json", "sales.parquet"]:
    print(f, round(os.path.getsize(f) / 1024), "kb")