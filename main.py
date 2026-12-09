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

from pathlib import Path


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
    parts = LINE.split(", ")
    assert len(parts) == 2, "line must split into exactly 2 comma-separated parts"
    assert all(part for part in parts), "each comma-separated part must be non-empty"
    Path(OUTPUT_PATH).write_bytes(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
