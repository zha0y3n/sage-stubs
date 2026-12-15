from sage.rings.integer import Int, Integer
from sage.rings.padics.padic_generic import pAdicGeneric
from sage.rings.padics.padic_generic_element import pAdicGenericElement
from sage.structure.parent import ElementConstructorInput

python_min: pAdicGenericElement
python_max: pAdicGenericElement

def gauss_sum(
    a: pAdicGenericElement | ElementConstructorInput,
    p: Int,
    f: Int,
    prec: Int = ...,
    factored: Int = ...,
    algorithm: str = ...,
    parent: pAdicGeneric = ...,
) -> pAdicGenericElement: ...
def min(*L: ElementConstructorInput) -> pAdicGenericElement: ...
def max(*L: ElementConstructorInput) -> pAdicGenericElement: ...
def precprint(
    prec_type: ElementConstructorInput,
    prec_cap: ElementConstructorInput,
    p: Int,
) -> pAdicGenericElement: ...
def trim_zeros(L: ElementConstructorInput) -> pAdicGenericElement: ...
