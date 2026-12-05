from dataclasses import dataclass

@dataclass
class Append:
    to_append: int

@dataclass
class Multiply:
    factor: int

@dataclass
class Divide:
    divisor: int

@dataclass
class Replace:
    from_: int
    to: int

@dataclass
class Octal:
    pass

@dataclass
class Bksp:
    pass

type Button = Append | Multiply | Divide | Replace | Octal | Bksp




