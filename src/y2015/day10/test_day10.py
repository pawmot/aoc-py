import os

def solve_a(data, iterations):
    for _ in range(iterations):
        cur = data[0]
        l = 1
        res = ""
        for c in data[1:]:
            if c == cur:
                l += 1
            else:
                res += str(l)
                res += cur
                cur = c
                l = 1
        res += str(l)
        res += cur
        data = res
    return len(data)
    

def solve_b(data):
    pass


def test_a_sample():
    data = load_data('sample')
    assert solve_a(data, 1) == 6


def test_a_full():
    data = load_data('full')
    assert solve_a(data, 40) == 492982


# def test_b_sample():
#     data = load_data('sample')
#     assert solve_b(data) == 0
#
#
def test_b_full():
    data = load_data('full')
    assert solve_a(data, 50) == 6989950


def load_data(set: str):
    with open(os.path.dirname(__file__) + f'/{set}.txt') as f:
        lines = f.read().splitlines()
    return lines[0]

