from collections.abc import Sequence
from typing import Literal

from sage.rings.finite_rings.element_base import FiniteRingElement
from sage.rings.integer import Int, Integer

type IntegerTuple = tuple[int | Integer, ...]
type OddMilnorMonomial = tuple[IntegerTuple, IntegerTuple]
type SteenrodCoefficient = int | Integer | FiniteRingElement

def milnor_multiplication(
    r: IntegerTuple,
    s: IntegerTuple,
) -> dict[IntegerTuple, Literal[1]]: ...
def multinomial(
    values: Sequence[Int],
) -> int | Integer | None: ...
def milnor_multiplication_odd(
    m1: OddMilnorMonomial,
    m2: OddMilnorMonomial,
    p: Int,
) -> dict[OddMilnorMonomial, FiniteRingElement]: ...
def multinomial_odd(
    values: Sequence[Int],
    p: Int,
) -> FiniteRingElement: ...
def binomial_mod2(
    n: Int,
    k: Int,
) -> Literal[0, 1]: ...
def binomial_modp(
    n: Int,
    k: Int,
    p: Int,
) -> int | FiniteRingElement: ...
def adem(
    a: Int,
    b: Int,
    c: Int = ...,
    p: Int = ...,
    generic: bool | None = ...,
) -> dict[IntegerTuple, SteenrodCoefficient]: ...
def make_mono_admissible(
    mono: IntegerTuple,
    p: Int = ...,
    generic: bool | None = ...,
) -> dict[IntegerTuple, SteenrodCoefficient]: ...
