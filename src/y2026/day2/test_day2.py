import os

from common import iter_common

waypoints = { 'r': 0 , 'o': 1, 'y': 2, 'g' :3, 'b': 4, 'v': 5 }
def dist(a, b):
    wp1 = waypoints[a]
    wp2 = waypoints[b]
    if wp2 > wp1:
        return wp2 - wp1
    else:
        return 6 - (wp1 - wp2)

def solve_a(data: str):
    # start at 'red'
    data = 'r' + data

    return sum(dist(a, b) for (a, b) in iter_common.sliding_window(data, 2))

waypoints_str = 'roygbv'
def solve_b(data):
    def nextToCheck(wp):
        return waypoints_str[waypoints[wp] - 1]

    counts = {k: 0 for k in waypoints}
    for ch in data:
        counts[ch] += 1

    cur = 'r'
    res = 0
    while any(counts[k] > 0 for k in counts):
        nextCur = cur
        while counts[nextCur] == 0:
            nextCur = nextToCheck(nextCur)
        counts[nextCur] -= 1
        res += dist(cur, nextCur)
        cur = nextCur

    return res


def test_a_sample1():
    data = 'roygbv' 
    assert solve_a(data) == 11


def test_a_sample2():
    data = 'vbgyor'
    assert solve_a(data) == 30


def test_a_sample3():
    data = 'vvvvvv'
    assert solve_a(data) == 35


def test_a_sample4():
    data = 'obbvb'
    assert solve_a(data) == 16


def test_a_full():
    data = load_data('full')
    assert solve_a(data) == 3930


def test_b_sample1():
    data = 'rybryb'
    assert solve_b(data) == 32


def test_b_sample2():
    data = 'vrvbvg'
    assert solve_b(data) == 33


def test_b_sample3():
    data = 'groovyyoyo'
    assert solve_b(data) == 55


def test_b_sample4():
    data = 'roygbvroygbvroygbv'
    assert solve_b(data) == 103


def test_b_full():
    data = load_data('full')
    assert solve_b(data) == 6433


def load_data(set: str):
    with open(os.path.dirname(__file__) + f'/{set}.txt') as f:
        lines = f.read().splitlines()
    return lines[0]

