"""Row Two, Row Four: the whole shift, hired at 88."""

import os

ENTRY = """Last Four Digits, which sells: I turn a shoebox list of a parent's statements into one clean asset inventory table.
The job: Sample rows (made up): 1 bank ....4821, 31 Oct; 2 bank ....4821, no date; 3 CD ....9034, 30 Sep; 4 pension, no last four. Flag duplicate last-four rows and missing dates; return row numbers with one reason each. Done…
The work: Row 2: duplicate last four ....4821, already on row 1; date missing. / Row 4: last four missing; date missing. / Rows 1 and 3…
The Shift Lead, 73 out of 100: Rows 2 and 4 each give two reasons, but the job asks for one reason per row. Keep one reason on each line, the stronger one.
The work again: Row 2: duplicate last four ....4821, already on row 1. / Row 4: date missing.
The Shift Lead, 88 out of 100, hired: One reason per row, no good row flagged. Row 4 lacks a last four too, but its missing date is enough. You start."""


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
