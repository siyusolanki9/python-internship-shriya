import pandas as pd

# Read CSV
df = pd.read_csv("ads_data.csv")

# Calculate CTR
df["CTR"] = (df["clicks"] / df["impressions"]) * 100

# Calculate CPC
df["CPC"] = df["spend"] / df["clicks"]

# Calculate Cost Per Conversion
df["cost_per_conversion"] = (
    df["spend"] / df["conversions"].replace(0, float("nan"))
)

# Save processed data
df.to_csv("ads_processed.csv", index=False)

print("Processed data saved successfully!")