import os
import re

def solve_a(data: list[str], time: int):
    parsed = parse(data)
    def dist(d: tuple[str, int, int, int]) -> int:
        (_, v, tf, tr) = d
        tb = tf + tr
        bn = time // tb
        r = time % tb
        return bn * v * tf + v * min(r, tf)
       
    return max(dist(d) for d in parsed)


def solve_b(data: list[str], time: int):
    parsed = parse(data)
    names: list[str] = [n for (n, _, _, _) in parsed]
    # name: (velocity, time_flight, time_rest)
    props: dict[str, tuple[int, int, int]] = {name: (v, tf, tr) for (name, v, tf, tr) in parsed}
    # name: (is_resting, time_left_in_state, total_distance)
    states: dict[str, tuple[bool, int, int]] = {name: (False, tf, 0) for (name, _, tf, _) in parsed}
    points: dict[str, int] = {name: 0 for (name, _, _, _) in parsed}
    for _ in range(time):
        max_dist = 0
        for name in names:
            (v, tf, tr) = props[name]
            (resting, ts, dist) = states[name]
            new_dist = dist if resting else dist + v
            ts -= 1
            (new_resting, new_ts) = (resting, ts) if ts > 0 else (not resting, tf if resting else tr)
            states[name] = (new_resting, new_ts, new_dist)
            max_dist = max(max_dist, new_dist)
        for name in names:
            (_, _, dist) = states[name]
            if max_dist == dist:
                points[name] = points[name] + 1

    return max(points[n] for n in points)


def test_a_sample():
    data = load_data('sample')
    assert solve_a(data, 1000) == 1120


def test_a_full():
    data = load_data('full')
    assert solve_a(data, 2503) == 2696


def test_b_sample():
    data = load_data('sample')
    assert solve_b(data, 1000) == 689


def test_b_full():
    data = load_data('full')
    assert solve_b(data, 2503) == 1084


def load_data(set: str):
    with open(os.path.dirname(__file__) + f'/{set}.txt') as f:
        lines = f.read().splitlines()
    return lines

def parse(data: list[str]) -> list[tuple[str, int, int, int]]:
    regex = re.compile(r'^(?P<name>\w*) can fly (?P<v>\d*) km/s for (?P<tf>\d*) seconds, but then must rest for (?P<tr>\d*) seconds.$')
    res: list[tuple[str, int, int, int]] = []
    for d in data:
        match = regex.match(d)
        if match == None:
            raise RuntimeError(f'Could not match "{d}"')
        name = match.group('name')
        v = int(match.group('v'))
        tf = int(match.group('tf'))
        tr = int(match.group('tr'))
        res.append((name, v, tf, tr))
    return res
