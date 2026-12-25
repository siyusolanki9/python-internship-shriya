
import pandas as pd

# Functions
def calculate_ctr(clicks, impressions):
    if impressions == 0:
        return 0
    return (clicks / impressions) * 100


def calculate_cpc(spend, clicks):
    if clicks == 0:
        return 0
    return spend / clicks


# Class
class CampaignReport:

    def __init__(self, path):
        self.path = path

    def generate_report(self):

        try:
            df = pd.read_csv(self.path)

            # Calculate CTR and CPC
            df["CTR"] = df.apply(
                lambda row: calculate_ctr(
                    row["clicks"], row["impressions"]
                ), axis=1
            )

            df["CPC"] = df.apply(
                lambda row: calculate_cpc(
                    row["spend"], row["clicks"]
                ), axis=1
            )

            # Total calculations
            total_spend = df["spend"].sum()
            total_clicks = df["clicks"].sum()
            total_conversions = df["conversions"].sum()

            overall_ctr = calculate_ctr(
                total_clicks, df["impressions"].sum()
            )

            best = df.loc[df["conversions"].idxmax()]
            worst = df.loc[df["CPC"].idxmax()]

            # Print Report
            print("\n===== CAMPAIGN REPORT =====")
            print("Total Spend:", total_spend)
            print("Total Clicks:", total_clicks)
            print("Total Conversions:", total_conversions)
            print("Overall CTR:", round(overall_ctr, 2), "%")
            print("Best Campaign:", best["campaign"])
            print("Worst Campaign by CPC:", worst["campaign"])

            # Save Summary Report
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
            print("Error: CSV file not found!")

        except Exception as e:
            print("Error:", e)


# Automatically create campaigns.csv
data = {
    "campaign": ["Google Ads", "Facebook Ads",
                 "Instagram Ads", "SEO Campaign"],
    "impressions": [10000, 8000, 12000, 15000],
    "clicks": [500, 400, 600, 750],
    "conversions": [50, 30, 70, 60],
    "spend": [2500, 2000, 3000, 1500]
}

pd.DataFrame(data).to_csv("campaigns.csv", index=False)

print("campaigns.csv created successfully!")

# User Input
path = input("Enter CSV path: ")

# Create Object
report = CampaignReport(path)
report.generate_report()
