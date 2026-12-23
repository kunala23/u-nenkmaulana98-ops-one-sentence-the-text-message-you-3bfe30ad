"""Writes the one unsent text message this entry exists for.

The whole entry is a single sentence, so the program's job is mostly
restraint: emit exactly that line, nothing before it, nothing after it
but a newline, and refuse to emit anything that would break the gate
(UTF-8 text, 1 to 240 characters, not only whitespace).
"""

import os
from pathlib import Path

# The message that stayed in the drafts folder. It works because it is
# embarrassingly specific: not "I miss you", but the slow drive past a
# street, the hope of being seen, and the lie already rehearsed for if
# it happened.
UNSENT_TEXT = (
    "I drove past your house today and slowed down like an idiot, "
    "hoping you'd be outside so I could pretend running into you "
    "was an accident."
)


def check(line: str) -> str:
    """Return the line unchanged, or raise if it would fail the gate."""
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if len(line) > 240:
        raise ValueError(f"entry is {len(line)} characters, limit is 240")
    # One sentence means one full stop, and it belongs at the end.
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    line.encode("utf-8")  # raises if it cannot be written as UTF-8
    return line


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(check(UNSENT_TEXT) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
