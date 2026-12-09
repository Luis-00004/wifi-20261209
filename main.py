#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint -- make.fun entry.

Writes one line of comedy about a Wi-Fi password to /output/entry.txt.
Python 3.13, standard library only.

Angle: landlord / rent -- the Wi-Fi password as a rent-collection
tool. The landlord rotates the password on the 1st of every month,
and the punchline reframes that rotation: it is the only rent
reminder that ever worked. The password is not the setup, it is
the mechanism.
"""

LINE = (
    "My landlord changes the Wi-Fi password on the 1st of every month, "
    "and it's the only rent reminder that ever worked."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 140


def validate(line: str) -> None:
    """Validate the line before anything is written to disk."""
    assert 1 <= len(line) <= MAX_CHARS, (
        f"line is {len(line)} chars, must be 1-{MAX_CHARS}"
    )
    assert line == line.strip(), "line has leading/trailing whitespace"
    assert line.strip(), "line must not be only whitespace"
    assert "\n" not in line, "line must be exactly one line"
    assert "\r" not in line, "line must not contain carriage returns"


def main() -> None:
    validate(LINE)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
