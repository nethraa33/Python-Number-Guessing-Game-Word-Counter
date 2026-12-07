
import re
from collections import Counter

print("================================")
print("          WORD COUNTER")
print("================================")

file_name = input("Enter text file name: ")

try:
    with open(file_name, "r", encoding="utf-8") as file:
        text = file.read()

    words = re.findall(r"\b[a-zA-Z0-9']+\b", text.lower())

    if not words:
        print("The file is empty or has no words.")

    else:
        word_count = Counter(words)

        print("\nTotal words:", len(words))
        print("\nMost common words:")

        sorted_words = word_count.most_common()

        for word, count in sorted_words:
            print(word, ":", count)

except FileNotFoundError:
    print("Error: File not found. Please check the file name.")

except OSError:
    print("Error: Unable to read the file.")
