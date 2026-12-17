from sage.rings.integer import Int, Integer
from sage.rings.padics.generic_nodes import pAdicFieldGeneric, pAdicRingGeneric
from sage.rings.polynomial.polynomial_element import Polynomial
from sage.structure.factorization import Factorization
from sage.structure.factory import (
    FactoryArgument,
    FactoryCacheKey,
    FactoryExtraArgs,
    FactoryVersion,
    UniqueFactory,
)
from sage.structure.parent import Parent

type _QInput = (
    Integer | int | tuple[Integer, int] | list[tuple[Integer, int]] | Factorization
)

class Qp_class(UniqueFactory):
    def create_key(
        self, *args: FactoryArgument, **kwds: FactoryArgument
    ) -> FactoryCacheKey: ...
    def create_object(
        self,
        version: FactoryVersion,
        key: FactoryCacheKey,
        **extra_args: FactoryArgument,
    ) -> pAdicFieldGeneric: ...

class Zp_class(UniqueFactory):
    def create_key(
        self, *args: FactoryArgument, **kwds: FactoryArgument
    ) -> FactoryCacheKey: ...
    def create_object(
        self,
        version: FactoryVersion,
        key: FactoryCacheKey,
        **extra_args: FactoryArgument,
    ) -> pAdicRingGeneric: ...

class pAdicExtension_class(UniqueFactory):
    def create_key_and_extra_args(
        self, *args: FactoryArgument, **kwds: FactoryArgument
    ) -> tuple[FactoryCacheKey, FactoryExtraArgs]: ...
    def create_object(
        self,
        version: FactoryVersion,
        key: FactoryCacheKey,
        **extra_args: FactoryArgument,
    ) -> pAdicRingGeneric | pAdicFieldGeneric: ...

def _canonicalize_show_prec(
    type: str, print_mode: str | None, show_prec: bool | str | None = None
) -> tuple[str, bool]: ...
def get_key_base(
    p: Int,
    prec: Int | None,
    type: str,
    print_mode: str | None,
    names: str | tuple[str, ...] | None,
    ram_name: str | None,
    print_pos: int | None,
    print_sep: str | None,
    print_alphabet: tuple[str, ...] | None,
    print_max_terms: int | None,
    show_prec: bool | str | None,
    check: bool,
    valid_types: list[str],
    label: str | None = None,
) -> FactoryCacheKey: ...
def Qp(
    p: Int,
    prec: Int | None = None,
    type: str = "capped-rel",
    print_mode: str | None = None,
    names: str | tuple[str, ...] | None = None,
    ram_name: str | None = None,
    print_pos: int | None = None,
    print_sep: str | None = None,
    print_alphabet: tuple[str, ...] | None = None,
    print_max_terms: int | None = None,
    show_prec: bool | str | None = None,
    check: bool = True,
    label: str | None = None,
) -> pAdicFieldGeneric: ...
def Zp(
    p: Int,
    prec: Int | None = None,
    type: str = "capped-rel",
    print_mode: str | None = None,
    names: str | tuple[str, ...] | None = None,
    ram_name: str | None = None,
    print_pos: int | None = None,
    print_sep: str | None = None,
    print_alphabet: tuple[str, ...] | None = None,
    print_max_terms: int | None = None,
    show_prec: bool | str | None = None,
    check: bool = True,
    label: str | None = None,
) -> pAdicRingGeneric: ...
def QpCR(
    p: Int,
    prec: Int | None = None,
    *args: FactoryArgument,
    **kwds: FactoryArgument,
) -> pAdicFieldGeneric: ...
def QpFP(
    p: Int,
    prec: Int | None = None,
    *args: FactoryArgument,
    **kwds: FactoryArgument,
) -> pAdicFieldGeneric: ...
def QpLC(
    p: Int,
    prec: Int | None = None,
    *args: FactoryArgument,
    **kwds: FactoryArgument,
) -> pAdicFieldGeneric: ...
def QpLF(
    p: Int,
    prec: Int | None = None,
    *args: FactoryArgument,
    **kwds: FactoryArgument,
) -> pAdicFieldGeneric: ...
def QpER(
    p: Int,
    prec: Int | None = None,
    halt: int | None = None,
    secure: bool = False,
    *args: FactoryArgument,
    **kwds: FactoryArgument,
) -> pAdicFieldGeneric: ...
def Qq(
    q: _QInput,
    prec: Int | None = None,
    type: str = "capped-rel",
    modulus: Polynomial | None = None,
    names: str | tuple[str, ...] | None = None,
    print_mode: str | None = None,
    ram_name: str | None = None,
    res_name: str | None = None,
    print_pos: int | None = None,
    print_sep: str | None = None,
    print_max_ram_terms: int | None = None,
    print_max_unram_terms: int | None = None,
    print_max_terse_terms: int | None = None,
    show_prec: bool | str | None = None,
    check: bool = True,
    implementation: str = "FLINT",
) -> pAdicFieldGeneric: ...
def QqCR(
    q: _QInput,
    prec: Int | None = None,
    *args: FactoryArgument,
    **kwds: FactoryArgument,
) -> pAdicFieldGeneric: ...
def QqFP(
    q: _QInput,
    prec: Int | None = None,
    *args: FactoryArgument,
    **kwds: FactoryArgument,
) -> pAdicFieldGeneric: ...
def Zq(
    q: _QInput,
    prec: Int | None = None,
    type: str = "capped-rel",
    modulus: Polynomial | None = None,
    names: str | tuple[str, ...] | None = None,
    print_mode: str | None = None,
    ram_name: str | None = None,
    res_name: str | None = None,
    print_pos: int | None = None,
    print_sep: str | None = None,
    print_max_ram_terms: int | None = None,
    print_max_unram_terms: int | None = None,
    print_max_terse_terms: int | None = None,
    show_prec: bool | str | None = None,
    check: bool = True,
    implementation: str = "FLINT",
) -> pAdicRingGeneric: ...
def ZpCR(
    p: Int,
    prec: Int | None = None,
    *args: FactoryArgument,
    **kwds: FactoryArgument,
) -> pAdicRingGeneric: ...
def ZpCA(
    p: Int,
    prec: Int | None = None,
    *args: FactoryArgument,
    **kwds: FactoryArgument,
) -> pAdicRingGeneric: ...
def ZpFM(
    p: Int,
    prec: Int | None = None,
    *args: FactoryArgument,
    **kwds: FactoryArgument,
) -> pAdicRingGeneric: ...
def ZpFP(
    p: Int,
    prec: Int | None = None,
    *args: FactoryArgument,
    **kwds: FactoryArgument,
) -> pAdicRingGeneric: ...
def ZqCR(
    q: _QInput,
    prec: Int | None = None,
    *args: FactoryArgument,
    **kwds: FactoryArgument,
) -> pAdicRingGeneric: ...
def ZqCA(
    q: _QInput,
    prec: Int | None = None,
    *args: FactoryArgument,
    **kwds: FactoryArgument,
) -> pAdicRingGeneric: ...
def ZqFM(
    q: _QInput,
    prec: Int | None = None,
    *args: FactoryArgument,
    **kwds: FactoryArgument,
) -> pAdicRingGeneric: ...
def ZqFP(
    q: _QInput,
    prec: Int | None = None,
    *args: FactoryArgument,
    **kwds: FactoryArgument,
) -> pAdicRingGeneric: ...
def ZpLC(
    p: Int,
    prec: Int | None = None,
    *args: FactoryArgument,
    **kwds: FactoryArgument,
) -> pAdicRingGeneric: ...
def ZpLF(
    p: Int,
    prec: Int | None = None,
    *args: FactoryArgument,
    **kwds: FactoryArgument,
) -> pAdicRingGeneric: ...
def ZpER(
    p: Int,
    prec: Int | None = None,
    halt: int | None = None,
    secure: bool = False,
    *args: FactoryArgument,
    **kwds: FactoryArgument,
) -> pAdicRingGeneric: ...
def split(poly: Polynomial, prec: int) -> list[Polynomial]: ...
def truncate_to_prec(poly: Polynomial, R: Parent, absprec: int) -> Polynomial: ...
def krasner_check(poly: Polynomial, prec: int) -> bool: ...
def is_eisenstein(poly: Polynomial) -> bool: ...
def is_unramified(poly: Polynomial) -> bool: ...
