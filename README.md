# EdBytes Milestone 3 – Word Report from a Text File

## Project Overview
A Python program that reads a text file and generates a word report.

## Features
- Reads files using UTF-8 encoding.
- Counts lines and words.
- Converts words to lowercase.
- Removes punctuation from both ends of words.
- Displays the five most common cleaned words.
- Handles missing files with a friendly error message.

## Technologies
- Python 3
- pathlib
- collections.Counter

## How to Run

```bash
python word_report.py
```

To analyse another file:

```bash
python word_report.py other.txt
```

## Test Results

**Normal test (`notes.txt`):**
- Line count: 11
- Word count: 108
- the: 8
- and: 6
- reading: 5
- books: 4
- library: 3

**Missing-file test:**
- Friendly file-not-found message displayed.
- No traceback or crash.

Full outputs are available in `output-notes.txt` and `output-missing.txt`.

## What I Changed
Completed the TODOs in the supplied Python script by implementing file reading, word cleaning, word counting and missing-file handling.

## What I Learned
I learned how to read text files using UTF-8 encoding, clean words using lowercase and strip(), and count frequent words using Counter.

## Completion
All four required Milestone 3 checks passed.