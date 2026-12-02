"""Late Line, Big Laugh - make.fun entry.

Prints one short line: the funniest excuse for being late to work.
The line is also written to /output/entry.txt, where the sealed
scorer reads it (1-140 UTF-8 characters, not only whitespace).

Standard library only. Deterministic: the same line every run.
"""

import os

LINE = "A goose seized the zebra crossing outside my flat and refused to let me pass."


def write_entry(path="/output/entry.txt"):
    """Write the entry line where the sealed scorer reads it."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


def main():
    print(LINE)
    write_entry()


if __name__ == "__main__":
    main()
