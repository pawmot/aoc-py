import itertools
import os

def solve_a(data):
    board = [[1 if d[i] == '#' else 0 for i in range(len(d))] for d in data]

    def ns(r: int, c: int) -> list[int]:
        d = itertools.product([-1, 0, 1], [-1, 0, 1])
        d = [(dr, dc) for (dr, dc) in d if dr != 0 or dc != 0]
        ni = [(r + dr, c + dc) for (dr, dc) in d]
        ni = [(nr, nc) for (nr, nc) in ni if nr >= 0 and nr < len(board) and nc >= 0 and nc < len(board[nr])]
        return [board[nr][nc] for (nr, nc) in ni]

    def alive(r: int, c: int) -> bool:
        alive_ns = sum(ns(r, c))
        if board[r][c] == 1:
            return alive_ns == 2 or alive_ns == 3
        else:
            return alive_ns == 3

    for _ in range(100):
        new_board = [[1 if alive(r, c) else 0 for c in range(len(board[r]))] for r in range(len(board))]
        board = new_board

    return sum(sum(r) for r in board)


def solve_b(data):
    board = [[1 if d[i] == '#' else 0 for i in range(len(d))] for d in data]
    board[0][0] = 1
    board[0][-1] = 1
    board[-1][0] = 1
    board[-1][-1] = 1

    def ns(r: int, c: int) -> list[int]:
        d = itertools.product([-1, 0, 1], [-1, 0, 1])
        d = [(dr, dc) for (dr, dc) in d if dr != 0 or dc != 0]
        ni = [(r + dr, c + dc) for (dr, dc) in d]
        ni = [(nr, nc) for (nr, nc) in ni if nr >= 0 and nr < len(board) and nc >= 0 and nc < len(board[nr])]
        return [board[nr][nc] for (nr, nc) in ni]

    def alive(r: int, c: int) -> bool:
        if (r==0 and c==0) or (r == 0 and c==len(board[0])-1) or (r == len(board)-1 and c == 0) or (r == len(board)-1 and c == len(board[-1]) - 1):
            return True
        alive_ns = sum(ns(r, c))
        if board[r][c] == 1:
            return alive_ns == 2 or alive_ns == 3
        else:
            return alive_ns == 3

    for _ in range(100):
        new_board = [[1 if alive(r, c) else 0 for c in range(len(board[r]))] for r in range(len(board))]
        board = new_board

    return sum(sum(r) for r in board)


def test_a_full():
    data = load_data('full')
    assert solve_a(data) == 821


def test_b_full():
    data = load_data('full')
    assert solve_b(data) == 886


def load_data(set: str):
    with open(os.path.dirname(__file__) + f'/{set}.txt') as f:
        lines = f.read().splitlines()
    return lines

