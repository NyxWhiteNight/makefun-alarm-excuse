"""Entry for the make.fun bounty 'The Funniest One-Line Excuse Your Alarm Clock Gave for Not Waking You'.

Writes a single deadpan one-liner to entry.txt in the output directory
given by MAKEFUN_OUTPUT_DIR, defaulting to /output.
"""

import os

ENTRY = 'I did my job at 7:00. You slapped me, called it "five more minutes," then blamed me for believing you.'


def validate_entry(text):
    if not text or not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be between 1 and 200 characters")


def main():
    validate_entry(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
