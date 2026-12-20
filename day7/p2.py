from collections import defaultdict
from abc import ABC, abstractmethod
from dataclasses import dataclass

cache = {} # map from computed cells to their position
instructions = defaultdict(list) # map from cells to their instruction
instruction_to_cells = defaultdict(list) # maps from each instruction to all cells defined by that instruction
# graph where each connected compoenent contains cell siwth equivalent definitions. 

class UnionFind:
    def __init__(self, cells):
        self.parent = {}
        self.size = {}
        for cell in cells:
            self.parent[cell] = cell
            self.size[cell] = 1

    def find(self, cell):
        if self.parent[cell] == cell:
            return cell

        self.parent[cell] = self.find(self.parent[cell])
        return self.parent[cell]

    def union(self, a, b):
        a = self.find(a)
        b = self.find(b)
        if self.size[a] > self.size[b]:
            a, b = b, a

        self.parent[a] = self.parent[b]
        self.size[b] += self.size[a]

class Instruction(ABC):
    @abstractmethod
    def compute_location(self):
        pass

    def _key(self):
        return (type(self), tuple(sorted((k, v) for k, v in vars(self).items() if k != "cell")))

    def __eq__(self, other):
        if not isinstance(other, Instruction):
            return NotImplemented
        return self._key() == other._key()

    def __hash__(self):
        return hash(self._key())

class Direct(Instruction):
    def __init__(self, cell, row, col):
        self.cell = cell
        self.row = row
        self.col = col

    def __str__(self):
        return f"Direct with {self.row} {self.col}"

    def compute_location(self):
        print(f"Getting location of {self.cell}")
        cache[self.cell] = (self.row, self.col)
        return (self.row, self.col)

class Between(Instruction):
    def __init__(self, cell, end1, end2):
        self.cell = cell
        self.end1 = end1
        self.end2 = end2

    def __str__(self):
        return f"Cell {self.cell} is between with {self.end1} {self.end2}"

    def _key(self):
        return (type(self), frozenset((self.end1, self.end2)))

    def compute_location(self):
        print(f"Getting location of {self.cell}")
        if self.cell in cache:
            return cache[self.cell]

        if self.end1 in cache:
            end1_location = cache[self.end1]
        else:
            end1_location = instructions[self.end1].compute_location()
            cache[self.end1] = end1_location
        if self.end2 in cache:
            end2_location = cache[self.end2]
        else:
            end2_location = instructions[self.end2].compute_location()
            cache[self.end2] = end2_location
    
        assert((end1_location[0] + end2_location[0]) % 2 == 0 and (end1_location[1] + end2_location[1]) % 2 == 0)
        return ((end1_location[0] + end2_location[0]) // 2, (end1_location[1] + end2_location[1]) // 2)

class Offset(Instruction):
    def __init__(self, cell, anchor, offset_row, offset_col):
        self.cell = cell
        self.anchor = anchor
        self.offset_row = offset_row
        self.offset_col = offset_col

    def __str__(self):
        return f"Offset with anchor {self.anchor} and offsets {self.offset_row},{self.offset_col}"

    def compute_location(self):
        print(f"Getting location of {self.cell}")

        if self.cell in cache:
            return cache[self.cell]
        
        anchor_location = instructions[self.anchor].compute_location()
        cell_location = (anchor_location[0] + self.offset_row, anchor_location[1] + self.offset_col)
        cache[self.cell] = cell_location
        return cell_location


with open("input.txt") as f:
    def translate_line(line: str):
        if "is at" in line:
            cell, coords = [x.strip() for x in line.split("is at")]
            row, col = [int(x) for x in coords.split(",")]
            instructions[cell].append(Direct(cell, row, col))
        elif "is between" in line:
            cell, endpoints = [x.strip() for x in line.split("is between")]
            end1, end2 = [x.strip() for x in endpoints.split("and")]
            instructions[cell].append(Between(cell, end1, end2))
        elif "from" in line:
            cell, offset_anchor = [x.strip() for x in line.split("is")]
            offset, anchor = [x.strip() for x in offset_anchor.split("from")]
            offset_row, offset_col = [int(x) for x in offset.split(",")]
            instructions[cell].append(Offset(cell, anchor, offset_row, offset_col))
            instructions[anchor].append(Offset(anchor, cell, -offset_row, -offset_col))
        else:
            assert(False)

    for line in f:
        translate_line(line)

    for cell, instrs in instructions.items():
        for instr in instrs:
            instruction_to_cells[instr].append(cell)

    union_find = UnionFind([k for k, _ in instructions.items()])
    for _, cells in instruction_to_cells.items():
        for i in range(len(cells) - 1):
            union_find.union(cells[i], cells[i + 1])

    print(len(set(parent for _, parent in union_find.parent.items())))



        
    

# print(translate_line("A is at 10606,13707\n"))
# print(translate_line("B is +17,-161 from A"))
# print(translate_line("SHOVEL is between F and C"))

