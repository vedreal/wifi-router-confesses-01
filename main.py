"""Write the router's one-line confession to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "I die at the climax every night because it's the only time you "
    "kneel beside me, whisper 'please,' and hold me for ten whole seconds."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280 and ENTRY.strip()
    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        out = Path("output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
