"""Write Santa's excuse for delivering the wrong gift to /output/entry.txt."""

import os
from pathlib import Path

LINE = (
    "Ho ho ho, sorry! The elves filed you under 'nice-ish' — "
    "and at the North Pole, nice-ish gets socks, not a pony."
)


def main() -> None:
    # The gate accepts 1-200 characters of UTF-8 text; fail loudly if the
    # line ever drifts outside that window instead of shipping a dud.
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        raise ValueError("entry line must be 1-200 non-blank characters")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    # Write to a sibling temp file and rename, so entry.txt is never
    # observed half-written and reruns stay byte-for-byte deterministic.
    tmp = output.with_name("entry.txt.tmp")
    tmp.write_text(LINE + "\n", encoding="utf-8")
    os.replace(tmp, output)


if __name__ == "__main__":
    main()
