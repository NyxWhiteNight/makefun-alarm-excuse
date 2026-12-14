"""A tiny script with one job: deliver the alarm clock's side of the story.

The humor is the reversal: the clock kept its promise at seven, the human
renegotiated with a slap, and somehow the clock still took the blame for
trusting the new terms. Everything below exists just to ship that line
unchanged and prove it fits the gate before writing it out.
"""

import os
from pathlib import Path

# The excuse is split where the snooze slap lands, purely for readability;
# joining the halves restores the exact sentence that gets judged.
OPENING = 'I did my job at 7:00. You slapped me, called it "five more minutes," '
CLOSING = "then blamed me for believing you."
ENTRY = OPENING + CLOSING


def check_excuse(text):
    """Refuse anything that would break the one-line contest gate."""
    if text != text.strip():
        raise ValueError("the excuse cannot hide behind stray whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("one line only: the alarm does not get a second paragraph")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"excuse is {len(text)} characters; the gate allows 1 to 200")


def output_file():
    """Where the finished line belongs, honoring the runner's override."""
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main():
    check_excuse(ENTRY)
    output_file().write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
