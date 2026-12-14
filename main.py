"""The Honest Excuse: writes one line to /output/entry.txt."""

import os

LINE = (
    "It's been finished in my drafts since Wednesday — I wrote "
    "'just sending this over' so confidently my brain filed it as sent, "
    "and I suspect your drafts folder is hiding one for me too."
)


def main() -> None:
    # Gate self-check: the scorer accepts UTF-8 text of 1 to 280 characters.
    assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} characters"
    assert LINE.strip(), "line must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
