from sage.rings.integer import Int, Integer
from sage.rings.number_field.number_field import NumberField_generic
from sage.rings.number_field.number_field_element import NumberFieldElement
from sage.rings.polynomial.multi_polynomial import MPolynomial
from sage.rings.polynomial.polynomial_element import Polynomial
from sage.rings.rational import Rational
from sage.structure.element import RingElement
from sage.structure.parent import ElementConstructorInput
from sage.structure.sage_object import SageObject

def integral_elements_in_box(
    K: NumberField_generic, C: RingElement | Int | Rational
) -> NumberFieldElement: ...

eps_global: NumberFieldElement

class tr_data_rel(SageObject):
    def __init__(
        self,
        F: ElementConstructorInput,
        m: Int,
        B: NumberFieldElement | ElementConstructorInput,
        a: NumberFieldElement | ElementConstructorInput = ...,
    ) -> None: ...
    def incr(
        self,
        f_out: Int,
        verbose: Int = ...,
        haltk: Int = ...,
    ) -> NumberFieldElement: ...

def enumerate_totallyreal_fields_rel(
    F: Polynomial | MPolynomial,
    m: Int,
    B: NumberFieldElement | ElementConstructorInput,
    a: NumberFieldElement | ElementConstructorInput = ...,
    verbose: Int = ...,
    return_seqs: Int = ...,
    return_pari_objects: Int = ...,
) -> NumberFieldElement: ...
def enumerate_totallyreal_fields_all(
    n: Int,
    B: NumberFieldElement | ElementConstructorInput,
    verbose: Int = ...,
    return_seqs: Int = ...,
    return_pari_objects: Int = ...,
) -> NumberFieldElement: ...
