import pandas as pd

df = pd.read_csv(
    "data/dld_transactions.csv",
    low_memory=False
)

print(f"Initial rows: {len(df)}")

# Keep ONLY sales transactions
df = df[df["trans_group_en"] == "Sales"]
print(f"After filtering Sales: {len(df)}")

# Focus on selected areas
selected_areas = [
    "Marsa Dubai",     # Dubai Marina
    "Burj Khalifa",    # Downtown Dubai
    "Business Bay"
]

df = df[df["area_name_en"].isin(selected_areas)]
print(f"After filtering areas: {len(df)}")

# Select only required columns
columns_to_keep = [
    "transaction_id",
    "instance_date",
    "area_name_en",
    "nearest_metro_en",
    "nearest_mall_en",
    "property_type_en",
    "property_sub_type_en",
    "rooms_en",
    "has_parking",
    "procedure_area",
    "actual_worth",
    "meter_sale_price"
]

df = df[columns_to_keep]


# Remove rows with missing critical values
df = df.dropna(subset=[
    "actual_worth",
    "procedure_area",
    "area_name_en"
])

# Convert date column
df["instance_date"] = pd.to_datetime(
    df["instance_date"],
    format="%d-%m-%Y",
    errors="coerce"
)

# Remove invalid dates
df = df.dropna(subset=["instance_date"])

# Remove zero or negative values
df = df[
    (df["actual_worth"] > 0) &
    (df["procedure_area"] > 0)
]

print(f"After cleaning: {len(df)} rows")

# Save cleaned dataset
output_path = "data/clean_dld_transactions.csv"
df.to_csv(output_path, index=False)

print("Clean dataset created successfully!")
print(f"Saved to: {output_path}")
