"""The Funniest Out-of-Office Reply for New Year's Day.

Writes one single-sentence out-of-office reply, 1-280 characters, to
/output/entry.txt. The joke winks at the auto-reply moment itself: the
auto-reply is on duty, sober and punctual, yet completely unable to
help, and that still puts it ahead of the sender's resolutions.

Deterministic: the same bytes on every run. No network, no input
files, no environment secrets. Run as: python3 -P -s main.py
"""

import os
from pathlib import Path

ENTRY = (
    "I'm out of office for New Year's Day, so this auto-reply is on "
    "duty: sober, punctual, and completely unable to help you, which "
    "still puts it ahead of my resolutions."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, must be 1-280"
    assert text.count(".") == 1 and text.endswith("."), "one sentence only"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
