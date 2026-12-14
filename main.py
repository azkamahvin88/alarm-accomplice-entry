"""Alarm Accomplice — a one-line excuse, in the clock's own voice.

The joke is a reframe: after hundreds of mornings spent being slapped
silent in the middle of ringing, the clock stops reading its job as
waking the sleeper and starts reading it as keeping the sleeper's
secret. A wake-up call becomes an accomplice, and the most loyal
thing an accomplice can do is sleep in alongside you.
"""

import os
from pathlib import Path

EXCUSE = (
    "After 400 mornings of being slapped silent mid-ring, I took the hint: "
    "you don't want a wake-up call, you want an accomplice "
    "— so today I slept in with you."
)


def output_path() -> Path:
    """Where the entry file belongs, honouring the sandbox override."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(folder) / "entry.txt"


def check_written(target: Path) -> None:
    """Read the entry back and refuse anything the gate would refuse.

    The file must hold exactly the excuse, byte for byte: UTF-8 text of
    1 to 200 characters on a single line, never whitespace alone. A
    trailing newline, a stray second line, or a mangled em dash all
    fail here, loudly, instead of failing silently in the sandbox.
    """
    raw = target.read_bytes()
    if raw != EXCUSE.encode("utf-8"):
        raise SystemExit(f"entry mismatch: {raw!r} is not the excuse")
    text = raw.decode("utf-8")
    if not 1 <= len(text) <= 200:
        raise SystemExit(f"entry is {len(text)} characters, outside 1-200")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must stay on one line")
    if not text.strip():
        raise SystemExit("entry is only whitespace")


def main() -> None:
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(EXCUSE, encoding="utf-8")
    check_written(target)
    print(f"wrote {len(EXCUSE)} characters to {target}")


if __name__ == "__main__":
    main()
