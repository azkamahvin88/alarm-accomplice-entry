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
    """Where the entry file belongs, honouring the sandbox override.

    An unset or empty MAKEFUN_OUTPUT_DIR means the sandbox default,
    /output; a set value is used exactly as given, so a local run can
    point at a scratch folder without touching the real destination.
    """
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(folder) / "entry.txt"


def check_excuse() -> bytes:
    """Validate the line itself before it ever reaches disk.

    Catching a bad edit here — a line that grew past 200 characters,
    picked up a newline, or lost its words — keeps the failure next to
    its cause. Returns the exact UTF-8 bytes to write.
    """
    if not 1 <= len(EXCUSE) <= 200:
        raise SystemExit(f"excuse is {len(EXCUSE)} characters, outside 1-200")
    if "\n" in EXCUSE or "\r" in EXCUSE:
        raise SystemExit("excuse must stay on one line")
    if not EXCUSE.strip():
        raise SystemExit("excuse is only whitespace")
    return EXCUSE.encode("utf-8")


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
    payload = check_excuse()
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    # Write raw bytes, not text, so no platform newline translation can
    # ever append or alter a byte: the file is the line, nothing else.
    target.write_bytes(payload)
    check_written(target)
    print(f"wrote {len(EXCUSE)} characters to {target}")


if __name__ == "__main__":
    main()
