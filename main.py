#!/usr/bin/env python3
"""Print the pettiest line a program ever delivered (see line.txt)."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    with open(os.path.join(HERE, "line.txt"), encoding="utf-8") as f:
        line = f.read().strip()
    print(line)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "line.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(line + "\n")
        os.chmod(out_path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
