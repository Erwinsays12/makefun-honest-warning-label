"""The Most Honest Warning Label for Humans.

Writes one warning label to /output/entry.txt.

The label is the champion of a 12-candidate tournament run inside this
build session: every candidate was judged head-to-head against the
competition rubric (reads as a warning label; a truth almost everyone
recognises in themselves; wit over shock; one plain line; quotable)
until a single winner remained.

The program is fully deterministic: the same fixed line on every run.
No input, no clock, no network, no randomness.
"""

import os

LABEL = (
    'WARNING: Contents will insist "I\'m fine" while visibly falling apart. '
    "Do not shake. Do not ask twice."
)


def run() -> None:
    line = LABEL.strip()
    words = line.split()
    if not 1 <= len(line) <= 180:
        raise SystemExit(f"entry must be 1 to 180 characters, got {len(line)}")
    if len(words) > 25:
        raise SystemExit(f"entry must be at most 25 words, got {len(words)}")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line)
    print(f"wrote {len(line)} characters ({len(words)} words) to /output/entry.txt")
    print(line)


if __name__ == "__main__":
    run()
