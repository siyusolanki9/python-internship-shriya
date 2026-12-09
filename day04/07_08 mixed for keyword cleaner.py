keywords = []

for i in range(50):
    x = input("Enter keyword: ")
    keywords.append(x)

cleaned = []

for x in keywords:
    x = x.strip().lower()

    if x != "" and x not in cleaned:
        cleaned.append(x)

cleaned.sort()

removed = 50 - len(cleaned)

print("\nCleaned Keywords:", cleaned)
print("Keywords Removed:", removed)

print("Longest Keyword:", max(cleaned, key=len))
print("Shortest Keyword:", min(cleaned, key=len))

print("\nLong-tail Keywords:")

for x in cleaned:
    if len(x.split()) > 3:
        print(x)