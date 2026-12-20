#!/usr/bin/env python3
"""Sum of squares of even numbers.

Reads the single .in file under /input (space-separated integers on
one line, possibly negative, possibly a large list, possibly blank
lines) and writes the sum of squares of the even integers to
/output/<same-name>.out.

Fallback: when /input does not exist (or holds no .in file), read
from stdin and write to stdout.
"""

import os
import sys


def solve(text):
    # split() swallows blank lines and any run of whitespace, so
    # empty input naturally yields 0. Negatives square away.
    return sum(n * n for n in map(int, text.split()) if n % 2 == 0)


def main():
    in_dir = "/input"
    in_file = None
    if os.path.isdir(in_dir):
        for name in sorted(os.listdir(in_dir)):
            if name.endswith(".in"):
                in_file = name
                break

    if in_file is not None:
        with open(os.path.join(in_dir, in_file), "r") as f:
            text = f.read()
        result = solve(text)
        os.makedirs("/output", exist_ok=True)
        out_name = in_file[: -len(".in")] + ".out"
        with open(os.path.join("/output", out_name), "w") as f:
            f.write(str(result) + "\n")
    else:
        text = sys.stdin.read()
        sys.stdout.write(str(solve(text)) + "\n")


if __name__ == "__main__":
    main()
