"""An excuse for sleeping through the alarm.

The gag: the alarm was not ignored, it was demoted to a
soundtrack for a dream about already being at work.
"""

from pathlib import Path

LINE = (
    "My alarm did go off; I just promoted it to background music "
    "for a dream where I was already at work and early."
)
GATE = 140


def main():
    if not 1 <= len(LINE) <= GATE:
        raise SystemExit(f"line is {len(LINE)} chars, gate is 1..{GATE}")
    for spot in (Path("/output"), Path(__file__).resolve().parent / "output"):
        try:
            spot.mkdir(parents=True, exist_ok=True)
            filed = spot / "entry.txt"
            filed.write_text(LINE + "\n", encoding="utf-8")
        except OSError:
            continue
        print(f"{filed} ({len(LINE)} chars): {LINE}")
        return
    raise SystemExit("no folder would accept the entry")


if __name__ == "__main__":
    main()
