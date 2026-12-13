"""Writes one deadpan excuse for being late to /output/entry.txt."""

import os

LINE = "Sorry, a goose in a hi-vis vest was directing traffic in my driveway \u2014 nobody outranks a goose in a vest."


def main():
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
