"""Gate runner for the cat-name one-liner entry (Miso story)."""
import json
import os
from pathlib import Path

LIMIT = 280
NICKNAME = "miso-bowl-keeper"
SOURCE = Path(__file__).resolve().parent / "entry.txt"
DEST = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")


def load():
    raw = SOURCE.read_bytes()
    text = raw.decode("utf-8")
    return text.strip()


def audit(line):
    notes = {}
    notes["chars"] = len(line)
    notes["within_limit"] = notes["chars"] <= LIMIT
    notes["single_line"] = ("\n" not in line) and ("\r" not in line)
    notes["mentions_name"] = "Miso" in line
    notes["tells_story"] = ("bowl" in line) and ("morning" in line)
    return notes


def main():
    line = load()
    notes = audit(line)
    notes["size_bytes"] = SOURCE.stat().st_size
    notes["clean"] = all(v for v in notes.values() if isinstance(v, bool))
    DEST.mkdir(parents=True, exist_ok=True)
    (DEST / "entry.txt").write_text(line + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({"subject": "catname", "nick": NICKNAME, "notes": notes}))


if __name__ == "__main__":
    main()
