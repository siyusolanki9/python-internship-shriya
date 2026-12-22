import pandas as pd

# Create sample data
data = {
    "campaign": ["Summer Sale", "Brand Awareness", "Lead Generation",
                 "Product Launch", "Retargeting"] * 20,

    "date": ["2026-01-01", "2026-01-02", "2026-01-03",
             "2026-01-04", "2026-01-05"] * 20,

    "impressions": [5000, 6000, 7000, 8000, 9000] * 20,
    "clicks": [100, 150, 200, 250, 300] * 20,
    "spend": [500, 600, 700, 800, 900] * 20,
    "conversions": [10, 15, 0, 20, 25] * 20
}

# Create DataFrame
df = pd.DataFrame(data)

# Save CSV file
df.to_csv("ads_data.csv", index=False)

print("CSV file created successfully!")

# Read CSV file
df = pd.read_csv("ads_data.csv")

print("\nFirst 5 Rows:")
print(df.head())

print("\nShape:")
print(df.shape)

print("\nColumns:")
print(df.columns.tolist())