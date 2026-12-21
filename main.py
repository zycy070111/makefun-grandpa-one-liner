"""Grandpa's funniest one-liner, as a text he would actually send.

Why it lands: the hearing aids become a selective-listening device,
Grandma's chore list becomes background noise, and the grandkid is
recruited as the only channel Grandpa reliably tunes in to.
"""

import os
from pathlib import Path

LINE = (
    "I told Grandma my hearing aids only pick up compliments and dessert "
    "menus. She tested it with 'take out the trash.' I heard 'cake.' "
    "Come Sunday, bring cake. —Grandpa"
)
MAX_CHARS = 200


def output_dir() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    out = Path("/output")
    if out.is_dir() and os.access(out, os.W_OK):
        return out
    return Path(".")


def emit() -> None:
    assert LINE, "line must not be empty"
    assert LINE == LINE.strip(), "line must not be padded"
    assert "\n" not in LINE and "\r" not in LINE, "line must be single-line"
    assert len(LINE) <= MAX_CHARS, f"line exceeds {MAX_CHARS} characters"
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"{len(LINE)} characters")


if __name__ == "__main__":
    emit()
