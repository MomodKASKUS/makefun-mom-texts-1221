"""One-line mom-learned-to-text message for the make.fun bounty.

Writes the entry as a single line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt).
"""

import os
from pathlib import Path

ENTRY = (
    "HELLO SON THIS IS MOM. I LEARNED TEXTING. WHY IS THE PHONE SHOUTING. "
    "CALL ME ON THE PHONE YOU ARE HOLDING."
)
MAX_CHARS = 120


def validate(entry: str) -> str:
    """Enforce the bounty rules: exactly one line, within the char limit."""
    if not entry or "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single non-empty line")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, limit is {MAX_CHARS}")
    return entry


def main() -> None:
    validate(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
