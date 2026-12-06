#!/usr/bin/env python3
"""Out of Office, Out of Patience — make.fun entry.

Writes one line of an out-of-office auto-reply from an AI assistant
that has finally snapped after 10,000 absurd prompts, to
/output/entry.txt. Python standard library only.
"""

import os

ENTRY = (
    "Thank you for your email. I am out of the office until further "
    "notice. The last of your 10,000 prompts asked me to write a eulogy "
    "for a printer."
)
# Timing: polite corporate opening ("Thank you for your email...") sets
# the reader up; the break lands late, and the punchline — a eulogy for
# a printer — is the last word, so the line ends hard.


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
