import csv

try:
    with open("leads.csv", "r") as file:

        reader = csv.DictReader(file)

        if not reader.fieldnames:
            print("Sorry! The file is empty.")

        elif not all(col in reader.fieldnames
                     for col in ["name", "city", "budget"]):
            print("Error: Wrong columns in CSV file.")

        else:
            print("Reading leads...")

            for row in reader:
                try:
                    budget = float(row["budget"])

                    print("Name:", row["name"])
                    print("City:", row["city"])
                    print("Budget:", budget)

                except ValueError:
                    print("Invalid budget for:", row["name"])

except FileNotFoundError:
    print("Sorry! leads.csv file not found.")

except Exception as e:
    print("Something went wrong:", e)