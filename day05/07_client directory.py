clients = {
    1: {"name": "Rahul", "service": "SEO", "fee": 15000, "city": "Rajkot"},
    2: {"name": "Priya", "service": "Web Design", "fee": 8000, "city": "Ahmedabad"},
    3: {"name": "Amit", "service": "App Development", "fee": 20000, "city": "Rajkot"},
    4: {"name": "Neha", "service": "SEO", "fee": 12000, "city": "Surat"},
    5: {"name": "Karan", "service": "Marketing", "fee": 9000, "city": "Ahmedabad"}
}

print("Clients paying above 10000:")

for client in clients.values():
    if client["fee"] > 10000:
        print(client["name"], "-", client["fee"])

city_group = {}

for client in clients.values():
    city = client["city"]
    name = client["name"]

    if city not in city_group:
        city_group[city] = []

    city_group[city].append(name)

print("\nClients grouped by city:")

for city, names in city_group.items():
    print(city, ":", names)