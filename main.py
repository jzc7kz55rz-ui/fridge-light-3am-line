"""Fridge-light witness statement, delivered as one line."""

from pathlib import Path

WITNESS = (
    "That's your sister's tiramisu, and 'just checking it's good' is not a "
    "serving size — at breakfast you'll blame the dog, who was asleep, "
    "unlike your conscience."
)
GATE = 160


def entry_text():
    cleaned = " ".join(WITNESS.split())
    if not 1 <= len(cleaned) <= GATE:
        raise ValueError(f"line is {len(cleaned)} chars, gate is {GATE}")
    return cleaned


def emit():
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
    except OSError:
        target = Path("entry.txt")
    target.write_text(entry_text(), encoding="utf-8")


if __name__ == "__main__":
    emit()
