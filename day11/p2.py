import sys
from math import inf


def clip(ranges, lo, hi):
    """The parts of ranges that lie within lo..hi."""
    return [(max(a, lo), min(b, hi)) for a, b in ranges if max(a, lo) <= min(b, hi)]


def merge(ranges):
    """Join ranges that overlap or touch."""
    merged = []
    for lo, hi in sorted(ranges):
        if merged and lo <= merged[-1][1] + 1:
            merged[-1] = (merged[-1][0], max(merged[-1][1], hi))
        else:
            merged.append((lo, hi))
    return merged


def sources(program, target):
    """Inclusive ranges of every starting value that ends at target, undoing the program from the last line up."""
    ranges = [(target, target)]
    for line in reversed(program):
        op, _, cond = line.removeprefix("acc = ").partition(" if acc ")
        left, _, right = op.split()
        if left == "acc":
            undone = [(lo - int(right), hi - int(right)) for lo, hi in ranges]
        else:
            undone = [(int(left) - hi, int(left) - lo) for lo, hi in ranges]  # subtracting flips the ends
        if cond:
            sign, y = cond.split()
            y = int(y)
            # Values for which the line runs, and for which it is skipped.
            runs, skips = ((-inf, y - 1), (y, inf)) if sign == "<" else ((y + 1, inf), (-inf, y))
            undone = clip(undone, *runs) + clip(ranges, *skips)
        ranges = merge(undone)
    return ranges


if __name__ == "__main__":
    program = open(sys.argv[1] if len(sys.argv) > 1 else "day11/input.txt").read().splitlines()
    print(sum(hi - lo + 1 for lo, hi in sources(program, 2026)))
