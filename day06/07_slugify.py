def slugify(text):
    text = text.lower()
    text = text.replace(" ", "-")
    return text

text = input("Enter title: ")
print("Slug:", slugify(text))