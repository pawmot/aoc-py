from math import prod
import os

def solve_a(data: list[str]):
    ids = [int(d) for d in data]
    counts = {}
    for id in ids:
        if id not in counts:
            counts[id] = 0
        counts[id] += 1
    sorted_counts = [(id, counts[id]) for id in counts]
    sorted_counts.sort(key=lambda p: p[1], reverse=True)
    return prod(id for (id, _) in sorted_counts[:3])


def solve_b(data):
    ids = [int(d) for d in data]
    counts = {}
    for id in ids:
        if id not in counts:
            counts[id] = 0
        counts[id] += 1
    sorted_counts = [(id, counts[id]) for id in counts]
    sorted_counts.sort(key=lambda p: p[1])
    return prod(id for (id, _) in sorted_counts[:3])


def test_a_sample():
    data = load_data('sample')
    assert solve_a(data) == 186276


def test_a_full():
    data = load_data('full')
    assert solve_a(data) == 112105312


def test_b_sample():
    data = load_data('sample')
    assert solve_b(data) == 193050


def test_b_full():
    data = load_data('full')
    assert solve_b(data) == 142554384


def load_data(set: str):
    with open(os.path.dirname(__file__) + f'/{set}.txt') as f:
        lines = f.read().splitlines()
    return lines

