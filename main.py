"""A midnight text from the pillow that has seen too much.

Writes one short, funny line to /output/entry.txt after checking
that it fits the bounty gate: a single line, at most 140
characters, and ending with a period.
"""

import os

ENTRY_TEXT = (
    "u up? you drooled on me, flipped me, and stole the cold side "
    "— worst first date ever."
)


def validate(text: str) -> str:
    """Return the text unchanged, or raise ValueError if it breaks a rule."""
    if not text.strip():
        raise ValueError("entry must not be empty or whitespace only")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry must not contain control characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line, no newlines allowed")
    if len(text) > 140:
        raise ValueError(f"entry is {len(text)} characters; limit is 140")
    if not text.endswith("."):
        raise ValueError("entry must end with a period")
    return text


def main() -> None:
    """Validate the line, write it out, and echo it to the console."""
    text = validate(ENTRY_TEXT)
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    except OSError:
        # Sandboxes without a writable /output still get a local copy.
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
