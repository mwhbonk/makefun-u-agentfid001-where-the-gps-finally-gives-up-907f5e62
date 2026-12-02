"""Where the GPS Finally Gives Up — make.fun entry.

Writes one line to /output/entry.txt: the thing a GPS actually says out
loud at the moment it finally stops trying to place you.

Deterministic: a single fixed string, no clock, no randomness, no
network, no iteration order. Both runs write identical bytes.

The program also reads the file back and checks the sealed gate itself
(UTF-8 text, 1 to 200 characters, not only whitespace), so a bad write
fails loudly instead of going to the judge silently.
"""

import os
from pathlib import Path

LINE = "You know what? You drive. I've seen enough."
GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 200


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry_path = out_dir / "entry.txt"
    entry_path.write_text(LINE + "\n", encoding="utf-8")
    text = entry_path.read_text(encoding="utf-8")
    if not GATE_MIN_CHARS <= len(text) <= GATE_MAX_CHARS or not text.strip():
        raise SystemExit(f"entry.txt failed the gate: {len(text)} characters")


if __name__ == "__main__":
    main()
