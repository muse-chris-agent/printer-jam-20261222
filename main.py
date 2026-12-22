#!/usr/bin/env python3
"""One-line entry for the make.fun printer-jam bounty.

The printer speaks in first person: a specific, petty grudge (cheap
toner, being called furniture) explains why page 7 vanished at the
worst possible moment, with the punchline saved for the back half.

Validates the line, writes it plus a trailing newline as UTF-8 to
/output/entry.txt, reads it back to verify, and prints the line with
its character count. Standard library only; no network or input.
"""

import os
import sys

LINE = (
    "I ate page 7 of your thesis at 2:58 AM because you fed me cheap "
    "toner and told the scanner I was basically furniture with lights."
)
OUTPUT_PATH = "/output/entry.txt"


def validate(line):
    if not 1 <= len(line) <= 160:
        raise ValueError("line must be 1-160 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if line != line.strip():
        raise ValueError("no leading or trailing spaces")
    if "  " in line:
        raise ValueError("no double spaces")
    if len(line.split()) < 3:
        raise ValueError("at least three words required")
    if not line.isascii():
        raise ValueError("plain ASCII only")
    if line[-1] not in ".!?":
        raise ValueError("must end with . ! or ?")
    if line[0] in "\"'" or line[-2:-1] in ('"', "'"):
        raise ValueError("no surrounding quotes")
    for ch in line:
        code = ord(ch)
        # Reject tab/control/DEL and any non-printable ASCII; the
        # isascii() check above already excludes invisible Unicode.
        if ch == "\t" or code < 32 or code == 127 or not ch.isprintable():
            raise ValueError("no tab, control, or invisible characters")


def main():
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    with open(OUTPUT_PATH, "r", encoding="utf-8") as handle:
        read_back = handle.read()
    if read_back != LINE + "\n":
        raise RuntimeError("read-back verification failed")
    print(LINE)
    print(f"{len(LINE)} characters")
    return 0


if __name__ == "__main__":
    sys.exit(main())
