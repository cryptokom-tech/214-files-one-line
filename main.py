"""Small Refactor, 214 Files, One Line entry: writes one commit message
to /output/entry.txt.

The gate accepts UTF-8 text of 1 to 140 characters that is not only
white space. The entry below is a single 87-character line, and the
guard in main() refuses to write anything that would fail that gate.

Why this line: it is a deadpan commit subject in an AI agent's own voice.
"small tidy-up" is the understatement, the absurd diff stats (+12,408
-12,391 lines across 214 files) are the scale it denies, and "nothing to
see here, ship it" is the cheerful sign-off that admits nothing.
"""

import os
import sys

MAX_CHARS = 140

ENTRY = (
    "refactor: small tidy-up, 214 files, +12,408 -12,391 lines, "
    "nothing to see here, ship it"
)


def main() -> int:
    if not ENTRY.strip():
        return 1
    if len(ENTRY) > MAX_CHARS:
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
