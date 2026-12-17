"""Write Grandma's funniest one-line text to /output/entry.txt.

The joke is built from three things that make a text unmistakably
Grandma's: a secret the recipient must keep from their mother, a
church social circle she has quietly turned into a business, and a
proud sign-off. Specific beats generic -- pew three, not "church";
Venmo, not "the phone" -- so the line lands in a single read.
"""

import os

# Drafts considered, kept so the choice below is auditable.
CANDIDATES = [
    "Honey, I told the church ladies you moved away, so now your slice of pie is mine. Love, Grandma",
    "Sweetheart, I put your photo on the fridge and the leftovers behind it. One of them will bring you home. Love, Grandma",
    "Don't tell your mother: the church ladies now Venmo me for pie, and I'm the richest sinner in pew three. Love, Grandma",
]

# The winner: a secret, a scheme, and a title she has awarded herself.
LINE = CANDIDATES[2]

MAX_CHARS = 120


def validate(line: str) -> str:
    """Return the line if it passes the contest gate, else raise."""
    if not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, limit is {MAX_CHARS}")
    line.encode("utf-8")  # gate requires UTF-8 text
    return line


def main() -> None:
    line = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line)
    print(line)
    print(f"{len(line)}/{MAX_CHARS} characters")


if __name__ == "__main__":
    main()
