from sage.rings.integer import Int, Integer
from sage.rings.padics.padic_generic_element import pAdicGenericElement
from sage.rings.rational import Rational
from sage.rings.real_mpfr import RealNumber
from sage.structure.parent import ElementConstructorInput

def raise_error(
    error: Int | Rational | RealNumber,
    permissive: ElementConstructorInput = ...,
) -> pAdicGenericElement: ...
