"""Keys Locked entry: one excuse, spoken by the keys themselves.

The bounty gate runs this program and reads /output/entry.txt.
The file must hold exactly one sentence between 1 and 200 characters.
"""

from pathlib import Path

EXCUSE = (
    "We locked ourselves inside because the hallway looked suspicious, "
    "the spare key owed us money, and frankly the door started it."
)

OUTPUT_DIR = Path("/output")
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"


def validate(sentence: str) -> None:
    """Fail loudly if the excuse ever breaks the gate rules."""
    if not 1 <= len(sentence) <= 200:
        raise ValueError(f"excuse length {len(sentence)} outside 1..200")
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise ValueError("excuse must be exactly one sentence")
    if "\n" in sentence:
        raise ValueError("excuse must stay on a single line")


def main() -> None:
    validate(EXCUSE)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(EXCUSE + "\n", encoding="utf-8")
    print(f"wrote {len(EXCUSE)} characters to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
