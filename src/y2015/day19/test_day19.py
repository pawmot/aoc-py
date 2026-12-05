from dataclasses import dataclass
import heapq
import os

from parsy import regex, seq, string

from common.parsers_common import NEW_LINE_PARSER

def solve_a(data):
    exercise = parse(data)
    rules = {}
    for r in exercise.rules:
        if r.target not in rules:
            rules[r.target] = []
        rules[r.target].append(r.result)
    results = set()
    for (idx, ch) in enumerate(exercise.start):
        if ch in rules:
            for replacement in rules[ch]:
                result = exercise.start[:idx]
                result += replacement
                result += exercise.start[(idx+1):]
                results.add(result)
        if idx + 1 < len(exercise.start):
            segment = exercise.start[idx:(idx+2)]
            if segment in rules:
                for replacement in rules[segment]:
                    result = exercise.start[:idx]
                    result += replacement
                    result += exercise.start[(idx+2):]
                    results.add(result)
    return len(results)


def solve_b(data):
    exercise = parse(data)
    rules = { a.result: a.target for a in exercise.rules }
    max_rule_len = max(len(rule) for rule in rules)
    pq = []
    heapq.heappush(pq, (len(exercise.start), 0, exercise.start))

    min_len = 100000000
    seen = set()
    while True:
        (l, step, result) = heapq.heappop(pq)
        if l < min_len:
            min_len = l
            print(f'New record: {l} ("{result}") len(pq) = {len(pq)}')
        if result == 'e':
            return step
        if result in seen:
            continue
        seen.add(result)
        # print(f'{len(pq)} ({len(seen)})')
        for start in range(len(result)):
            for length in range(1, 1 + min(max_rule_len, len(result) - start)):
                substr = result[start:(start+length)]
                if substr in rules:
                    r = result[:start]
                    r += rules[substr]
                    r += result[(start+length):]
                    heapq.heappush(pq, (len(r), step + 1, r))



def solve_b_nonperf(data):
    exercise = parse(data)
    rules = {}
    for r in exercise.rules:
        if r.target not in rules:
            rules[r.target] = []
        rules[r.target].append(r.result)
    results = set('e')
    round = 0
    while exercise.start not in results:
        round += 1
        new_results = results.copy()
        for result in results:
            if len(result) == len(exercise.start):
                continue
            for (idx, ch) in enumerate(result):
                if ch in rules:
                    for replacement in rules[ch]:
                        r = result[:idx]
                        r += replacement
                        r += result[(idx+1):]
                        if len(r) <= len(exercise.start):
                            new_results.add(r)
                if idx + 1 < len(result):
                    segment = result[idx:(idx+2)]
                    if segment in rules:
                        for replacement in rules[segment]:
                            r = result[:idx]
                            r += replacement
                            r += result[(idx+2):]
                            if len(r) <= len(exercise.start):
                                new_results.add(r)
        results = new_results
    return round


def test_a_sample1():
    data = load_data('sample1')
    assert solve_a(data) == 4

def test_a_sample2():
    data = load_data('sample2')
    assert solve_a(data) == 7


def test_a_full():
    data = load_data('full')
    assert solve_a(data) == 576


def test_b_sample1():
    data = load_data('sample1')
    assert solve_b(data) == 3


def test_b_sample2():
    data = load_data('sample2')
    assert solve_b(data) == 6


def test_b_full():
    data = load_data('full')
    assert solve_b(data) == 0


def load_data(set: str):
    with open(os.path.dirname(__file__) + f'/{set}.txt') as f:
        content = f.read()
    return content

@dataclass
class Exercise:
    rules: list['Rule']
    start: str

@dataclass
class Rule:
    target: str
    result: str

def parse(data: str) -> Exercise:
    rule_parser = seq(target = regex(r'\w*'), _ = string(' => '), result = regex(r'\w+')).combine_dict(Rule)
    exercise_parser = seq(rules = (rule_parser << NEW_LINE_PARSER).many(), _ = NEW_LINE_PARSER, start = regex(r'\w*'), _2 = NEW_LINE_PARSER).combine_dict(Exercise)
    return exercise_parser.parse(data)
