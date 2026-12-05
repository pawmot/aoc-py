from dataclasses import dataclass
from doctest import UnexpectedException
import itertools
from math import floor, log10
from queue import Queue
import more_itertools
import os

from parsy import regex, seq, string

def solve_a(data):
    operations = parse(data)
    def result(ops: list[MicrowaveOperation]) -> int:
        res: int = 0
        for op in ops:
            match op:
                case Digit(d):
                    res = res * 10 + d
                case Multiplication(d):
                    res *= d
                case Division(d):
                    res //= d
                case Substitution(target, result):
                    if res == 0:
                        if target == 0:
                            res = result
                    else:
                        stack: list[int] = []
                        while res != 0:
                            d = res % 10
                            res //= 10
                            if d == target:
                                stack.append(result)
                            else:
                                stack.append(d)
                        while len(stack) > 0:
                            res = res * 10 + stack.pop()
                case OctalConversion():
                    res = int(oct(res)[2:])
                case Backspace():
                    res //= 10
        return res

    results: set[int] = set()

    for count in range(4):
        for combination in itertools.combinations_with_replacement(operations, count):
            for permutation in more_itertools.distinct_permutations(combination):
                res = result(list(permutation))
                if res not in results:
                    # print(f'{res} -> {ops}')
                    results.add(res)


    return sum(r for r in results)



def solve_b(data: str):
    def number_of_digits(value: int) -> int:
        return floor(log10(value)) + 1 if value > 0 else 0

    def apply(value: int, op: MicrowaveOperation) -> int:
        match op:
            case Digit(d):
                return value * 10 + d
            case Multiplication(d):
                return value * d
            case Division(d):
                return value // d
            case Substitution(target, result):
                if value == 0:
                    if target == 0:
                        return result
                    else:
                        return value
                else:
                    stack: list[int] = []
                    rest = value
                    while rest != 0:
                        d = rest % 10
                        rest //= 10
                        if d == target:
                            stack.append(result)
                        else:
                            stack.append(d)
                    res = 0
                    while len(stack) > 0:
                        res = res * 10 + stack.pop()
                    return res
            case OctalConversion():
                return int(oct(value)[2:])
            case Backspace():
                return value // 10

    operations = parse(data)
    seen: set[int] = set()
    q: Queue[int] = Queue()
    q.put(0)

    while not q.empty():
        cur = q.get()
        if cur in seen:
            continue
        seen.add(cur)
        for op in operations:
            new = apply(cur, op)
            if number_of_digits(new) <= 4:
                q.put(new)

    return sum(v for v in seen)

def test_a_sample():
    data = load_data('sample')
    assert solve_a(data) == 4268


def test_a_full():
    data = load_data('full')
    assert solve_a(data) == 19953


def test_b_sample():
    data = load_data('sample')
    assert solve_b(data) == 35332647


def test_b_full():
    data = load_data('full')
    assert solve_b(data) == 39567867


def load_data(set: str):
    with open(os.path.dirname(__file__) + f'/{set}.txt') as f:
        lines = f.read().splitlines()
    return lines[0]


@dataclass
class Digit:
    digit: int
    def __repr__(self):
        return f'[{self.digit}]'


@dataclass
class Multiplication:
    digit: int
    def __repr__(self):
        return f'[*{self.digit}]'


@dataclass
class Division:
    digit: int
    def __repr__(self):
        return f'[/{self.digit}]'


@dataclass
class Substitution:
    target: int
    result: int
    def __repr__(self):
        return f'[{self.target}->{self.result}]'


@dataclass
class OctalConversion:
    def __repr__(self):
        return f'[oct]'


@dataclass
class Backspace:
    def __repr__(self):
        return f'[bksp]'

type MicrowaveOperation = Digit | Multiplication | Division | Substitution | OctalConversion | Backspace

def parse(data: str) -> list[MicrowaveOperation]:
    # [9] [*9] [/2] [1->9] [oct] [bksp]
    primitive_digit_parser = regex(r'\d').map(int)
    digit_parser = (string('[') >> primitive_digit_parser << string(']')).map(Digit)
    multiplication_parser = (string('[*') >> primitive_digit_parser << string(']')).map(Multiplication)
    division_parser = (string('[/') >> primitive_digit_parser << string(']')).map(Division)
    substitution_parser = (string('[') >> seq(target = primitive_digit_parser, _ = string('->'), result = primitive_digit_parser) << string(']')).combine_dict(Substitution)
    octacl_parser = string('[oct]').result(OctalConversion())
    backspace_parser = string('[bksp]').result(Backspace())
    operation_parser = digit_parser | multiplication_parser | division_parser | substitution_parser | octacl_parser | backspace_parser
    operations_parser = operation_parser.sep_by(string(' '))
    return operations_parser.parse(data)

