budget = int(input("Enter your budget: "))
city = input("Enter city: ")
service = input("Enter service: ")

score = 0

if budget > 50000:
    score = score + 40

if city in["rajkot","ahmedabad","surat"]:
    score = score + 30

if service in["seo","app"]:
    score = score + 30

if score >= 70:
    print("hot lead") 
elif score >= 40:
    print("warm lead")
else:
    print("cold lead")                  