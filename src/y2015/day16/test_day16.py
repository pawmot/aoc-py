import os
from pickle import INT

from parsy import regex, seq, string

from common.parsers_common import INT_PARSER

def solve_a(data):
    parsed = parse(data)
    my_tup = (3, 7, 2, 3, 0, 0, 5, 3, 2, 1)
    for (idx, p) in enumerate(parsed):
        good = True
        for i in range(10):
            if p[i] == None:
                continue
            if p[i] != my_tup[i]:
                good = False
                break
        if good:
            return idx + 1


def solve_b(data):
    parsed = parse(data)
    my_tup = (3, 7, 2, 3, 0, 0, 5, 3, 2, 1)
    print(my_tup)
    print()
    for (idx, p) in enumerate(parsed):
        good = True
        for i in range(10):
            if p[i] == None:
                continue
            if i == 1 or i == 7: 
                if p[i] <= my_tup[i]:
                    good = False
                    break
            elif i == 3 or i == 6:
                if p[i] >= my_tup[i]:
                    good = False
                    break
            elif p[i] != my_tup[i]:
                good = False
                break
        if good:
            return idx + 1


def test_a_full():
    data = load_data('full')
    assert solve_a(data) == 103


def test_b_full():
    data = load_data('full')
    assert solve_b(data) == 405


def load_data(set: str):
    with open(os.path.dirname(__file__) + f'/{set}.txt') as f:
        lines = f.read().splitlines()
    return lines


def parse(data: list[str]) -> list[tuple[None | int, None | int, None | int, None | int, None | int, None | int, None | int, None | int, None | int, None | int]]:
    indices = {
        'children': 0,
        'cats': 1,
        'samoyeds': 2,
        'pomeranians': 3,
        'akitas': 4,
        'vizslas': 5,
        'goldfish': 6,
        'trees': 7,
        'cars': 8,
        'perfumes': 9
    }
    thing_parser = seq(name = regex(r'\w+'), _ = string(': '), number = INT_PARSER).combine_dict(lambda name, number: (name, number))
    things_parser = thing_parser.sep_by(string(', '))
    sue_parser = (string('Sue ') >> INT_PARSER >> string(': ')) >> things_parser
    res = []
    for d in data:
        tup = [None, None, None, None, None, None, None, None, None, None]
        parsed = sue_parser.parse(d)
        for (name, number) in parsed:
            tup[indices[name]] = number
        res.append(tup)
    return res
