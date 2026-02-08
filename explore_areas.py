import pandas as pd

df = pd.read_csv("data/dld_transactions.csv", usecols=["area_name_en"], low_memory=False)

area_counts = (
    df["area_name_en"]
    .value_counts()
    .head(20)
)

print(area_counts)
