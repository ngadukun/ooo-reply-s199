"""Out-of-office auto-reply entry.

Design: the joke needs a recognisable away-message frame, a confession
that the absence is deliberate idleness, and a final beat that hands the
problem to whoever stayed. The last clause carries the laugh, so the
line ends there with nothing trailing after it.
"""

import os
from pathlib import Path

LINE = (
    "I'm out of office until Monday, bravely doing nothing. "
    "For emergencies, please contact someone who made the mistake of staying."
)


def output_path() -> Path:
    """Where the grader expects the entry text."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured) / "entry.txt"
    return Path("/output/entry.txt")


def check(line: str) -> str:
    """Hold the line to the gate: one line, 1 to 200 characters."""
    if "\n" in line or not line.strip():
        raise ValueError("entry must be a single non-blank line")
    if len(line) > 200:
        raise ValueError(f"entry is {len(line)} characters, over the 200 cap")
    return line


def main() -> None:
    check(LINE)
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
