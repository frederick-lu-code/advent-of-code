import sys


def run(program, acc):
    for line in program:
        op, _, cond = line.removeprefix("acc = ").partition(" if acc ")
        if cond:
            sign, y = cond.split()
            if not (acc < int(y) if sign == "<" else acc > int(y)):
                continue
        left, _, right = op.split()
        acc = acc + int(right) if left == "acc" else int(left) - acc
    return acc


if __name__ == "__main__":
    print(run(open(sys.argv[1] if len(sys.argv) > 1 else "day11/input.txt").read().splitlines(), 2026))
