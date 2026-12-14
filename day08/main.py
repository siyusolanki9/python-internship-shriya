from utils import clean_keywords

# Read keywords
with open("keywords.txt", "r", encoding="utf-8") as file:
    keywords = file.readlines()

# Clean keywords
result = clean_keywords(keywords)

# Write cleaned keywords
with open("cleaned_keywords.txt", "w", encoding="utf-8") as file:
    for word in result:
        file.write(word + "\n")

print("Keywords cleaned successfully!")
print("Total keywords:", len(result))