"""Entry for: Your Game Character's One-Line Yelp Review of How You Play.

Writes the one-line entry to /output/entry.txt when /output exists,
otherwise to ./entry.txt, with no trailing newline.
"""

import os

SENTENCE = '★★☆☆☆ — he skipped my entire tragic backstory, then hoarded 99 healing potions "for later" and died holding all of them.'


def validate(sentence):
    if not sentence:
        raise ValueError("entry must not be empty")
    if "\n" in sentence or "\r" in sentence or "\t" in sentence:
        raise ValueError("entry must be a single line without tabs")
    for char in sentence:
        code = ord(char)
        if code < 32 or code == 127:
            raise ValueError("entry must not contain control characters")
    if len(sentence) > 199:
        raise ValueError("entry must be at most 199 characters")
    if "★★☆☆☆" not in sentence:
        raise ValueError("entry must contain the star marker ★★☆☆☆")
    return sentence


def main():
    entry = validate(SENTENCE)
    if os.path.isdir("/output"):
        output_path = "/output/entry.txt"
    else:
        output_path = "./entry.txt"
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(entry)
    print(entry)


if __name__ == "__main__":
    main()
