"""Write the doomsday prediction entry to /output/entry.txt.

Deterministic, stdlib only, no network. The entry is one line: the
day the world ends, and a short funny reason. The joke is the date
itself: 2029 is not a leap year, so February 29, 2029 does not exist
-- the leap day arrives in a year that never had one, and the
universe would rather delete itself than admit the mistake.
"""

import os

ENTRY = (
    "February 29, 2029: the leap day turns up in a year that doesn't "
    "have one, so the universe deletes itself rather than admit the error."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
