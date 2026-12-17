from collections.abc import Sequence
from typing import overload

from sage.rings.finite_rings.element_base import FiniteRingElement
from sage.rings.finite_rings.finite_field_base import FiniteField
from sage.rings.integer import Int
from sage.rings.number_field.number_field import NumberField_generic
from sage.rings.padics.generic_nodes import pAdicFieldGeneric
from sage.rings.polynomial.polynomial_element import Polynomial
from sage.rings.rational import Rational
from sage.rings.rational_field import RationalField
from sage.rings.ring import Field, Ring
from sage.schemes.elliptic_curves.ell_field import EllipticCurve_field
from sage.schemes.elliptic_curves.ell_finite_field import EllipticCurve_finite_field
from sage.schemes.elliptic_curves.ell_generic import EllipticCurve_generic
from sage.schemes.elliptic_curves.ell_number_field import EllipticCurve_number_field
from sage.schemes.elliptic_curves.ell_padic_field import EllipticCurve_padic_field
from sage.schemes.elliptic_curves.ell_rational_field import EllipticCurve_rational_field
from sage.schemes.generic.algebraic_scheme import AlgebraicScheme
from sage.schemes.projective.projective_point import ProjectivePoint

class EllipticCurveFactory:
    @overload
    def __call__(
        self, K: FiniteField, *args: object, **kwds: object
    ) -> EllipticCurve_finite_field: ...
    @overload
    def __call__(
        self, K: RationalField, *args: object, **kwds: object
    ) -> EllipticCurve_rational_field: ...
    @overload
    def __call__(
        self, label: str, *args: object, **kwds: object
    ) -> EllipticCurve_rational_field: ...
    @overload
    def __call__(
        self, K: NumberField_generic, *args: object, **kwds: object
    ) -> EllipticCurve_number_field: ...
    @overload
    def __call__(
        self, K: pAdicFieldGeneric, *args: object, **kwds: object
    ) -> EllipticCurve_padic_field: ...
    @overload
    def __call__(
        self, K: Field, *args: object, **kwds: object
    ) -> EllipticCurve_field: ...
    @overload
    def __call__(
        self, data: Sequence[FiniteRingElement], *args: object, **kwds: object
    ) -> EllipticCurve_finite_field: ...
    @overload
    def __call__(
        self, data: Sequence[Int | Rational], *args: object, **kwds: object
    ) -> EllipticCurve_rational_field: ...
    @overload
    def __call__(
        self, *args: object, **kwds: object
    ) -> EllipticCurve_generic: ...
    def create_key_and_extra_args(
        self,
        x: object = ...,
        y: object = ...,
        j: object = ...,
        minimal_twist: bool = ...,
    ) -> tuple[tuple[object, ...], dict[str, object]]: ...
    def create_object(self, version: str, key: tuple[object, ...], **extra_args: object) -> EllipticCurve_generic: ...

EllipticCurve: EllipticCurveFactory

def _parse_multivariate_defining_equation(g: object) -> list[object]: ...
def coefficients_from_Weierstrass_polynomial(f: Polynomial) -> tuple[object, object, object, object, object]: ...
def EllipticCurve_from_Weierstrass_polynomial(f: Polynomial) -> EllipticCurve_generic: ...
def EllipticCurve_from_c4c6(c4: object, c6: object) -> EllipticCurve_generic: ...
@overload
def EllipticCurve_from_j(j: FiniteRingElement, minimal_twist: bool = ...) -> EllipticCurve_finite_field: ...
@overload
def EllipticCurve_from_j(j: Int | Rational, minimal_twist: bool = ...) -> EllipticCurve_rational_field: ...
@overload
def EllipticCurve_from_j(j: object, minimal_twist: bool = ...) -> EllipticCurve_generic: ...
def coefficients_from_j(j: object, minimal_twist: bool = ...) -> tuple[object, object, object, object, object]: ...
def EllipticCurve_from_cubic(F: Polynomial, P: list[object] | tuple[object, ...] | None = ..., morphism: bool = ...) -> EllipticCurve_generic | tuple[EllipticCurve_generic, object]: ...
def tangent_at_smooth_point(C: AlgebraicScheme, P: ProjectivePoint | list[object] | tuple[object, ...]) -> Polynomial: ...
def chord_and_tangent(F: Polynomial, P: ProjectivePoint | list[object] | tuple[object, ...]) -> ProjectivePoint: ...
def projective_point(p: object) -> ProjectivePoint: ...
def are_projectively_equivalent(P: object, Q: object, base_ring: Ring) -> bool: ...
def EllipticCurves_with_good_reduction_outside_S(S: list[object] = ..., proof: bool | None = ..., verbose: bool = ...) -> list[EllipticCurve_generic]: ...
