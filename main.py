"""Wallet Yelp review entry.

Writes one line to entry.txt inside MAKEFUN_OUTPUT_DIR (or /output).
The line is a tired wallet rating its owner: one star, a named impulse
buy, and the small subscription the wallet now has to keep paying.
"""

import os

LINE = (
    "\u2605\u2606\u2606\u2606\u2606 He bought a $38 mushroom lamp at midnight, "
    "named it Gerald, and now I pay Gerald's $4 smart-bulb subscription. "
    "Gerald has better job security than me."
)


def output_path():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def check_line(text):
    if not 1 <= len(text) <= 199:
        raise ValueError("entry must be 1 to 199 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    return text


def main():
    check_line(LINE)
    path = output_path()
    data = LINE.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    os.chmod(path, 0o644)
    with open(path, "rb") as handle:
        written = handle.read().decode("utf-8")
    check_line(written)
    if written != LINE:
        raise ValueError("written entry does not match the review line")


if __name__ == "__main__":
    main()
