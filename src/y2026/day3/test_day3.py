import os
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
import itertools

from common.iter_common import sliding_window

def solve_a(data):
    res = 0
    for r in range(len(data)):
        for c in range(len(data[r])):
            if data[r][c] == '#':
                max_side = min(len(data) - r, len(data[r]) - c)
                for d in range(1, max_side):
                    if data[r+d][c] == '#' and data[r][c+d] == '#' and data[r+d][c+d] == '#':
                        res += 1
    return res


def solve_b(data):
    return solve_b_parallel(data)


def solve_b_regular(data):
    res = 0
    
    for r in range(len(data)):
        for c in range(len(data[r])):
            if data[r][c] == '#':
                for dr in range(0, len(data) - r):
                    for dc in range(1, len(data[r]) - c):
                        # if dr == dc:
                        #     continue
                        other = [(r+dr, c+dc), (r+dc+dr, c+dc-dr), (r+dc, c-dr)]
                        if all(ro >= 0 and ro < len(data) and co >= 0 and co < len(data[ro]) for (ro, co) in other):
                            if all(data[ro][co] == '#' for (ro, co) in other):
                                res += 1
    return res

def solve_b_parallel(data):
    def worker(bounds):
        print(f'Will solve for {bounds}')
        from_r, to_r, from_c, to_c = bounds
        res = 0
        
        for r in range(from_r, to_r):
            for c in range(from_c, to_c):
                if data[r][c] == '#':
                    for dr in range(0, len(data) - r):
                        for dc in range(1, len(data[r]) - c):
                            # if dr == dc:
                            #     continue
                            other = [(r+dr, c+dc), (r+dc+dr, c+dc-dr), (r+dc, c-dr)]
                            if all(ro >= 0 and ro < len(data) and co >= 0 and co <= len(data[ro]) for (ro, co) in other):
                                if all(data[ro][co] == '#' for (ro, co) in other):
                                    res += 1
        print(f'Done for {bounds}')
        return res

    dim = len(data)
    breakpoints = [0, int(dim/5), int(dim/3), dim]
    windows = [w for w in sliding_window(breakpoints, 2)]
    work = [(r[0], r[1], c[0], c[1]) for (r, c) in itertools.product(windows, windows)]
    with ProcessPoolExecutor() as pool:
        results = list(pool.map(worker, work)) 
        return sum(results)


# def test_a_sample():
#     data = load_data('sample')
#     assert solve_a(data) == 0


# def test_a_full():
#     data = load_data('full')
#     assert solve_a(data) == 390
#
#
# def test_b_sample1():
#     data = load_data('sample1')
#     assert solve_b(data) == 6
#
#
# def test_b_sample2():
#     data = load_data('sample2')
#     assert solve_b(data) == 196
#

def test_b_full():
    data = load_data('full')
    assert solve_b(data) == 2408


def load_data(set: str):
    with open(os.path.dirname(__file__) + f'/{set}.txt') as f:
        lines = f.read().splitlines()
    return lines

