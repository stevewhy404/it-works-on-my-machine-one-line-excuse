"""Entry #621: It Works on My Machine: One Line Excuse.

Writes one line -- the excuse that comes right after "it works on my
machine" -- to /output/entry.txt. Pure Python 3.13 standard library,
deterministic: the same line every run, no network, no input read.
"""

import os

LINE = "My laptop had DEBUG_MODE on since March and a warm cache; prod had neither, and the client clicked Buy twice at 3 a.m. while the CEO watched."


def main():
    # Exactly one line, no trailing newline: the gate counts characters.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
