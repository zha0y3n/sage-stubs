from sage.rings.integer import Int, Integer
from sage.structure.factorization_integer import IntegerFactorization

def aurifeuillian(
    n: Int,
    m: Int,
    F: Int | None = None,
    check: bool = True,
) -> list[Integer]: ...

def factor_aurifeuillian(n: Int, check: bool = True) -> list[Integer]: ...

def factor_cunningham(m: Int, proof: bool | None = None) -> IntegerFactorization: ...

def factor_trial_division(m: Int, limit: int = ...) -> IntegerFactorization: ...
