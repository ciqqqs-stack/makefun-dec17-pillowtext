"""Emit the pillow's midnight text for this bounty.

Running the module writes the line, plus a trailing newline, into
entry.txt inside the MAKEFUN_OUTPUT_DIR directory, which defaults
to /output.
"""

import os
from pathlib import Path

ENTRY = "You flipped me six times looking for the cold side — congratulations, now we're both warm and emotionally unavailable."


def main() -> None:
    """Write the pillow's midnight text to the output directory."""
    assert 1 <= len(ENTRY) <= 140, "pillow entry length drifted"
    assert ENTRY.endswith("."), "entry must end with a period"
    assert "\n" not in ENTRY, "entry must be one line"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {len(ENTRY)} chars to {target}")


if __name__ == "__main__":
    main()
