from typing import TypeVar
from sage.rings.integer import Int, Integer

_T = TypeVar('_T')

def generic_power(a: _T, n: Int) -> _T: ...
