"""The 2 AM fridge excuse, under fifteen words."""

import os

LINE = "I hid the snacks from 2 AM you. He found them anyway."


def main() -> None:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if folder:
        os.makedirs(folder, exist_ok=True)
        with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)  # twelve words, under the limit


if __name__ == "__main__":
    main()
