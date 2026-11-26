"""The Internet in One Word — variant B (character).

Chosen word: "unwell".
The internet, diagnosed in one word: not evil, not broken, just
clinically unwell — and it refuses to see a doctor.
"""

import os

WORD = "unwell"  # 6 chars, no trailing newline: the file IS the word.
NEWLINE = ""  # Deliberate: gate counts characters; a bare word is cleanest.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(WORD + NEWLINE)
    # Best-effort copy next to the repo root for local inspection;
    # the grader sandbox may be read-only, so never let this fail.
    try:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(WORD + NEWLINE)
    except OSError:
        pass


if __name__ == "__main__":
    main()
