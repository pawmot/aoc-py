from dataclasses import dataclass
import os

from parsy import regex, seq, string

from common.iter_common import sliding_window
from common.parsers_common import INT_PARSER, NEW_LINE_PARSER

def solve_a(data):
    distances: list[Distance] = parse_distances(data)
    cities = set()
    c2c_dist = {}
    for d in distances:
        cities.add(d.start)
        cities.add(d.end)
        if d.start not in c2c_dist:
            c2c_dist[d.start] = {}
        c2c_dist[d.start][d.end] = d.distance
        if d.end not in c2c_dist:
            c2c_dist[d.end] = {}
        c2c_dist[d.end][d.start] = d.distance
    q = [[]]

    min_len = 2**32
    while len(q) > 0:
        cur = q.pop()
        if len(cur) == len(cities):
            length = sum([c2c_dist[seg[0]][seg[1]] for seg in sliding_window(cur, 2)])
            min_len = min(min_len, length)
        else:
            for c in cities:
                if c in cur:
                    continue
                new = cur.copy()
                new.append(c)
                q.append(new)
    return min_len

def solve_b(data):
    distances: list[Distance] = parse_distances(data)
    cities = set()
    c2c_dist = {}
    for d in distances:
        cities.add(d.start)
        cities.add(d.end)
        if d.start not in c2c_dist:
            c2c_dist[d.start] = {}
        c2c_dist[d.start][d.end] = d.distance
        if d.end not in c2c_dist:
            c2c_dist[d.end] = {}
        c2c_dist[d.end][d.start] = d.distance
    q = [[]]

    max_len = -1
    while len(q) > 0:
        cur = q.pop()
        if len(cur) == len(cities):
            length = sum([c2c_dist[seg[0]][seg[1]] for seg in sliding_window(cur, 2)])
            max_len = max(max_len, length)
        else:
            for c in cities:
                if c in cur:
                    continue
                new = cur.copy()
                new.append(c)
                q.append(new)
    return max_len


def test_a_sample():
    data = load_data('sample')
    assert solve_a(data) == 605


def test_a_full():
    data = load_data('full')
    assert solve_a(data) == 141


def test_b_sample():
    data = load_data('sample')
    assert solve_b(data) == 982


def test_b_full():
    data = load_data('full')
    assert solve_b(data) == 736


def load_data(set: str):
    with open(os.path.dirname(__file__) + f'/{set}.txt') as f:
        content = f.read()
    return content

@dataclass
class Distance:
    start: str
    end: str
    distance: int

def parse_distances(data: str) -> list[Distance]:
    name_parser = regex(r'\w+')
    distance_parser = seq(start = name_parser, _1 = string(' to '), end = name_parser, _2 = string(' = '), distance=INT_PARSER).combine_dict(Distance)
    distances_parser = distance_parser.sep_by(NEW_LINE_PARSER) << NEW_LINE_PARSER.optional()
    return distances_parser.parse(data)
