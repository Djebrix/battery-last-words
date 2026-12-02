"""Last Words at One Percent — writes the battery's final line to entry.txt.

Stdlib only. Honors MAKEFUN_OUTPUT_DIR when set, otherwise /output.
"""

import os

LINE = "I held 1% for twenty minutes. You walked past three chargers."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
