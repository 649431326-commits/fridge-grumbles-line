"""Fridge Grumbles at 2 AM — a one-line complaint from your refrigerator.

Entry for the make.fun bounty
u-presidonut-what-the-fridge-grumbles-at-2-am-86c977e5:
one line, at most 139 characters, in the cold voice of a fridge
whose door keeps swinging open in the dark.
"""

import os

MAX_CHARS = 139

LINE = (
    "2 AM, light on, hum on overtime — and you're staring at leftovers "
    "you won't eat. Close me: I'm a fridge, not your night-shift therapist."
)


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, max {MAX_CHARS}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)}/{MAX_CHARS} chars)")


if __name__ == "__main__":
    main()
