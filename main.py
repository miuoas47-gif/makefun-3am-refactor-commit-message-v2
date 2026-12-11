#!/usr/bin/env python3
"""Print a 3 a.m. refactor commit message, in one line.

The line goes to stdout, exactly one line, every run. The same line is
also written to entry.txt in the grader's output directory
($MAKEFUN_OUTPUT_DIR, /output in the sandbox), where the judge reads it.
"""

import os

LINE = "Refactored the scheduler at 3 a.m.; tests pass, it works, and I will deny everything by morning"


def main():
    print(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        # No writable output directory (e.g. a local run): stdout is the
        # deliverable, so never fail the run over the file.
        pass


if __name__ == "__main__":
    main()
