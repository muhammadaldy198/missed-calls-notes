"""Write one dad text reply to /output/entry.txt."""

import os

LINE = (
    "Marcus, 7 missed calls. 6 from your mother. "
    "1 from Ray. Ladder Sunday. -Dad"
)


def write_line():
    return LINE


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(write_line() + "\n")


if __name__ == "__main__":
    main()
