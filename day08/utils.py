def clean_keywords(items):
    cleaned = []

    for word in items:
        word = word.strip().lower()

        if word and word not in cleaned:
            cleaned.append(word)

    return sorted(cleaned)