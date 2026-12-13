"""One line to a boss, typed and deleted a hundred times."""

import os

ENTRY = "You called it 'great teamwork' after presenting my final_v7_REAL deck as yours — next time, at least rename the file before you steal it."
MAX_CHARS = 200  # the gate accepts 1..200 characters


def entry_text():
    text = ENTRY.strip()
    assert 1 <= len(text) <= MAX_CHARS, "entry must fit the gate"
    return text


def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry_text())


if __name__ == "__main__":
    main()
