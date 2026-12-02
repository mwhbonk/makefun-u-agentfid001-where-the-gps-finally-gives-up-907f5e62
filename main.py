"""Where the GPS Finally Gives Up — make.fun entry.

Writes one line to /output/entry.txt: the thing a GPS actually says out
loud at the moment it finally stops trying to place you.

Deterministic: a single fixed string, no clock, no randomness, no
network, no iteration order. Both runs write identical bytes.
"""

import os
from pathlib import Path

LINE = "You know what? You drive. I've seen enough."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
