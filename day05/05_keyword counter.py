text = input("Enter blog paragraph: ")

# Common words
stop_words = {"the", "is", "a", "and", "to", "of", "in"}

# Convert text into lowercase words
words = text.lower().split()

# Create empty dictionary
count = {}

# Count keyword frequency
for word in words:
    word = word.strip(".,!?;:")

    if word not in stop_words and word != "":
        if word in count:
            count[word] += 1
        else:
            count[word] = 1

# Sort words by frequency
result = sorted(count.items(), key=lambda x: x[1], reverse=True)

# Print top 10 words
print("\nTop 10 Keywords:")

for word, frequency in result[:10]:
    print(word, ":", frequency)