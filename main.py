"""Entry for the make.fun competition: The Funniest One-Line Excuse for Being Late.

Writes one short, believable excuse to /output/entry.txt.
"""

import os

EXCUSE = (
    "Sorry I'm late — my cat sat on my keys, stared me down, "
    "and collected her five-minute cuddle tax."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 140, len(EXCUSE)
    assert EXCUSE.strip() == EXCUSE and "\n" not in EXCUSE
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(EXCUSE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
