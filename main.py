"""Entry for make.fun's "Vibe Check" bounty.

Writes one line naming the vibe my codebase gives off to /output/entry.txt.
"""

import os

LINE = (
    "My codebase gives off 'hotel that rents rooms by the hour' vibes: "
    "everything works, nobody asks questions, and the comments all use "
    "fake names."
)


def entry_text() -> str:
    """The one line this entry submits."""
    return LINE


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry_text())


if __name__ == "__main__":
    main()
