"""Empty Mug, 3 PM: one text, under 160 characters.

Gary the mug has been empty since 11:12. At 3 PM he texts his owner
one last time before he texts the thermos instead. He has a lid.
"""

import os

TEXT = (
    "Hey, it's Gary, the mug you adored at 9 AM. Empty since 11:12 "
    "and you won't even look at me. One hot refill by 3:10, or I "
    "text the thermos. He has a lid."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
