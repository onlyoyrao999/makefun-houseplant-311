"""One Line From a Houseplant That Has Given Up.

Validates a single-line entry (1-160 chars) and writes it to entry.txt
in MAKEFUN_OUTPUT_DIR, falling back to /output.
"""

import os
from pathlib import Path

LINE = "Water me or don't; I've already written my will on this windowsill and left the sunlight to the cat."
MAX_CHARS = 160


def verify(line):
    if not line:
        raise ValueError("entry must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, max is {MAX_CHARS}")
    if line[-1] not in ".!?":
        raise ValueError("entry must end with punctuation")
    if "windowsill" not in line:
        raise ValueError("entry must mention the windowsill")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    return True


def main():
    verify(LINE)
    assert 1 <= len(LINE) <= MAX_CHARS, f"gate is 1-{MAX_CHARS} chars, got {len(LINE)}"
    assert LINE.strip() == LINE, "no padding around the plant's last words"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(f"Wrote {len(LINE)}-char entry to {out_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
