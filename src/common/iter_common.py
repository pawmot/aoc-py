import itertools
from collections.abc import Iterable
from typing import TypeVar

T = TypeVar('T')
def sliding_window[T](iterable: Iterable[T], n: int):
    iterables = itertools.tee(iterable, n)
    
    for it, num_skipped in zip(iterables, itertools.count()):
        for _ in range(num_skipped):
            _ = next(it, None)
    
    return zip(*iterables)


_NO_FILL = object()


def tumbling_window[T](iterable: Iterable[T], n: int, fillvalue: T = _NO_FILL):
    """Non-overlapping windows of size n.

    If fillvalue is given, the last window is padded to length n with it;
    otherwise the last window may be shorter.
    """
    if n < 1:
        raise ValueError("n must be at least 1")
    if fillvalue is _NO_FILL:
        return itertools.batched(iterable, n)
    it = iter(iterable)
    return itertools.zip_longest(*[it] * n, fillvalue=fillvalue)
