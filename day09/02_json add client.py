import json

# 5 clients with nested services list
clients = [
    {"name": "Rahul", "city": "Rajkot", "services": ["SEO", "Website"]},
    {"name": "Priya", "city": "Ahmedabad", "services": ["Social Media", "SEO"]},
    {"name": "Amit", "city": "Surat", "services": ["Website", "PPC"]},
    {"name": "Neha", "city": "Rajkot", "services": ["SEO", "Content"]},
    {"name": "Krisha", "city": "Ahmedabad", "services": ["PPC", "Social Media"]}
]

# Save data to JSON file
with open("clients.json", "w") as file:
    json.dump(clients, file, indent=4)

print("5 clients saved successfully!")

# Load data from JSON file
with open("clients.json", "r") as file:
    data = json.load(file)

print("\nClient Data:")
print(data)

# Add a new client
new_client = {
    "name": "Meet",
    "city": "Vadodara",
    "services": ["SEO", "Website"]
}

data.append(new_client)

# Save updated data again
with open("clients.json", "w") as file:
    json.dump(data, file, indent=4)

print("\nNew client added successfully!")