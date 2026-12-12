def clean_keywords(words):
    cleaned = []

    for word in words:
        word = word.strip().lower()

        if word != "" and word not in cleaned:
            cleaned.append(word)

    return sorted(cleaned)

keywords = [" Python ", "JAVA", "python", " HTML ", "Java"]

print(clean_keywords(keywords))