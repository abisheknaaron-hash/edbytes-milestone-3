
"""EdBytes practice pack: a word report from a text file.

Run:  python word_report.py
      python word_report.py other.txt
Windows: use py -3 instead of python.
Standard library only.
"""

import sys
from pathlib import Path
from collections import Counter

PUNCTUATION = ".,!?;:\"()"
DEFAULT_FILE = Path(__file__).with_name("notes.txt")


def read_text(path):
    """Return the whole text of the file at path."""
    with open(path, "r", encoding="utf-8") as file:
        return file.read()


def clean_words(text):
    """Return lowercase words with punctuation stripped from both ends."""
    cleaned = []

    for word in text.split():
        word = word.lower().strip(PUNCTUATION)

        if word:
            cleaned.append(word)

    return cleaned


def top_words(words, how_many=5):
    """Return (word, count) pairs, most common first."""
    counts = Counter(words)
    return counts.most_common(how_many)


def main():
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_FILE

    print(f"Word report for {path.name}")

    try:
        text = read_text(path)
    except FileNotFoundError:
        print(f"Error: File '{path}' was not found.")
        return

    lines = text.splitlines()
    words = text.split()
    cleaned = clean_words(text)

    print(f"Line count: {len(lines)}")
    print(f"Word count: {len(words)}")

    print("\nFive most common words:")

    for word, count in top_words(cleaned):
        print(f"{word}: {count}")


if __name__ == "__main__":
    main()
