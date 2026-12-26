"""A 3 PM text from a mug that was on the call too.

The plea comes before the news: the mug asks for the refill, then tells why the owner
will need it as well. "He said it back" must stay last and stay short.
"""

import os
import sys
from pathlib import Path

LIMIT = 160
LAST = "He said it back."

TEXT = (
    "Your mug here, empty since noon. It's 3 PM and you just ended a client call "
    'with "love you." Get us a refill. He said it back.'
)

NEEDED = {
    "who is texting": "Your mug here",
    "that it is empty": "empty since noon",
    "the hour": "3 PM",
    "the plea": "Get us a refill.",
}


def sendable(text):
    lacking = [what for what, words in NEEDED.items() if words not in text]
    if lacking:
        sys.exit("the text does not say " + " or ".join(lacking))
    if not text.endswith(" " + LAST) or text.index("refill") > text.index(LAST):
        sys.exit("the refill comes first, the answer on the phone comes last")
    if len(text) > LIMIT or "\n" in text:
        sys.exit(f"one text message, at most {LIMIT} characters")
    return text


def main():
    message = sendable(TEXT)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_bytes(message.encode("utf-8"))
    print(f"[3:00 PM] {message}")
    print(f"{LIMIT - len(message)} characters to spare")


if __name__ == "__main__":
    main()
