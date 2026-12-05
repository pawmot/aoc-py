import itertools
import os

def solve_a(data, total):
    containers = [int(d) for d in data]
    results = { 0: 1 }
    for c in containers:
        new_results = results.copy()
        for r in results:
            new_r = r + c
            if new_r > total:
                continue
            if new_r in results:
                new_results[new_r] = results[new_r] + results[r]
            else:
                new_results[new_r] = results[r]
        results = new_results
    return results[total]



def solve_b(data, total):
    containers = [int(d) for d in data]
    totals_counts_ways: dict[int, dict [int, int]] = { 0: { 0: 1 } }
    for c in containers:
        # deep copy
        new_totals_counts_ways = { tot: totals_counts_ways[tot].copy() for tot in totals_counts_ways }
        for tot in totals_counts_ways:
            new_tot = tot + c
            if new_tot > total:
                continue
            counts_ways_to_merge = { (count+1): totals_counts_ways[tot][count] for count in totals_counts_ways[tot] }
            if new_tot not in totals_counts_ways:
                new_totals_counts_ways[new_tot] = counts_ways_to_merge
            else:
                for count in counts_ways_to_merge:
                    if count not in new_totals_counts_ways[new_tot]:
                        new_totals_counts_ways[new_tot][count] = counts_ways_to_merge[count]
                    else:
                        new_totals_counts_ways[new_tot][count] = new_totals_counts_ways[new_tot][count] + counts_ways_to_merge[count]
        totals_counts_ways = new_totals_counts_ways
    return totals_counts_ways[total][min(c for c in totals_counts_ways[total])]


def solve_b2(data, total):
    containers = [int(d) for d in data]
    count = 1
    while True:
        hits = 0
        for combination in itertools.combinations(containers, count):
            tot = sum(combination) 
            if tot == total:
                hits += 1
        if hits > 0:
            return hits
        count += 1


# def solve_b3(data, total):
#     containers = [int(d) for d in data]
#     ways = [[1]]
#     for c in containers:
#


def test_a_sample():
    data = load_data('sample')
    assert solve_a(data, 25) == 4


def test_a_full():
    data = load_data('full')
    assert solve_a(data, 150) == 1304


def test_b_sample():
    data = load_data('sample')
    assert solve_b(data, 25) == 3


def test_b_full():
    data = load_data('full')
    assert solve_b2(data, 150) == 18


def load_data(set: str):
    with open(os.path.dirname(__file__) + f'/{set}.txt') as f:
        lines = f.read().splitlines()
    return lines

