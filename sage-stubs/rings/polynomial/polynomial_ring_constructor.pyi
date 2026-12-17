from typing import overload

from sage.categories.category import Category
from sage.rings.integer import Int
from sage.rings.integer_ring import IntegerRing_class
from sage.rings.polynomial.multi_polynomial_ring_base import MPolynomialRing_base
from sage.rings.polynomial.polynomial_integer_dense_flint import (
    Polynomial_integer_dense_flint,
)
from sage.rings.polynomial.polynomial_rational_flint import Polynomial_rational_flint
from sage.rings.polynomial.polynomial_ring import PolynomialRing_generic
from sage.rings.rational_field import RationalField
from sage.rings.ring import Ring
from sage.structure.parent import Parent

@overload
def PolynomialRing(base_ring: Ring, n: Int, names: str | list[str] | tuple[str, ...], *args: object, **kwds: object) -> MPolynomialRing_base: ...
@overload
def PolynomialRing(base_ring: Ring, names: str, n: Int, *args: object, **kwds: object) -> MPolynomialRing_base: ...
@overload
def PolynomialRing(base_ring: Ring, names: list[str] | tuple[str, ...], *args: object, **kwds: object) -> MPolynomialRing_base: ...
@overload
def PolynomialRing(base_ring: Ring, name1: str, name2: str, *names: str, **kwds: object) -> MPolynomialRing_base: ...
@overload
def PolynomialRing(
    base_ring: IntegerRing_class,
    name: str,
    *,
    sparse: bool = ...,
    order: str = ...,
    implementation: str | None = ...,
) -> PolynomialRing_generic[Polynomial_integer_dense_flint]: ...
@overload
def PolynomialRing(
    base_ring: IntegerRing_class,
    *,
    names: str = ...,
    sparse: bool = ...,
    order: str = ...,
    implementation: str | None = ...,
) -> PolynomialRing_generic[Polynomial_integer_dense_flint]: ...
@overload
def PolynomialRing(
    base_ring: RationalField,
    name: str,
    *,
    sparse: bool = ...,
    order: str = ...,
    implementation: str | None = ...,
) -> PolynomialRing_generic[Polynomial_rational_flint]: ...
@overload
def PolynomialRing(
    base_ring: RationalField,
    *,
    names: str = ...,
    sparse: bool = ...,
    order: str = ...,
    implementation: str | None = ...,
) -> PolynomialRing_generic[Polynomial_rational_flint]: ...
@overload
def PolynomialRing(
    base_ring: Ring,
    name: str,
    *,
    sparse: bool = ...,
    order: str = ...,
    implementation: str | None = ...,
) -> PolynomialRing_generic: ...
@overload
def PolynomialRing(
    base_ring: Ring,
    *,
    names: str = ...,
    sparse: bool = ...,
    order: str = ...,
    implementation: str | None = ...,
) -> PolynomialRing_generic: ...
@overload
def PolynomialRing(base_ring: Ring, *args: object, **kwds: object) -> PolynomialRing_generic | MPolynomialRing_base: ...

def unpickle_PolynomialRing(base_ring: Ring, arg1: object = None, arg2: object = None, sparse: bool = False) -> PolynomialRing_generic: ...
def polynomial_default_category(base_ring_category: Category, n_variables: int) -> Category: ...
def BooleanPolynomialRing_constructor(n: int | None = None, names: object = None, order: str = "lex") -> Parent: ...
