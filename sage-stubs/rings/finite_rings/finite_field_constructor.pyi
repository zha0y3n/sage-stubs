from typing import overload

from sage.rings.finite_rings.element_base import FinitePolyExtElement, FiniteRingElement
from sage.rings.finite_rings.finite_field_base import FiniteField
from sage.rings.integer import Int
from sage.rings.polynomial.polynomial_element import Polynomial
from sage.structure.factory import (
    FactoryArgument,
    FactoryCacheKey,
    FactoryExtraArgs,
    FactoryVersion,
    UniqueFactory,
)

class FiniteFieldFactory(UniqueFactory[FactoryCacheKey, FiniteField, bool]):
    def __init__(self, *args: FactoryArgument, **kwds: FactoryArgument) -> None: ...
    def create_key_and_extra_args(
        self, *args: FactoryArgument, **kwds: FactoryArgument
    ) -> tuple[FactoryCacheKey, FactoryExtraArgs]: ...
    def create_object(
        self, version: FactoryVersion, key: FactoryCacheKey, **kwds: FactoryArgument
    ) -> FiniteField: ...

@overload
def GF(
    q: Int,
    name: str,
    modulus: Int | str | Polynomial | None = None,
    proof: bool = True,
    **kwds: FactoryArgument,
) -> FiniteField[FinitePolyExtElement]: ...
@overload
def GF(
    q: Int,
    *,
    modulus: Polynomial,
    proof: bool = True,
    **kwds: FactoryArgument,
) -> FiniteField[FinitePolyExtElement]: ...
@overload
def GF(
    q: Int,
    name: str = "a",
    modulus: Int | str | Polynomial | None = None,
    proof: bool = True,
    **kwds: FactoryArgument,
) -> FiniteField[FiniteRingElement]: ...
