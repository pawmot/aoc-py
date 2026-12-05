import os
import re
import numpy as np
from numpy._typing import NDArray

def solve_a(data):
    (coeffs, names) = parse(data)
   
    max_val = 0
    for v0 in range(0, 101):
        for v1 in range(0, 101 - v0):
            for v2 in range(0, 101 - (v0 + v1)):
                v3 = 100 - (v0 + v1 + v2)
                vv = np.array([v0, v1, v2, v3])
                res = coeffs @ vv
                res = np.clip(res, 0, None)
                res = res.ravel()[:-1]
                res = np.prod(res)
                max_val = max(max_val, res)
    return int(max_val)


def solve_b(data):
    (coeffs, names) = parse(data)
   
    max_val = 0
    for v0 in range(0, 101):
        for v1 in range(0, 101 - v0):
            for v2 in range(0, 101 - (v0 + v1)):
                v3 = 100 - (v0 + v1 + v2)
                vv = np.array([v0, v1, v2, v3])
                res = coeffs @ vv
                res = np.clip(res, 0, None)
                res = res.ravel()
                if res[4] != 500:
                    continue
                res = np.prod(res[:-1])
                max_val = max(max_val, res)
    return int(max_val)


def test_a_sample():
    data = load_data('sample')
    (coeffs, names) = parse(data)
    res = coeffs @ np.array([[44], [56]])
    val = int(res[0][0] * res[1][0] * res[2][0] * res[3][0])
    assert val == 62842880


def test_a_full():
    data = load_data('full')
    assert solve_a(data) == 13882464


# def test_b_sample():
#     data = load_data('sample')
#     assert solve_b(data) == 0
#
#
def test_b_full():
    data = load_data('full')
    assert solve_b(data) == 11171160


def load_data(set: str):
    with open(os.path.dirname(__file__) + f'/{set}.txt') as f:
        lines = f.read().splitlines()
    return lines

def parse(data: list[str]) -> tuple[NDArray[np.int8], list[str]]:
    # Butterscotch: capacity -1, durability -2, flavor 6, texture 3, calories 8
    regex = re.compile(r'^(?P<name>\w*): capacity (?P<cap>-?\d*), durability (?P<dur>-?\d*), flavor (?P<flav>-?\d*), texture (?P<tex>-?\d*), calories (?P<cal>-?\d*)$')
    names: list[str] = []
    coeffs = np.zeros((5, len(data)), np.int8)
    for (idx, d) in enumerate(data):
        match = regex.match(d)
        if match == None:
            raise RuntimeError(f'Could not match "{d}"')
        name = match.group('name')
        capacity = int(match.group('cap'))
        durability = int(match.group('dur'))
        flavor = int(match.group('flav'))
        texture = int(match.group('tex'))
        calories = int(match.group('cal'))
        names.append(name)
        coeffs[0][idx] = capacity
        coeffs[1][idx] = durability
        coeffs[2][idx] = flavor
        coeffs[3][idx] = texture
        coeffs[4][idx] = calories
    return (coeffs, names)

