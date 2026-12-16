"""Write the spreadsheet-formula entry to /output/entry.txt.

The competition gate accepts 1-1000 characters, so the entry text is
checked against that cap before it is written out.
"""

import os

ENTRY = """Tally Every Multi-Select Answer in One Cell (Excel 365)

Formula (paste into D2):
=LET(x,TRIM(TEXTSPLIT(TEXTJOIN(",",TRUE,B2:B500),,",",TRUE)),SORT(HSTACK(UNIQUE(x),COUNTIF(x,UNIQUE(x))),2,-1))

Example: column B holds each respondent's picks.
B2  Red, Blue
B3  Blue, Green
B4  Red
Result spilling from D2:
Red    2
Blue   2
Green  1

Use it when a form export packs several choices into one cell per person: no more splitting, unpivoting and pivot-counting hundreds of rows after every export.

Error checklist:
- #SPILL!: clear cells below and right of D2; the result needs room.
- #CALC!: all B cells blank. #NAME?: no TEXTSPLIT; needs Microsoft 365.
- An option containing a comma splits in two: change both commas in the formula to semicolons, export picks separated by ";".
- Count doubled: same pick twice in one cell counts twice; dedupe that cell.
- Rows past 500 ignored: widen B2:B500. Blank rows are skipped.
"""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, f"entry is {len(ENTRY)} chars, gate is 1000"
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "output"
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
