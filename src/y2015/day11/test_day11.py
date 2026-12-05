import os

from common.iter_common import sliding_window


def solve(data):
    forbidden_chars = {'i', 'o', 'l'}
    consecutive_threes = {chr(o) + increment_letter(chr(o))[0] + increment_letter(increment_letter(chr(o))[0])[0] for o in range(ord('a'), ord('x') + 1)}

    new_password = increment_password(data)
    def check_password(password: str) -> bool:
        if any(ch in forbidden_chars for ch in password):
            return False

        has_a_three = False
        for three in sliding_window(password, 3):
            substr = three[0] + three[1] + three[2]
            if substr in consecutive_threes:
                has_a_three = True
                break

        if not has_a_three:
            return False

        last_pair_idx = None
        for (idx, pair) in enumerate(sliding_window(password, 2)):
            if pair[0] == pair[1]:
                if last_pair_idx == None:
                    last_pair_idx = idx
                elif idx - last_pair_idx >= 2:
                    return True

        return False

    while not check_password(new_password):
        new_password = increment_password(new_password)
    return new_password


def increment_password(password: str) -> str:
    new_password = ""
    increment_next = True
    for ch in password[::-1]:
        if increment_next:
            (new_ch, increment_next) = increment_letter(ch)
            new_password += new_ch
        else:
            new_password += ch
    return new_password[::-1]


def increment_letter(letter: str) -> tuple[str, bool]:
    code = ord(letter)
    pos = code - 97
    new_pos = pos + 1
    if new_pos > 25:
        return ('a', True)
    else:
        return (chr(new_pos + 97), False)


def test_a_sample_1():
    data = 'abcdefgh'
    assert solve(data) == 'abcdffaa'


def test_a_sample_2():
    data = 'ghijklmn'
    assert solve(data) == 'ghjaabcc'


def test_a_full():
    data = 'vzbxkghb'
    assert solve(data) == 'vzbxxyzz'


def test_b_full():
    data ='vzbxxyzz'
    assert solve(data) == 'vzcaabcc'


