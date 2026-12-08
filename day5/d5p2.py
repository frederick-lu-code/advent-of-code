from dataclasses import dataclass
from itertools import product
from abc import ABC, abstractmethod
from typing import Tuple

class Button(ABC):
    @abstractmethod
    def apply(self) -> int:
        pass

class Append(Button):
    to_append: int
    def __init__(self, to_append):
        self.to_append = to_append

    def __str__(self):
        return f"Append {self.to_append}"

    def apply(self, x):
        if x == 0:
            return self.to_append
        return int(str(x) + str(self.to_append))

class Multiply(Button):
    factor: int
    def __init__(self, factor):
        self.factor = factor

    def __str__(self):
        return f"Multiply {self.factor}"

    def apply(self, x):
        return x * self.factor

class Divide(Button):
    divisor: int
    def __init__(self, divisor):
        self.divisor = divisor

    def __str__(self):
        return f"Divide {self.divisor}"

    def apply(self, x):
        return x // self.divisor

class Replace(Button):
    from_: int
    to: int
    def __init__(self, from_, to):
        self.from_ = from_
        self.to = to

    def __str__(self):
        return f"Replace {self.from_} {self.to}"

    def apply(self, x):
        out = []
        for ch in str(x):
            if ch == str(self.from_):
                out.append(str(self.to))
            else:
                out.append(ch)
        return int("".join(out))
        
@dataclass
class Octal:
    def apply(self, x):
        if x == 0:
            return 0
        out = []
        while x:
            out.append(x % 8)
            x //= 8

        return int("".join(map(str, reversed(out))))
    
    def __str__(self):
        return "Octal"

@dataclass
class Bksp:
    def apply(self, x):
        if x <= 9:
            return 0
        return int(str(x)[:-1])

    def __str__(self):
        return "Bksp"

def str_to_button(s):
    s = s[s.find('[') + 1:s.find(']')]
    if s == 'bksp':
        return Bksp()
    elif s == 'oct':
        return Octal()
    elif '->' in s:
        from_, to = s.split('->', 2)
        return Replace(from_, to)
    elif s[0] == '/':
        return Divide(int(s[1:]))
    elif s[0] == '*':
        return Multiply(int(s[1:]))
    else:
        return Append(int(s))    

def solve():
    with open("input.txt") as file:
        line = file.readline().strip()
        button_strs = line.split(" ")

    buttons = []
    for button_str in button_strs:
        button = str_to_button(button_str)
        print(button)
        buttons.append(button)

    uniques = set([0])
    prev_added = set([0])
    for _ in range(100):
        print(f'{_}')
        if len(prev_added) == 0:
            break
        curr_added = set()
        for new in prev_added:
            for button in buttons:
                output = button.apply(new)
                if output < 10000 and output not in uniques:
                    uniques.add(output)
                    curr_added.add(output)
        prev_added = curr_added
                

    # for sequence_len in range(10, 100):
    #     prev_size = len(uniques)
    #     for p in product(buttons, repeat=sequence_len):
    #         uniques |= calculate(p)
    #     if len(uniques) == prev_size:
    #         print(f"At sequence len {sequence_len} no more new possibilities found")
    #         break

    ans = 0
    for unique in uniques:
        ans += unique
    return ans

def calculate(buttons):
    uniques = set()
    curr = 0
    for button in buttons:
        new = button.apply(curr)
        curr = new if new < 10000 else curr
        uniques.add(curr)

    return uniques

append = Append(5)
divide = Divide(3)
mul = Multiply(4)
octal = Octal()
bksp = Bksp()
replace = Replace(2, 3)

print(solve())
