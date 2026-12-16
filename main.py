"""Emit a short guide for counting multi-select survey answers."""

import os

GUIDE = """Tally Every Multi-Select Answer in One Cell (Excel 365)

Paste in D2:
=LET(x,TRIM(TEXTSPLIT(TEXTJOIN(",",TRUE,B2:B500),,",",TRUE)),SORT(HSTACK(UNIQUE(x),COUNTIF(x,UNIQUE(x))),2,-1))

How it works: TEXTJOIN pools B2:B500, TEXTSPLIT breaks the pool at commas, TRIM tidies spaces, then UNIQUE + COUNTIF tally each distinct pick and SORT ranks them high to low.

Try it: B2 "Red, Blue", B3 "Blue, Green", B4 "Red" -> Red 2, Blue 2, Green 1.

Reach for it when a form export crams several choices into one cell per respondent and you need totals per option, not per person.

Quick checks:
- #SPILL! : clear the cells below/right so results can spill.
- #CALC! : every source cell is blank; add data first.
- #NAME? : TEXTSPLIT needs Microsoft 365.
- Comma inside an option name? Switch the separator to semicolons everywhere.
- Same pick twice in one cell counts twice; clean duplicates upstream if unwanted.
- Rows past 500 are ignored (widen the range); blank cells are skipped.
"""


def checked_guide(text=GUIDE, limit=1000):
    """Return text unchanged, failing loudly if it busts the limit."""
    assert len(text) <= limit, f"guide is {len(text)} chars, limit {limit}"
    assert "TEXTSPLIT" in text and "Red 2, Blue 2, Green 1" in text
    return text


def write_entry(path="/output/entry.txt"):
    guide = checked_guide()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(guide)
    return len(guide)


def main():
    print(write_entry())


if __name__ == "__main__":
    main()
