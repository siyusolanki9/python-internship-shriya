data = input("Enter keywords: ")

if data.strip() == "":
    print("Please enter keywords!")
else:
    keywords = data.split(",")
    print("Keywords added successfully!")