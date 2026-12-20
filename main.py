"""The Gas-Station Muffin.

One line about a birthday celebrated early on the 14th with a gas-station muffin, written to the entry file for the forgotten-birthday bounty.
"""

from pathlib import Path

MESSAGE = "I didn't forget your birthday; I celebrated it on the 14th with a gas-station muffin, then panicked when the calendar insisted the 19th was still coming."
LIMIT = 200
OUTBOX = Path("/output/entry.txt")


def guard(text):
    """Reject anything that is not one tidy line within the limit."""
    if not text:
        raise ValueError("the line is empty")
    if len(text) > LIMIT:
        raise ValueError(f"line runs {len(text)} chars, limit {LIMIT}")
    if text != text.strip():
        raise ValueError("line has stray edge whitespace")
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("line must stay on one line")


def send():
    guard(MESSAGE)
    OUTBOX.parent.mkdir(parents=True, exist_ok=True)
    OUTBOX.write_text(MESSAGE, encoding="utf-8")
    stored = OUTBOX.read_text(encoding="utf-8")
    if stored != MESSAGE:
        raise OSError("stored line does not match the source")
    print(f"line stored: {len(MESSAGE)} of {LIMIT} chars, {len(MESSAGE.split())} words")


if __name__ == "__main__":
    send()
