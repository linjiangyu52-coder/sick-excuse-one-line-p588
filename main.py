"""Write the one-line sick-day excuse entry to /output/entry.txt.

The excuse is a single line of at most 160 characters, as the
competition requires. Running this file validates the line before
writing it, so a bad edit fails loudly instead of scoring zero.
"""

import os

EXCUSE = (
    "Sorry, I can't come in: my fever hit 103, I apologized to my pillow "
    "for its performance review, then tried to clock in on the microwave twice."
)

MAX_CHARS = 160
OUTPUT_PATH = "/output/entry.txt"


def validate(text: str) -> str:
    """Return the excuse unchanged if it fits the competition rules."""
    if not text.strip():
        raise ValueError("excuse must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"excuse is {len(text)} chars, limit is {MAX_CHARS}")
    return text


def main() -> None:
    text = validate(EXCUSE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
