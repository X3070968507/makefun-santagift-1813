"""Write Santa's excuse for delivering the wrong gift to /output/entry.txt."""

from pathlib import Path

LINE = (
    "Ho ho ho, sorry! The elves sorted you under 'nice-ish' — "
    "and at the North Pole, nice-ish gets socks, not a pony."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
