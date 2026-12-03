"""One-Line Office Joke Laugh-Off entry.

Writes a single original one-line joke about office life to
/output/entry.txt. Deterministic, no network, no secrets, no files
outside this repository.
"""

import os

JOKE = "Our deadline got promoted twice this year \u2014 it now outranks my manager."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
