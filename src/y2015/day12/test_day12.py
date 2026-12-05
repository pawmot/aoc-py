from dataclasses import dataclass
import os, re

from parsy import forward_declaration, regex, seq, string

from common.parsers_common import INT_PARSER, NEW_LINE_PARSER

def solve_a(data):
    regexp = re.compile(r'0|-?[1-9][0-9]*')
    sum = 0
    match = regexp.search(data)
    while match != None:
        sum += int(match.group())
        match = regexp.search(data, match.span()[1])
    return sum


def solve_b(data):
    def compute(js: JSType) -> int:
        match js:
            case JSNumber(val):
                return val
            case JSString(_):
                return 0
            case JSArray(elements):
                return sum(compute(el) for el in elements)
            case JSObject(fields):
                if any(fields[f] == JSString('red') for f in fields):
                    return 0
                else:
                    return sum(compute(fields[f]) for f in fields)
    js = parseJS(data)
    return compute(js)


def test_a_sample():
    data = '{"a":2,"b":4}'
    assert solve_a(data) == 6


def test_a_full():
    data = load_data('full')
    assert solve_a(data) == 191164


def test_b_sample():
    data = '[1,{"c":"red","b":2},3]'
    assert solve_b(data) == 4


def test_b_full():
    data = load_data('full')
    assert solve_b(data) == 87842


def load_data(set: str):
    with open(os.path.dirname(__file__) + f'/{set}.txt') as f:
        content = f.read()
    return content

@dataclass()
class JSArray:
    elements: list['JSType']

@dataclass()
class JSObject:
    fields: dict[str, 'JSType']

@dataclass()
class JSNumber:
    val: int

@dataclass()
class JSString:
    val: str

type JSType = JSArray | JSObject | JSNumber | JSString

def parseJS(data: str) -> JSType:
    jstype_parser = forward_declaration()
    jsnumber_parser = INT_PARSER.map(JSNumber)
    string_parser = (string('"') >> regex(r'[^"]*') << string('"'))
    jsstring_parser = string_parser.map(JSString)
    jsarray_parser = (string('[') >> jstype_parser.sep_by(string(',')) << string(']')).map(JSArray)
    @dataclass()
    class JSField:
        name: str
        value: JSType
    jsfield_parser = seq(name = string_parser, _ = string(':'), value = jstype_parser).combine_dict(JSField)
    fields_to_jsobject_fn = lambda fields: JSObject({f.name: f.value for f in fields})
    jsobject_parser = (string('{') >> jsfield_parser.sep_by(string(',')) << string('}')).map(fields_to_jsobject_fn)
    jstype_parser.become(jsnumber_parser | jsstring_parser | jsarray_parser | jsobject_parser)
    jstype_parser = jstype_parser << NEW_LINE_PARSER.optional()
    return jstype_parser.parse(data)

