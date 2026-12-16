"""Write the multi-select tally formula guide to /output/entry.txt."""

from pathlib import Path

LINES = [
    "Tally Every Multi-Select Answer in One Cell (Excel 365)",
    "",
    "Paste into any empty cell (answers in B2:B500):",
    '=LET(x,TRIM(TEXTSPLIT(TEXTJOIN(",",TRUE,B2:B500),,",",TRUE)),'
    "SORT(HSTACK(UNIQUE(x),COUNTIF(x,UNIQUE(x))),2,-1))",
    "",
    "It spills a two-column ranking: each option and its pick count, most-picked first.",
    "",
    "Example:",
    "B2: Red, Blue",
    "B3: Blue, Green",
    "B4: Red",
    "Result: Red 2 / Blue 2 / Green 1",
    "",
    "Use when: a form export packs several choices into one cell per person and you need a tally without splitting columns by hand.",
    "",
    "Error checklist:",
    "- #SPILL!: clear the cells below/right of the formula.",
    "- #CALC!: every cell in B2:B500 is blank.",
    "- #NAME?: you need Microsoft 365 (LET/TEXTSPLIT/HSTACK).",
    "- An option itself contains a comma: switch the form separator and both commas in the formula to semicolons.",
    "- Same option twice in one cell counts twice; dedupe that row first if that is wrong.",
    "- Rows past 500 are ignored; blank rows are skipped. Widen B2:B500 if your export is longer.",
]


def main() -> None:
    guide = "\n".join(LINES) + "\n"
    assert 1 <= len(guide) <= 1000, f"guide is {len(guide)} chars, must be 1-1000"
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(guide, encoding="utf-8")
    print(f"wrote {len(guide)} chars to {output}")


if __name__ == "__main__":
    main()
