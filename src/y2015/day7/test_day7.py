import os
from dataclasses import dataclass
from enum import StrEnum

from parsy import regex, seq, string, string_from

from common.parsers_common import INT_PARSER, NEW_LINE_PARSER


def solve_a(data: str):
    assignments = parse_assignments(data)
    register_values: dict[str, int] = {}
    register_assigments: dict[str, LeftSide] = {}
    for a in assignments:
        register_assigments[a.right_side.name] = a.left_side

    def resolve(val: Value) -> int | None:
        match val:
            case Literal(value):
                return value
            case Reference(name):
                return register_values[name] if name in register_values else None

    def compute_signal(register: str):
        stack = [register]
        while len(stack) > 0:
            cur = stack.pop()
            if cur in register_values:
                continue
            
            expression = register_assigments[cur]
            match expression:
                case Literal(value):
                    register_values[cur] = value
                case Reference(name):
                    value = resolve(expression)
                    if value is None:
                        stack.append(cur)
                        stack.append(name)
                    else:
                        register_values[cur] = value
                case UnaryOperation(operand, operator):
                    match operand:
                        case Literal(value):
                            register_values[cur] = operator.apply(value)
                        case Reference(name):
                            if name in register_values:
                                register_values[cur] = operator.apply(register_values[name])
                            else:
                                stack.append(cur)
                                stack.append(name)
                case BinaryOperation(operandA, operandB, operator):
                    if isinstance(operandA, Literal) or operandA.name in register_values:
                        if isinstance(operandB, Literal) or operandB.name in register_values:
                            match operandA:
                                case Literal(v):
                                    operandAValue = v
                                case Reference(n):
                                    operandAValue = register_values[n]

                            match operandB:
                                case Literal(v):
                                    operandBValue = v
                                case Reference(n):
                                    operandBValue = register_values[n]

                            register_values[cur] = operator.apply(operandAValue, operandBValue)
                        else:
                            stack.append(cur)
                            stack.append(operandB.name)
                    else:
                        stack.append(cur)
                        stack.append(operandA.name)
        return register_values[register]
    return compute_signal('a')


def solve_b(data: str):
    assignments = parse_assignments(data)
    register_values: dict[str, int] = {}
    register_assigments: dict[str, LeftSide] = {}
    for a in assignments:
        register_assigments[a.right_side.name] = a.left_side

    def resolve(val: Value) -> int | None:
        match val:
            case Literal(value):
                return value
            case Reference(name):
                return register_values[name] if name in register_values else None

    def compute_signal(register: str):
        stack = [register]
        while len(stack) > 0:
            cur = stack.pop()
            if cur in register_values:
                continue
            
            expression = register_assigments[cur]
            match expression:
                case Literal(value):
                    register_values[cur] = value
                case Reference(name):
                    value = resolve(expression)
                    if value is None:
                        stack.append(cur)
                        stack.append(name)
                    else:
                        register_values[cur] = value
                case UnaryOperation(operand, operator):
                    match operand:
                        case Literal(value):
                            register_values[cur] = operator.apply(value)
                        case Reference(name):
                            if name in register_values:
                                register_values[cur] = operator.apply(register_values[name])
                            else:
                                stack.append(cur)
                                stack.append(name)
                case BinaryOperation(operandA, operandB, operator):
                    if isinstance(operandA, Literal) or operandA.name in register_values:
                        if isinstance(operandB, Literal) or operandB.name in register_values:
                            match operandA:
                                case Literal(v):
                                    operandAValue = v
                                case Reference(n):
                                    operandAValue = register_values[n]

                            match operandB:
                                case Literal(v):
                                    operandBValue = v
                                case Reference(n):
                                    operandBValue = register_values[n]

                            register_values[cur] = operator.apply(operandAValue, operandBValue)
                        else:
                            stack.append(cur)
                            stack.append(operandB.name)
                    else:
                        stack.append(cur)
                        stack.append(operandA.name)
        return register_values[register]
    signalA = compute_signal('a')
    register_values = {'b': signalA}
    return compute_signal('a')


def test_a_sample():
    data = load_data('sample')
    assert solve_a(data) == 65412


def test_a_full():
    data = load_data('full')
    assert solve_a(data) == 16076


# def test_b_sample():
#     data = load_data('sample')
#     assert solve_b(data) == 0
#
#
def test_b_full():
    data = load_data('full')
    assert solve_b(data) == 2797


@dataclass
class Literal:
    value: int


@dataclass
class Reference:
    name: str


type Value = Literal | Reference


def coerce16bit(num: int) -> int:
    return num if num >= 0 else num + 65536


class BinaryOperator(StrEnum):
    OR = 'OR'
    AND = 'AND'
    RIGHT_SHIFT = 'RSHIFT'
    LEFT_SHIFT = 'LSHIFT'

    def apply(self, operandA: int, operandB: int) -> int:
        match self:
            case BinaryOperator.OR:
                res = operandA | operandB
            case BinaryOperator.AND:
                res = operandA & operandB
            case BinaryOperator.RIGHT_SHIFT:
                res = operandA >> operandB
            case BinaryOperator.LEFT_SHIFT:
                res = operandA << operandB
            case _:
                raise RuntimeError(f'Unsupported operator: {self}')
        return coerce16bit(res)


@dataclass
class BinaryOperation:
    operandA: Value
    operandB: Value
    operator: BinaryOperator


class UnaryOperator(StrEnum):
    NOT = 'NOT'

    def apply(self, operand: int) -> int:
        match self: 
            case UnaryOperator.NOT:
                res = ~operand
            case _:
                raise RuntimeError(f'Unsupported operator: {self}')
        return coerce16bit(res)



@dataclass 
class UnaryOperation:
    operand: Value
    operator: UnaryOperator


type LeftSide = Value | UnaryOperation | BinaryOperation

@dataclass
class Assignment:
    left_side: LeftSide
    right_side: Reference


def parse_assignments(data: str) -> list[Assignment]:
    literal_parser = INT_PARSER.map(Literal)
    reference_parser = regex(r'[a-z]+').map(Reference)
    value_parser = literal_parser | reference_parser
    unary_operator_parser = string_from(*[uop.value for uop in UnaryOperator]).map(UnaryOperator)
    unary_operation_parser = seq(operator = unary_operator_parser, _=string(' '), operand = value_parser).combine_dict(UnaryOperation) # only prefix operators for now
    binary_operator_parser = string_from(*[bop.value for bop in BinaryOperator]).map(BinaryOperator)
    binary_operation_parser = seq(operandA = value_parser, _1=string(' '), operator = binary_operator_parser, _2=string(' '), operandB = value_parser).combine_dict(BinaryOperation)
    left_side_parser = binary_operation_parser | unary_operation_parser | value_parser
    assignment_parser = seq(left_side = left_side_parser, _=string(' -> '), right_side = reference_parser).combine_dict(Assignment)
    assignments_parser = (assignment_parser << NEW_LINE_PARSER).many()
    return assignments_parser.parse(data)


def load_data(set: str) -> str:
    with open(os.path.dirname(__file__) + f'/{set}.txt') as f:
        content = f.read()
    return content

