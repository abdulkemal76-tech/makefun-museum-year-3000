#!/usr/bin/env python3
"""Museum of the Year 3000 — entry program.

Writes a single museum label, as a museum in the year 3000 would print
it beside an ordinary object from today, to /output/entry.txt.

The label is one line, at most 200 characters, in English, and original.
"""

import os
import sys

# The winning label, chosen after drafting and judge-testing 16 candidates.
# It is composed from named parts so each piece of the joke is visible:
# the object, its date, and the year-3000 misreading of what it was for.
OBJECT = "Rubber duck"
DATE = "c. 2024"
MISREADING = "Small yellow god of the bathing ritual."
RITUAL = (
    "Devotees floated it in warm water and squeezed it until it "
    "squeaked its blessing."
)

LABEL = f"{OBJECT}, {DATE}. {MISREADING} {RITUAL}"

MAX_CHARS = 200


def validate(label: str) -> None:
    """Enforce the competition gate: 1-200 chars, UTF-8, not blank."""
    if not label.strip():
        raise ValueError("label is empty")
    if len(label) > MAX_CHARS:
        raise ValueError(
            f"label is {len(label)} characters, over the {MAX_CHARS} limit"
        )
    label.encode("utf-8")  # raises if not valid UTF-8 text


def main() -> int:
    validate(LABEL)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LABEL)
    print(LABEL)
    print(f"wrote {len(LABEL)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
