
def clean_keywords(items):
    cleaned = []

    for item in items:
        item = item.strip().lower()

        if item and item not in cleaned:
            cleaned.append(item)

    return sorted(cleaned)


def word_count(text):
    return len(text.split())
