"""The Honest Excuse: writes one line to /output/entry.txt."""

import os

LINE = (
    "It's been finished in my drafts since Wednesday — I wrote "
    "'just sending this over' so confidently my brain filed it as sent, "
    "and I suspect your drafts folder is hiding one for me too."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
