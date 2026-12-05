from enum import StrEnum
from typing import TypeVar

from parsy import regex, string, string_from


INT_PARSER = regex(r'0|-?[1-9][0-9]*').map(int)

HEX_PARSER = regex(r'(?:[0-9]|[a-f]){2}')

NEW_LINE_PARSER = string('\n')

# TEnum = TypeVar('TEnum', bound=StrEnum)
# def enum_parser[TEnum](): TEnum = 
#     return string_from(*[member.value for member in TEnum]).map(TEnum)
