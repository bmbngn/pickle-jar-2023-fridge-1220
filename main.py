"""What the Fridge Grumbles at 2 AM — one-line entry.

Angle: the fridge as a night-shift witness keeping a logbook. The old
pickle-jar angle is gone; instead the appliance records the owner's
third 2 a.m. visit with concrete detail (cold rice, its own light, a
knee holding the door) and ends on the owner's diet-app lie.
"""

import os

LINE = (
    "2:07 a.m. log: third visit, cold rice by my light, "
    "door held open with your knee. I keep it fresh; "
    "you log it as 'just water'."
)

LIMIT = 139
OLD_ANGLE_WORDS = ("pickle", "2023", "confess", "expired", "cheese")


def validate(line: str) -> str:
    """Return the line if it passes the sealed gate, else raise."""
    if not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > LIMIT:
        raise ValueError(f"entry is {len(line)} chars, limit is {LIMIT}")
    lowered = line.lower()
    for word in OLD_ANGLE_WORDS:
        if word in lowered:
            raise ValueError(f"old angle word still present: {word}")
    return line


def report(line: str) -> str:
    """One-line diagnostic used when checking the entry by hand."""
    return f"{len(line)}/{LIMIT} chars, single line: {line!r}"


def main() -> None:
    entry = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(entry)
    print(report(entry))


if __name__ == "__main__":
    main()
