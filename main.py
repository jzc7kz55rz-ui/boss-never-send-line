"""The deleted draft, finally sent to /output instead."""

from pathlib import Path

DRAFT = (
    "You called it 'great teamwork' after presenting my final_v7_REAL deck "
    "as yours — next time, at least rename the file before you steal it."
)
GATE = 200


def entry_text():
    cleaned = " ".join(DRAFT.split())
    if not 1 <= len(cleaned) <= GATE:
        raise ValueError(f"line is {len(cleaned)} chars, gate is {GATE}")
    return cleaned


def emit():
    # Send it to the output file; the boss never has to know.
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
    except OSError:
        target = Path("entry.txt")
    target.write_text(entry_text(), encoding="utf-8")


if __name__ == "__main__":
    emit()
