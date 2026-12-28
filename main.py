# SPDX-License-Identifier: MIT
import os

LINE = (
    "Nick Drake's 'Pink Moon' in my headphones through eleven winters "
    "of last buses home \u2014 'I saw it written and I saw it say,' "
    "restarted before the final chord fades so it never ends."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
