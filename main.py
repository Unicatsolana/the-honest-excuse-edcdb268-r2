"""Emit the excuse line the grader reads from entry.txt."""

from pathlib import Path
import sys

LINE = (
    "Sorry, I finished at 2 and sat on it, because last time I sent work "
    "early you asked if I had capacity for two more, and I needed this "
    "one to look difficult."
)


def emit() -> None:
    if not 1 <= len(LINE) <= 280 or "\n" in LINE or not LINE.strip():
        raise ValueError("excuse line outside the 1-280 character gate")
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output")
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    emit()
