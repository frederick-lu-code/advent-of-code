"""
Day 7 part 2: find the coordinates of X.

Every instruction is a linear equation between locations:

    P is at 3,4             ->   P             = (3, 4)
    P is +1,-2 from Q       ->   P - Q         = (1, -2)
    Z is between A and B    ->   2Z - A - B    = (0, 0)

x and y obey the same equations, so we carry them together as a pair on the
right-hand side. We then run Gaussian elimination over exact fractions
(midpoints can land on half-integers).

Each equation is stored as  {location: coefficient}  =  [x, y].
"""

import re
import sys
from fractions import Fraction

# ---------------------------------------------------------------- parsing

AT = re.compile(r"(\w+) is at (-?\d+),(-?\d+)")
OFFSET = re.compile(r"(\w+) is ([+-]\d+),([+-]\d+) from (\w+)")
BETWEEN = re.compile(r"(\w+) is between (\w+) and (\w+)")


def parse_line(line):
    """Turn one instruction into (coefficients, right_hand_side)."""
    if match := AT.fullmatch(line):
        cell, x, y = match.groups()
        return {cell: 1}, (int(x), int(y))

    if match := OFFSET.fullmatch(line):
        cell, dx, dy, anchor = match.groups()
        return {cell: 1, anchor: -1}, (int(dx), int(dy))

    if match := BETWEEN.fullmatch(line):
        cell, end1, end2 = match.groups()
        return {cell: 2, end1: -1, end2: -1}, (0, 0)

    raise ValueError(f"Unrecognised instruction: {line!r}")


def parse_file(path):
    with open(path) as f:
        return [parse_line(line.strip()) for line in f if line.strip()]


# ---------------------------------------------------------------- solving


class LinearSystem:
    """
    Equations kept in fully reduced form.

    self.rows maps a *pivot* location to the equation that defines it:

        pivot + (sum of other_coef * other_location) = rhs

    Invariant: a row never mentions another row's pivot. So each row says
    "pivot = rhs - (stuff we have no way to know)". When "stuff" is empty,
    the pivot's location is known.
    """

    def __init__(self):
        self.rows = {}

    def add(self, coefficients, rhs):
        coefficients = {cell: Fraction(c) for cell, c in coefficients.items()}
        rhs = [Fraction(v) for v in rhs]

        # 1. Rewrite the new equation in terms of non-pivot locations only.
        for pivot, (row, row_rhs) in self.rows.items():
            if pivot in coefficients:
                subtract_multiple(coefficients, rhs, row, row_rhs, coefficients[pivot])

        # 2. Nothing left: the equation was implied by earlier ones.
        if not coefficients:
            if rhs != [0, 0]:
                raise ValueError("Instructions contradict each other")
            return

        # 3. Pick any remaining location as the new pivot and scale it to 1.
        pivot, scale = next(iter(coefficients.items()))
        coefficients = {cell: c / scale for cell, c in coefficients.items()}
        rhs = [v / scale for v in rhs]

        # 4. Remove the new pivot from every older row to keep the invariant.
        for row, row_rhs in self.rows.values():
            if pivot in row:
                subtract_multiple(row, row_rhs, coefficients, rhs, row[pivot])

        self.rows[pivot] = (coefficients, rhs)

    def location_of(self, cell):
        """Return (x, y) if the equations pin the cell down, otherwise None."""
        if cell not in self.rows:
            return None
        row, rhs = self.rows[cell]
        if len(row) > 1:  # still depends on locations we can't know
            return None
        return tuple(rhs)


def subtract_multiple(target, target_rhs, source, source_rhs, factor):
    """target -= factor * source, in place (both sides of the equation)."""
    for cell, c in source.items():
        new_value = target.get(cell, 0) - factor * c
        if new_value == 0:
            target.pop(cell, None)
        else:
            target[cell] = new_value
    for i in range(2):
        target_rhs[i] -= factor * source_rhs[i]


# ---------------------------------------------------------------- main


def format_location(location):
    return ",".join(str(v) for v in location)


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    target = sys.argv[2] if len(sys.argv) > 2 else "X"

    system = LinearSystem()
    for coefficients, rhs in parse_file(path):
        system.add(coefficients, rhs)

    location = system.location_of(target)
    if location is None:
        print(f"{target} cannot be determined from the instructions")
    else:
        print(f"{target} is at {format_location(location)}")
