from itertools import permutations
import os, re

from common.iter_common import sliding_window

def solve_a(data: list[str]):
    regex = re.compile(r'^(?P<name1>\w*) would (?P<gainlose>lose|gain) (?P<magnitude>\d*) happiness units by sitting next to (?P<name2>\w*)\.$')

    happiness: dict[str, dict[str, int]] = {}
    for d in data:
        match = regex.match(d)
        if match == None:
            raise RuntimeError(f'Could not match {d}')
        name1 = match.group('name1')
        name2 = match.group('name2')
        value = int(match.group('magnitude'))
        if match.group('gainlose') == 'lose':
            value = -value
        if name1 not in happiness:
            happiness[name1] = {}
        happiness[name1][name2] = value
    names = [name for name in happiness]
    best = 0
    for p in permutations(names):
        ns = [n for n in p]
        ns.append(ns[0])
        cur = sum(happiness[pair[0]][pair[1]] + happiness[pair[1]][pair[0]] for pair in sliding_window(ns, 2))
        best = max(best, cur)
    return best


def solve_b(data):
    regex = re.compile(r'^(?P<name1>\w*) would (?P<gainlose>lose|gain) (?P<magnitude>\d*) happiness units by sitting next to (?P<name2>\w*)\.$')

    happiness: dict[str, dict[str, int]] = {}
    for d in data:
        match = regex.match(d)
        if match == None:
            raise RuntimeError(f'Could not match {d}')
        name1 = match.group('name1')
        name2 = match.group('name2')
        value = int(match.group('magnitude'))
        if match.group('gainlose') == 'lose':
            value = -value
        if name1 not in happiness:
            happiness[name1] = {}
        happiness[name1][name2] = value
    names = [name for name in happiness]
    happiness['you'] = {}
    for n in names:
        happiness[n]['you'] = 0
        happiness['you'][n] = 0
    names.append('you')
    best = 0
    for p in permutations(names):
        ns = [n for n in p]
        ns.append(ns[0])
        cur = sum(happiness[pair[0]][pair[1]] + happiness[pair[1]][pair[0]] for pair in sliding_window(ns, 2))
        best = max(best, cur)
    return best


def test_a_sample():
    data = load_data('sample')
    assert solve_a(data) == 330


def test_a_full():
    data = load_data('full')
    assert solve_a(data) == 618


# def test_b_sample():
#     data = load_data('sample')
#     assert solve_b(data) == 0
#

def test_b_full():
    data = load_data('full')
    assert solve_b(data) == 601


def load_data(set: str):
    with open(os.path.dirname(__file__) + f'/{set}.txt') as f:
        lines = f.read().splitlines()
    return lines


