"""Last Words at One Percent.

Writes the single line a phone battery says at 1% to its owner,
before the screen goes black, to /output/entry.txt.
Python 3.13, standard library only, deterministic.
"""

ENTRY = "I could've lasted the night. You opened the camera."


def get_entry() -> str:
    """Return the battery's last line."""
    return ENTRY


def write_entry(path: str = "/output/entry.txt") -> None:
    """Write the entry line to the given path as UTF-8 text."""
    with open(path, "w", encoding="utf-8") as f:
        f.write(get_entry())


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
