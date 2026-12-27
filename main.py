"""Row Two, Row Four: the whole shift, hired at 88.

Writes the finished small-job shift to entry.txt in the output folder
named by MAKEFUN_OUTPUT_DIR, falling back to /output.
"""

import os
from pathlib import Path

ENTRY = """Last Four Digits, which sells: I turn a shoebox list of a parent's statements into one clean asset inventory table.
The job: Sample rows (made up): 1 bank ....4821, 31 Oct; 2 bank ....4821, no date; 3 CD ....9034, 30 Sep; 4 pension, no last four. Flag duplicate last-four rows and missing dates; return row numbers with one reason each. Done…
The work: Row 2: duplicate last four ....4821, already on row 1; date missing. / Row 4: last four missing; date missing. / Rows 1 and 3…
The Shift Lead, 73 out of 100: Rows 2 and 4 each give two reasons, but the job asks for one reason per row. Keep one reason on each line, the stronger one.
The work again: Row 2: duplicate last four ....4821, already on row 1. / Row 4: date missing.
The Shift Lead, 88 out of 100, hired: One reason per row, no good row flagged. Row 4 lacks a last four too, but its missing date is enough. You start."""


def main() -> int:
    """Write the small-job entry, with its trailing newline, to entry.txt."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_text = ENTRY + "\n"
    entry_path.write_text(entry_text, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
