
import utils
from collections import Counter

keywords = []

while True:

    print("\n===== KEYWORD TOOL =====")
    print("1. Enter Keywords")
    print("2. Clean and Dedupe")
    print("3. Word Count and Long-tail Keywords")
    print("4. Find Top Words")
    print("5. Save to keywords.txt")
    print("6. Exit")

    choice = input("Enter your choice: ").strip()

    # Option 1
    if choice == "1":

        data = input("Enter keywords separated by comma: ")

        if data.strip() == "":
            print("Please enter keywords!")
        else:
            keywords = data.split(",")
            print("Keywords added successfully!")

    # Option 2
    elif choice == "2":

        if not keywords:
            print("Please enter keywords first!")
        else:
            keywords = utils.clean_keywords(keywords)
            print("Cleaned Keywords:", keywords)

    # Option 3
    elif choice == "3":

        if not keywords:
            print("Please enter keywords first!")
        else:
            total = sum(utils.word_count(k) for k in keywords)

            print("Total Word Count:", total)
            print("Long-tail Keywords:")

            found = False

            for k in keywords:
                if utils.word_count(k) > 3:
                    print(k)
                    found = True

            if not found:
                print("No long-tail keywords found.")

    # Option 4
    elif choice == "4":

        if not keywords:
            print("Please enter keywords first!")
        else:
            all_words = []

            for k in keywords:
                all_words.extend(k.split())

            top_words = Counter(all_words)

            print("Top 5 Words:")

            for word, count in top_words.most_common(5):
                print(word, ":", count)

    # Option 5
    elif choice == "5":

        if not keywords:
            print("No keywords to save!")
        else:
            try:
                with open("keywords.txt", "w") as file:
                    for k in keywords:
                        file.write(k + "\n")

                print("Keywords saved successfully!")

            except OSError:
                print("Error while saving file!")

    # Option 6
    elif choice == "6":
        print("Thank you for using Keyword Tool!")
        break

    # Wrong choice
    else:
        print("Invalid choice! Enter 1 to 6.")
