"""Print one fridge-light line for the make.fun bounty."""

import os

LINE = (
    "Sure, Dad's cold lasagna by hand at 3 a.m. is 'just checking "
    "it hasn't gone off'; blame your brother at breakfast \u2014 "
    "I light all your little crimes."
)


def validate(line: str) -> str:
    """Return the line only if it fits the one-line gate."""
    if not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > 160:
        raise ValueError(f"entry is {len(line)} characters, over the 160 limit")
    return line


def main() -> None:
    line = validate(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        output_path = "/output/entry.txt"
        with open(output_path, "w", encoding="utf-8") as handle:
            handle.write(line)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(line)
    print(line)


if __name__ == "__main__":
    main()
