"""Write the one-egg breakfast entry line to /output/entry.txt.

Gate: UTF-8 text of 1 to 199 characters (task brief: 180 max, plain text,
no URLs or hashtags). The entry below is 163 characters, no trailing
newline, and describes one egg upgraded with one smart addition.
"""

import os

ENTRY = (
    "Fry one egg in a spoonful of chili crisp until the edges turn lacy "
    "and shattering, yolk still molten, then spoon the crunchy "
    "garlic-chili oil over that runny gold."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
