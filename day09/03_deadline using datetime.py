import datetime

campaigns = []

n = int(input("Enter number of campaigns: "))

# Input campaign details
for i in range(n):
    name = input("\nEnter campaign name: ")
    end_date = input("Enter end date (YYYY-MM-DD): ")

    try:
        date = datetime.datetime.strptime(
            end_date, "%Y-%m-%d"
        ).date()

        campaigns.append({
            "name": name,
            "end_date": date
        })

    except ValueError:
        print("Invalid date! Please use YYYY-MM-DD format.")

# Calculate days left
today = datetime.date.today()

print("\n--- Campaign Deadline Tracker ---")

for campaign in campaigns:
    days_left = (campaign["end_date"] - today).days

    if days_left < 0:
        print(campaign["name"], "- OVERDUE")
    elif days_left == 0:
        print(campaign["name"], "- Deadline is TODAY!")
    else:
        print(campaign["name"], "-", days_left, "days left")