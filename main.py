#!/usr/bin/env python3
"""Write the one-line birthday excuse to entry.txt."""

import os

# The timezone joke works because it flips lateness into earliness: instead of
# admitting the birthday was missed, it claims the celebration already happened
# somewhere the calendar is ahead -- so the recipient is still young and the
# sender is merely early, turning an apology into a compliment.
ENTRY_TEXT = (
    "I remembered your birthday perfectly; I just celebrated it in a timezone "
    "where I'm still early and you're still young."
)


def write_entry() -> str:
    """Write ENTRY_TEXT to entry.txt and return the path that was written."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT)
    return path


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
