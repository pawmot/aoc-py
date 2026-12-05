import os

from dataclasses import dataclass
from pickle import INT

from parsy import regex, seq, string, string_from

from common.parsers_common import HEX_PARSER, INT_PARSER, NEW_LINE_PARSER

def solve_a(data):
    strings = parse_strings(data)
    strlength = sum([s.strlength() for s in strings])
    codelength = sum([s.codelength() for s in strings])
    return codelength - strlength


def solve_b(data):
    strings = parse_strings(data)
    encodedlength = sum([s.encodedlength() for s in strings])
    codelength = sum([s.codelength() for s in strings])
    return encodedlength - codelength


def test_a_sample():
    data = load_data('sample')
    assert solve_a(data) == 12


def test_a_full():
    data = load_data('full')
    assert solve_a(data) == 1333


def test_b_sample():
    data = load_data('sample')
    assert solve_b(data) == 19


def test_b_full():
    data = load_data('full')
    assert solve_b(data) == 2046


def load_data(set: str) -> str:
    with open(os.path.dirname(__file__) + f'/{set}.txt') as f:
        content = f.read()
    return content


@dataclass
class ExactChar:
    char: str
    strlength = 1
    codelength = 1
    encodedlength = 1

@dataclass
class EscapedChar:
    escapedChar: str
    strlength = 1
    codelength = 2
    encodedlength = 4

@dataclass
class HexChar:
    code: str
    strlength = 1
    codelength = 4
    encodedlength = 5

type Char = ExactChar | EscapedChar | HexChar

@dataclass
class String:
    chars: list[Char]
    
    def strlength(self):
        return sum([c.strlength for c in self.chars])

    def codelength(self):
        return 2 + sum([c.codelength for c in self.chars])

    def encodedlength(self):
        return 6 + sum([c.encodedlength for c in self.chars])

def parse_strings(data: str) -> list[String]:
    quote_parser = string('"')
    exact_char_parser = regex(r'[a-z]').map(ExactChar)
    escaped_char_parser = string('\\').then(string_from('"', "\\")).map(EscapedChar)
    hex_char_parser = string('\\x').then(HEX_PARSER).map(HexChar)
    char_parser = hex_char_parser | escaped_char_parser | exact_char_parser
    string_parser = seq(_1=quote_parser, chars = char_parser.many(), _2=quote_parser, _3=NEW_LINE_PARSER).combine_dict(String)
    strings_parser = string_parser.many()
    return strings_parser.parse(data)

