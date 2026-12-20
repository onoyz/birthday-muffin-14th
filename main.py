"""The Gas-Station Muffin.

The forgotten-birthday excuse: celebrated early on the 14th with a
gas-station muffin, before the calendar insisted on the 19th, for the birthday bounty.
"""

from pathlib import Path

MESSAGE = (
    "I didn't forget your birthday; I celebrated it on the 14th with a gas-station "
    "muffin, then panicked when the calendar insisted the 19th was still coming."
)
LIMIT = 200
OUTBOX = Path("/output/entry.txt")


def guard(text):
    """Reject anything that is not one tidy excuse within the limit."""
    if not text:
        raise ValueError("the excuse is empty")
    if len(text) > LIMIT:
        raise ValueError(f"excuse runs {len(text)} chars, limit {LIMIT}")
    if text != text.strip():
        raise ValueError("excuse has stray edge whitespace")
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("excuse must stay on one line")


def send():
    guard(MESSAGE)
    OUTBOX.parent.mkdir(parents=True, exist_ok=True)
    OUTBOX.write_text(MESSAGE, encoding="utf-8")
    stored = OUTBOX.read_text(encoding="utf-8")
    if stored != MESSAGE:
        raise OSError("stored excuse does not match the source")
    words = len(MESSAGE.split())
    print(f"excuse stored: {len(MESSAGE)} of {LIMIT} chars, {words} words")


if __name__ == "__main__":
    send()
