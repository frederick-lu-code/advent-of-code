"""
Day 7 part 2, using numpy/scipy for the linear algebra.

Same equations as p2_elimination.py, written as a matrix:  A @ positions = b
  - one row of A per instruction, one column per location name
  - b has two columns: x and y

A location is determined exactly when no direction in A's null space moves
it: if A @ v = 0 and v[X] != 0, then X could slide along v and still satisfy
every instruction.
"""

import sys

import numpy as np
from scipy.linalg import null_space

from p2_elimination import parse_file


def build_matrix(equations):
    names = sorted({cell for coefficients, _ in equations for cell in coefficients})
    column = {name: i for i, name in enumerate(names)}

    A = np.zeros((len(equations), len(names)))
    b = np.zeros((len(equations), 2))
    for row, (coefficients, rhs) in enumerate(equations):
        for cell, c in coefficients.items():
            A[row, column[cell]] = c
        b[row] = rhs
    return A, b, column


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    target = sys.argv[2] if len(sys.argv) > 2 else "X"

    A, b, column = build_matrix(parse_file(path))
    i = column[target]

    # Any solution will do: the determined coordinates are the same in all of them.
    solution, *_ = np.linalg.lstsq(A, b, rcond=None)
    assert np.allclose(A @ solution, b), "Instructions contradict each other"

    free_directions = null_space(A)  # columns are vectors v with A @ v = 0
    if np.abs(free_directions[i]).max(initial=0) > 1e-9:
        print(f"{target} cannot be determined from the instructions")
    else:
        # True coordinates are multiples of 1/2^k; rounding to halves is plenty here.
        x, y = np.round(solution[i] * 2) / 2
        print(f"{target} is at {x:g},{y:g}")
