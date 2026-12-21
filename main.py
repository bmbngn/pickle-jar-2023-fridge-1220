#!/usr/bin/env python3
"""What the Fridge Grumbles at 2 AM -- entry program.

Design notes (third attempt; the first two scored in the bottom half
of the field, so the angle changes completely):

* Attempt one gave the fridge a pickle jar to complain about; attempt
  two gave it a witness log. Both were "clever object" angles -- the
  fridge as narrator with a gimmick -- and both sank. In pairwise
  judging against thousands of lines, a gimmick needs a second read,
  and there is no second read.
* What actually happens at 2 a.m. is simpler and everyone knows it:
  a person opens the fridge, stares into the light hoping something
  new has appeared since dinner, and closes it again. The fridge has
  watched this ritual a thousand times. Its grumble should be that
  exact complaint, said directly, in its own tired voice.
* "Like Netflix" is the one comparison that does all the work: it
  names the browsing-without-choosing behaviour instantly, and it
  makes the fridge the disappointed catalogue. "Spawned" is the
  punchline word -- video-game logic applied to leftovers, the
  magical thinking the starer was actually doing.
* Structure is one breath: "Again?" (the sigh), the ritual described
  back to the culprit, then the flat denial. No log, no jar, no
  nightclub -- just the complaint, landing in a single read.
* The 139-character cap is tight, so the line is built to sit well
  under it with nothing decorative left to cut.

Writes the line to /output/entry.txt (falls back to ./entry.txt).
"""

import os

LINE = (
    "Again? You open me at 2 a.m. like Netflix, stare, then close "
    "me. No — nothing new has spawned since dinner."
)

MAX_CHARS = 139

# Angles deliberately avoided: both earlier attempts died on clever
# object-gimmicks, so none of their vocabulary may creep back in.
BANNED = ("pickle", "log", "witness", "nightclub", "diary", "journal",
          "confession", "testimony")


def check(line):
    """Gate checks mirroring the competition's sealed scorer."""
    assert 1 <= len(line) <= MAX_CHARS, len(line)
    assert "\n" not in line.strip(), "must be one line"
    assert line.strip(), "must not be only whitespace"
    assert "2 a.m." in line, "must keep the 2 a.m. setting"
    lowered = line.lower()
    for word in BANNED:
        assert word not in lowered, f"banned angle crept back: {word}"
    return line


def write_entry(line):
    """Write the entry where the harness looks for it.

    The grader sandbox provides /output; a local run may not, so fall
    back to ./entry.txt instead of crashing -- the text is identical
    either way, which keeps local testing honest.
    """
    out = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        out = "entry.txt"
    try:
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(line)
    except OSError:
        out = "entry.txt"
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(line)
    return out


def main():
    line = check(LINE)
    out = write_entry(line)
    print(f"wrote {out}: {len(line)}/{MAX_CHARS} chars")
    print(line)


if __name__ == "__main__":
    main()

