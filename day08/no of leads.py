import csv
from collections import Counter

city_count = Counter()
service_count = Counter()
total_budget = 0

with open("leads.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        city_count[row["city"]] += 1
        service_count[row["service"]] += 1
        total_budget += int(row["budget"])

print("Leads per city:")
for city, count in city_count.items():
    print(city, count)

print("\nLeads per service:")
for service, count in service_count.items():
    print(service, count)

print("\nTotal Budget:", total_budget)