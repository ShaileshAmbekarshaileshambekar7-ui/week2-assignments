import pandas as pd, numpy as np

n = 100_000
df = pd.DataFrame({
    "order_id": range(1, n + 1),
    "city": np.random.choice(["chennai", "mumbai", "delhi"], n),
    "amount": np.random.randint(100, 5000, n)
})
df.to_csv("sales.csv", index=False)             