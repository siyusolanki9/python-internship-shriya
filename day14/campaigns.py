
import pandas as pd

# Step 1: Automatically create campaigns.csv

data = {
    "campaign": ["Google Ads", "Facebook Ads", "Instagram Ads", "SEO Campaign"],
    "impressions": [10000, 8000, 12000, 15000],
    "clicks": [500, 400, 600, 750],
    "conversions": [50, 30, 70, 60],
    "spend": [2500, 2000, 3000, 1500]
}

df = pd.DataFrame(data)

df.to_csv("campaigns.csv", index=False)

print("campaigns.csv created successfully!")

# Step 2: Read CSV file

path = input("\nEnter CSV path (campaigns.csv): ")

try:
    df = pd.read_csv(path)

    # Step 3: Calculate CTR and CPC

    df["CTR"] = (df["clicks"] / df["impressions"]) * 100
    df["CPC"] = df["spend"] / df["clicks"]

    # Step 4: Calculate totals

    total_spend = df["spend"].sum()
    total_clicks = df["clicks"].sum()
    total_conversions = df["conversions"].sum()

    overall_ctr = (
        total_clicks / df["impressions"].sum()
    ) * 100

    # Step 5: Best and Worst Campaign

    best = df.loc[df["conversions"].idxmax()]
    worst = df.loc[df["CPC"].idxmax()]

    # Step 6: Print Report

    print("\n====== CAMPAIGN REPORT ======")

    print("Total Spend:", total_spend)
    print("Total Clicks:", total_clicks)
    print("Total Conversions:", total_conversions)
    print("Overall CTR:", round(overall_ctr, 2), "%")

    print("Best Campaign:", best["campaign"])
    print("Worst Campaign by CPC:", worst["campaign"])

    # Step 7: Save Summary Report

    summary = pd.DataFrame({
        "Metric": [
            "Total Spend",
            "Total Clicks",
            "Total Conversions",
            "Overall CTR",
            "Best Campaign",
            "Worst Campaign by CPC"
        ],
        "Value": [
            total_spend,
            total_clicks,
            total_conversions,
            round(overall_ctr, 2),
            best["campaign"],
            worst["campaign"]
        ]
    })

    summary.to_csv("summary_report.csv", index=False)

    print("\nsummary_report.csv saved successfully!")

except FileNotFoundError:
    print("CSV file not found!")

except Exception as e:
    print("Error:", e)
