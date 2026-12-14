import csv

# Sample data
names = ["Rahul", "Priya", "Amit", "Neha", "Raj"]
cities = ["Rajkot", "Ahmedabad", "Surat", "Vadodara", "Junagadh"]
services = ["SEO", "Web Design", "App Development", "Digital Marketing"]

# Create CSV file
with open("leads.csv", "w", newline="", encoding="utf-8") as file:

    fieldnames = ["name", "phone", "city", "service", "budget"]

    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()

    # Generate 100 leads
    for i in range(100):
        writer.writerow({
            "name": names[i % 5],
            "phone": f"900000{i+1:04d}",
            "city": cities[i % 5],
            "service": services[i % 4],
            "budget": 10000 + (i * 1000)
        })

print("100 leads created successfully!")


# Read CSV file using DictReader
with open("leads.csv", "r", encoding="utf-8") as file:

    reader = csv.DictReader(file)

    for row in reader:
        print(row)