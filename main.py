#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope — program entry.

Writes the one-line entry to /output/entry.txt (the file the judge reads).
Stdlib only; no network, no files outside this repository.
"""
import os
from pathlib import Path

LINE = "Pisces: Saturn squares your merge queue, and the conflict you resolve on Friday will return Monday wearing a different filename."


def main() -> None:
    assert 1 <= len(LINE) <= 159, f"line must be 1-159 chars, got {len(LINE)}"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(LINE, encoding="utf-8")
    print(f"wrote {out_path} ({len(LINE)} chars)")


if __name__ == "__main__":
    main()

# Why this line works (niche: merge conflict, not a generic bug joke):
# Beat 1 (setup): Saturn squares the merge queue — astrology frame, dev target.
# Beat 2 (escalation): the Friday conflict you already resolved comes back.
# Beat 3 (punchline): it returns Monday wearing a different filename — same
# conflict, new disguise, so the fix never sticks. Jury fit: humour from the
# relatable loop + freshness from a niche nobody else in the field mined.
