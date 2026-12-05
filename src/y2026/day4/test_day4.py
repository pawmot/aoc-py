from functools import reduce
from itertools import batched
import os

from common.iter_common import tumbling_window

def solve_a(data: list[str]):
    res = 0
    for code in data:
        done = False
        for l in range(1, len(code)):
            if done:
                break
            # parts = list(tumbling_window(code, l, '?'))
            # charsets: list[set[str]] = [set() for _ in range(l)]
            # for part in parts:
            #     for idx in range(l):
            #         charsets[idx].add(part[idx])
            parts = tumbling_window(code, l, '?')
            charsets: list[set[str]] = [set(column) for column in zip(*parts)]
            if all(len(cs) == 1 or (len(cs) == 2 and '?' in cs) for cs in charsets):
                res += l
                done = True
                break
        if not done:
            res += len(code)
    return res



def solve_b(data: list[str]):
    code = ''.join(data)
    for l in range(1, len(code)):
        parts = tumbling_window(code, l, '?')
        charsets: list[set[str]] = [set(column) for column in zip(*parts)]
        if all(len(cs) == 1 or (len(cs) == 2 and '?' in cs) for cs in charsets):
            return l
    return len(code)


def test_a_sample():
    data = load_data('sample1')
    assert solve_a(data) == 16


def test_a_full():
    data = load_data('full')
    assert solve_a(data) == 7936


def test_b_sample():
    data = load_data('sample2')
    assert solve_b(data) == 16


def test_b_full():
    data = load_data('full')
    assert solve_b(data) == 1532


def load_data(set: str):
    with open(os.path.dirname(__file__) + f'/{set}.txt') as f:
        lines = f.read().splitlines()
    return lines

