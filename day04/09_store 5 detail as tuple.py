clients = []

for i in range(5):
    name = input("Enter client name: ")
    city = input("Enter city: ")
    fee = int(input("Enter monthly fee: "))

    clients.append((name, city, fee))

total = 0

print("\nClient Details:")

for name, city, fee in clients:
    print(name, city, fee)
    total = total + fee

print("Total Monthly Revenue =", total)