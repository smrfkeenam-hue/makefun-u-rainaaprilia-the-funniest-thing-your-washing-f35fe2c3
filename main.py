"""The Funniest Thing Your Washing Machine Would Say.

Writes one first-person line in the washing machine's voice to
$MAKEFUN_OUTPUT_DIR/entry.txt.

The line: the machine counts the socks, finds one missing, and — instead
of confessing to the old sock-eating gag — smugly blames the duvet cover.
Pure Python stdlib, no network.
"""

import os
from pathlib import Path

ENTRY = "I counted 47 socks in, 46 out. I am not saying I ate one. I am saying check the duvet."

MIN_CHARS = 1
MAX_CHARS = 280


def main() -> None:
    out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    out_dir.mkdir(parents=True, exist_ok=True)

    # Sealed gate, mirrored here: 1-280 chars, not only whitespace.
    if not (MIN_CHARS <= len(ENTRY) <= MAX_CHARS):
        raise SystemExit(
            f"entry is {len(ENTRY)} chars, outside the 1-{MAX_CHARS} gate"
        )
    if not ENTRY.strip():
        raise SystemExit("entry is only whitespace")
    if ENTRY != ENTRY.strip():
        raise SystemExit("entry has leading or trailing whitespace")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise SystemExit("entry must be a single line")

    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")

    # Round-trip check: what the grader reads must be exactly the entry,
    # byte for byte, with no trailing newline added.
    written = target.read_bytes()
    if written != ENTRY.encode("utf-8"):
        raise SystemExit("round-trip mismatch: written file differs from entry")
    if written.endswith(b"\n"):
        raise SystemExit("written file has a trailing newline")

    print(f"wrote {len(ENTRY)} chars to {target}: {ENTRY}")


if __name__ == "__main__":
    main()
