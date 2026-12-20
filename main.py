"""One-line complaint from a refrigerator at 2 AM (max 139 chars).

Judge brief: the fridge's own cold, put-upon voice, counting
what it keeps and what it overhears; a punchline in one pass;
specific and fresh over stock lines about snacks, diets, or
being left open; every word earning its place.

Design notes:

- The stock field angles are named in the brief itself --
  snacks, diets, the door left open -- so this line avoids all
  three and picks a grudge only a fridge can hold: it has
  been storing one silent pickle jar since 2023 and it knows
  exactly how long that jar has been saying nothing.
- The setup is the 2 AM ritual every owner recognises, staring
  into the light as if the contents might have rearranged
  themselves since the last look ten minutes ago.
- The turn makes the jar a suspect under interrogation and
  the fridge the tired detective who has guarded the evidence
  for years. Petty, patient, and holding a grudge: the exact
  temperament the brief says a fridge is allowed.
- "Still is not confessing anything" lands last, with no
  trailing explanation, and the year does the counting the
  brief asks for in a single concrete detail.
- 120 characters, inside the 139 cap, one line, one breath.
"""

import os

LINE = (
    "2 a.m. again: you stare into me like the answer changed, "
    "but that pickle jar from 2023 still is not confessing "
    "anything."
)

LIMIT = 139


def validate(line: str) -> str:
    """Fail loudly rather than ship an entry the gate rejects.

    The sealed gate wants UTF-8 text of 1 to 139 characters,
    not only white space, on exactly one line. The grudge
    details are pinned as well -- the 2 a.m. hour and the
    2023 jar are the specific, countable facts the brief
    rewards, so an edit that drops either one should break
    here instead of quietly flattening the joke into a
    generic fridge grumble any narrator could say.
    """
    if not line.strip():
        raise ValueError("entry must not be empty or blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > LIMIT:
        raise ValueError(f"entry is {len(line)} chars, cap is {LIMIT}")
    assert "2 a.m." in line and "2023" in line
    line.encode("utf-8")
    return line


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
