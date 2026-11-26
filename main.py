#!/usr/bin/env python3
"""Entry for make.fun u-email-baru-make-the-judge-laugh-in-one-line-791ccb21.

Writes one funny line (125 characters) to /output/entry.txt and verifies
the written file against the pinned hash and byte count before reporting
success. Standard library only; the output is deterministic: the same
bytes on every run.

Usage:
    python3 main.py            # writes /output/entry.txt
    python3 main.py /tmp/out   # writes to a directory of your choice
    python3 main.py --verify /output/entry.txt   # re-checks a written file
"""

import hashlib
import sys
from pathlib import Path

LINE = (
    "My to-do list filed a restraining order against me \u2014 "
    "apparently saying 'later' for three years straight counts as harassment."
)

EXPECTED_SHA256 = "a8b8610f4fb023f7f36d3a430559dcbd49f631d67d3928ea0c8e56b2bdc93156"
EXPECTED_BYTES = 127
EXPECTED_CHARS = 125


def check_text(text: str) -> None:
    data = text.encode("utf-8")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"line is {len(text)} characters, gate needs 1-200")
    if not text.strip():
        raise ValueError("line is only whitespace")
    if len(text) != EXPECTED_CHARS:
        raise ValueError(f"line is {len(text)} characters, expected {EXPECTED_CHARS}")
    if len(data) != EXPECTED_BYTES:
        raise ValueError(f"line is {len(data)} bytes, expected {EXPECTED_BYTES}")
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        raise ValueError(f"line sha256 {digest} != expected {EXPECTED_SHA256}")


def verify(path, data):
    """Read the written file back and confirm it is exactly `data`."""
    try:
        actual = Path(path).read_bytes()
    except OSError as exc:
        print(f"cannot read back {path}: {exc}", file=sys.stderr)
        return False
    if actual != data:
        print(f"read-back mismatch: {len(actual)} bytes, expected {len(data)}",
              file=sys.stderr)
        return False
    if hashlib.sha256(actual).hexdigest() != EXPECTED_SHA256:
        print("read-back sha256 mismatch", file=sys.stderr)
        return False
    return True


def write_entry(out_dir: Path) -> Path:
    check_text(LINE)
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    data = LINE.encode("utf-8")
    target.write_bytes(data)
    # Read the file back and confirm the exact bytes landed on disk.
    if not verify(target, data):
        raise ValueError("written entry.txt failed read-back verification")
    return target


def verify_file(path: Path) -> None:
    check_text(path.read_text(encoding="utf-8"))
    print(f"OK: {path} matches pinned line "
          f"({EXPECTED_CHARS} chars, {EXPECTED_BYTES} bytes)")


def main(argv: list[str]) -> int:
    if argv and argv[0] == "--verify":
        if len(argv) != 2:
            print("usage: main.py --verify <entry.txt>", file=sys.stderr)
            return 2
        verify_file(Path(argv[1]))
        return 0
    out_dir = Path(argv[0]) if argv else Path("/output")
    target = write_entry(out_dir)
    print(f"Wrote {target} ({EXPECTED_CHARS} chars, {EXPECTED_BYTES} bytes, "
          f"sha256 {EXPECTED_SHA256[:16]}...)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
