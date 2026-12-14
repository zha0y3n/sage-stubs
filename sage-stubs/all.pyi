from collections.abc import Callable, Iterable, Sequence
from copy import copy as copy
from copy import deepcopy as deepcopy
from time import sleep as sleep
from typing import Literal, TypeVar, overload

from sage.algebras.free_algebra import FreeAlgebra as FreeAlgebra
from sage.algebras.quatalg.quaternion_algebra import QuaternionAlgebra_abstract
from sage.groups.abelian_gps.abelian_group import AbelianGroup_class
from sage.groups.additive_abelian.additive_abelian_group import AdditiveAbelianGroup_class
from sage.rings.fraction_field import FractionField_generic
from sage.rings.ideal import Ideal_generic, ideal as ideal
from sage.rings.number_field.number_field import CyclotomicField as CyclotomicField
from sage.rings.polynomial.polynomial_quotient_ring import PolynomialQuotientRing_generic
from sage.rings.power_series_ring import PowerSeriesRing_generic
from sage.rings.quotient_ring import QuotientRing_generic
from sage.schemes.affine.affine_space import AffineSpace_generic
from sage.schemes.projective.projective_space import ProjectiveSpace_abstract
from sage.arith.misc import (
    binomial as binomial,
    euler_phi as euler_phi,
    factor as factor,
    factorial as factorial,
    four_squares as four_squares,
    fundamental_discriminant as fundamental_discriminant,
    gcd as gcd,
    is_prime as is_prime,
    jacobi_symbol as jacobi_symbol,
    kronecker_symbol as kronecker_symbol,
    lcm as lcm,
    legendre_symbol as legendre_symbol,
    moebius as moebius,
    next_prime as next_prime,
    nth_prime as nth_prime,
    number_of_divisors as number_of_divisors,
    previous_prime as previous_prime,
    prime_pi as prime_pi,
    prime_range as prime_range,
    primitive_root as primitive_root,
    random_prime as random_prime,
    sigma as sigma,
    subfactorial as subfactorial,
    three_squares as three_squares,
    two_squares as two_squares,
)
from sage.calculus.functional import (
    derivative as derivative,
    diff as diff,
    integral as integral,
    integrate as integrate,
    limit as limit,
    taylor as taylor,
)
from sage.categories.category_with_axiom import uncamelcase as uncamelcase
from sage.categories.map import Map
from sage.categories.morphism import Morphism
from sage.combinat.all import (
    CombinatorialElement as CombinatorialElement,
    CombinatorialObject as CombinatorialObject,
    FinitePoset as FinitePoset,
    Poset as Poset,
    Subsets as Subsets,
)
from sage.combinat.free_module import CombinatorialFreeModule
from sage.combinat.partition import Partition as Partition
from sage.combinat.permutation import Permutation as Permutation
from sage.functions.log import exp as exp
from sage.functions.log import ln as ln
from sage.functions.other import (
    abs as abs,
    ceil as ceil,
    conjugate as conjugate,
    floor as floor,
    imag_part as imag_part,
    real_part as real_part,
    sqrt as sqrt,
)
from sage.functions.trig import (
    cos as cos,
    sin as sin,
    tan as tan,
)
from sage.graphs.digraph import DiGraph as DiGraph
from sage.graphs.graph import Graph as Graph
from sage.groups.generic import (
    bsgs as bsgs,
    discrete_log as discrete_log,
    discrete_log_lambda as discrete_log_lambda,
    discrete_log_rho as discrete_log_rho,
    order_from_bounds as order_from_bounds,
    order_from_multiple as order_from_multiple,
)
from sage.groups.perm_gps.permgroup import (
    PermutationGroup_generic,
    PermutationGroupGeneratorInput,
)
from sage.groups.perm_gps.permgroup_named import (
    AlternatingGroup as AlternatingGroup,
    CyclicPermutationGroup as CyclicPermutationGroup,
    DihedralGroup as DihedralGroup,
    SymmetricGroup as SymmetricGroup,
)
from sage.matrix.constructor import (
    block_diagonal_matrix as block_diagonal_matrix,
    block_matrix as block_matrix,
    column_matrix as column_matrix,
    companion_matrix as companion_matrix,
    diagonal_matrix as diagonal_matrix,
    elementary_matrix as elementary_matrix,
    identity_matrix as identity_matrix,
    jordan_block as jordan_block,
    matrix as matrix,
    ones_matrix as ones_matrix,
    random_matrix as random_matrix,
    zero_matrix as zero_matrix,
)
from sage.matrix.matrix_space import MatrixSpace as MatrixSpace
from sage.misc.cachefunc import (
    cached_function as cached_function,
    cached_method as cached_method,
)
from sage.misc.functional import (
    N as N,
    charpoly as charpoly,
    denominator as denominator,
    det as det,
    is_even as is_even,
    is_odd as is_odd,
    isqrt as isqrt,
    log as log,
    minpoly as minpoly,
    multiplicative_order as multiplicative_order,
    n as n,
    norm as norm,
    numerical_approx as numerical_approx,
    numerator as numerator,
    order as order,
    rank as rank,
)
from sage.misc.lazy_attribute import (
    lazy_attribute as lazy_attribute,
    lazy_class_attribute as lazy_class_attribute,
)
from sage.misc.prandom import (
    choice as choice,
    randint as randint,
    randrange as randrange,
    shuffle as shuffle,
)
from sage.misc.unknown import (
    Unknown as Unknown,
    UnknownClass as UnknownClass,
)
from sage.modules.free_module import (
    FreeModule_ambient,
    FreeModule_ambient_field,
    MatrixData,
    ModuleRank,
    span as span,
)
from sage.modules.free_module_element import (
    random_vector as random_vector,
    vector as vector,
    zero_vector as zero_vector,
)
from sage.rings.all import (
    AA as AA,
    NN as NN,
    QQ as QQ,
    ZZ as ZZ,
    AlgebraicField as AlgebraicField,
    AlgebraicNumber as AlgebraicNumber,
    AlgebraicReal as AlgebraicReal,
    AlgebraicRealField as AlgebraicRealField,
    Integer as Integer,
    IntegerRing_class as IntegerRing_class,
    NonNegativeIntegerSemiring as NonNegativeIntegerSemiring,
    QQbar as QQbar,
    Rational as Rational,
    RationalField as RationalField,
)
from sage.rings.complex_double import CDF as CDF
from sage.rings.complex_mpfr import ComplexField_class, ComplexNumber as ComplexNumber
from sage.rings.continued_fraction import (
    continued_fraction as continued_fraction,
    convergents as convergents,
)
from sage.rings.finite_rings.finite_field_base import FiniteField as _FiniteFieldType
from sage.rings.finite_rings.finite_field_constructor import FactoryArgument
from sage.rings.finite_rings.integer_mod import (
    IntegerMod_abstract,
    Mod as Mod,
)
from sage.rings.finite_rings.integer_mod_ring import IntegerModRing_generic
from sage.rings.imaginary_unit import I as I
from sage.rings.infinity import (
    Infinity as Infinity,
    MinusInfinity as MinusInfinity,
    PlusInfinity as PlusInfinity,
    infinity as infinity,
)
from sage.rings.integer_ring import crt_basis as crt_basis
from sage.rings.laurent_series_ring import LaurentSeriesRing as LaurentSeriesRing
from sage.rings.number_field.number_field import (
    NumberField_generic,
)
from sage.rings.polynomial.laurent_polynomial_ring import LaurentPolynomialRing_generic
from sage.rings.polynomial.multi_polynomial import MPolynomial
from sage.rings.polynomial.multi_polynomial_ring_base import MPolynomialRing_base
from sage.rings.polynomial.polynomial_element import Polynomial
from sage.rings.polynomial.polynomial_ring import (
    PolynomialRing_generic,
    polygen as polygen,
    polygens as polygens,
)
from sage.rings.real_double import RDF as RDF
from sage.rings.real_mpfr import RealField_class, RealNumber as RealNumber
from sage.rings.ring import Field, Ring
from sage.schemes.elliptic_curves.constructor import (
    EllipticCurve_from_cubic as EllipticCurve_from_cubic,
    EllipticCurve_from_j as EllipticCurve_from_j,
)
from sage.schemes.elliptic_curves.ell_finite_field import EllipticCurve_finite_field
from sage.sets.all import (
    DisjointSet as DisjointSet,
    Family as Family,
    LazyFamily as LazyFamily,
    Set as Set,
)
from sage.sets.primes import Primes as Primes
from sage.structure.coerce_dict import (
    MonoDict as MonoDict,
    TripleDict as TripleDict,
)
from sage.structure.dynamic_class import dynamic_class as dynamic_class
from sage.structure.element import (
    Element as Element,
    FieldElement,
    RingElement,
)
from sage.structure.element_wrapper import ElementWrapper as ElementWrapper
from sage.structure.parent import ElementConstructorInput, Parent as Parent
from sage.structure.sage_object import SageObject
from sage.structure.unique_representation import (
    UniqueRepresentation as UniqueRepresentation,
)
from sage.symbolic.constants import (
    e as e,
    golden_ratio as golden_ratio,
    pi as pi,
)
from sage.symbolic.relation import solve as solve
from sage.symbolic.ring import (
    SR as SR,
    var as var,
)
from sage.tensor.modules.finite_rank_free_module import FiniteRankFreeModule

_Scalar = TypeVar("_Scalar", bound=RingElement)
_FieldScalar = TypeVar("_FieldScalar", bound=FieldElement)
_BasisKey = TypeVar("_BasisKey")

type SageGlobal = (
    Parent | Element | bool | Callable[..., Parent | Element | bool | None]
)

# ---------------------------------------------------------------------------
# Callable factory objects (typed variables -> highlighted in blue in VS Code)
# ---------------------------------------------------------------------------

class _Factory_GF:
    def __call__(
        self,
        q: int | Integer,
        name: str = "a",
        modulus: int | Polynomial | None = None,
        proof: bool = True,
        **kwds: FactoryArgument,
    ) -> _FiniteFieldType: ...

GF: _Factory_GF
FiniteField: _Factory_GF

class _Factory_IntegerModRing:
    def __call__(self, order: int | Integer = ...) -> IntegerModRing_generic: ...

IntegerModRing: _Factory_IntegerModRing
Integers: _Factory_IntegerModRing
Zmod: _Factory_IntegerModRing

class _Factory_IntegerRing:
    def __call__(self) -> IntegerRing_class: ...

IntegerRing: _Factory_IntegerRing

class _Factory_PolynomialRing:
    @overload
    def __call__(
        self, base_ring: Ring, n: int | Integer, names: str | list[str] | tuple[str, ...], *args: object, **kwds: object
    ) -> MPolynomialRing_base: ...
    @overload
    def __call__(
        self, base_ring: Ring, names: str, n: int | Integer, *args: object, **kwds: object
    ) -> MPolynomialRing_base: ...
    @overload
    def __call__(
        self, base_ring: Ring, names: list[str] | tuple[str, ...], *args: object, **kwds: object
    ) -> MPolynomialRing_base: ...
    @overload
    def __call__(
        self, base_ring: Ring, name1: str, name2: str, *names: str, **kwds: object
    ) -> MPolynomialRing_base: ...
    @overload
    def __call__(
        self, base_ring: Ring, *args: object, **kwds: object
    ) -> PolynomialRing_generic: ...

PolynomialRing: _Factory_PolynomialRing

class _Factory_LaurentPolynomialRing:
    def __call__(
        self, base_ring: Ring, *args: object, **kwds: object
    ) -> LaurentPolynomialRing_generic: ...

LaurentPolynomialRing: _Factory_LaurentPolynomialRing

class _Factory_RealField:
    def __call__(
        self, prec: int | Integer = ..., sci_not: int = ..., rnd: object = ...
    ) -> RealField_class: ...

RealField: _Factory_RealField

class _Factory_ComplexField:
    def __call__(
        self, prec: int = ..., names: str | None = ...
    ) -> ComplexField_class: ...

ComplexField: _Factory_ComplexField

class _Factory_NumberField:
    def __call__(
        self,
        polynomial: Polynomial | MPolynomial,
        name: str | None = ...,
        check: bool = ...,
        names: str | tuple[str, ...] | None = ...,
        embedding: Map | Morphism | None = ...,
        latex_name: str | None = ...,
        assume_disc_small: Polynomial | MPolynomial = ...,
        maximize_at_primes: Polynomial | MPolynomial | None = ...,
        structure: Polynomial | MPolynomial | None = ...,
        *,
        latex_names: Polynomial | MPolynomial | None = ...,
        **kwds: ElementConstructorInput,
    ) -> NumberField_generic: ...

NumberField: _Factory_NumberField

class _Factory_QuadraticField:
    def __call__(
        self,
        D: ElementConstructorInput,
        name: str | None = ...,
        check: bool = ...,
        embedding: Map | Morphism | None = ...,
        latex_name: str = ...,
        **args: ElementConstructorInput,
    ) -> NumberField_generic: ...

QuadraticField: _Factory_QuadraticField

class _Factory_Qp:
    def __call__(
        self,
        p: int | Integer,
        prec: Integer | int | None = None,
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
    ) -> Field: ...

Qp: _Factory_Qp

class _Factory_Zp:
    def __call__(
        self,
        p: int | Integer,
        prec: Integer | int | None = None,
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
    ) -> Ring: ...

Zp: _Factory_Zp

class _Factory_EllipticCurve:
    def __call__(self, *args: object, **kwds: object) -> EllipticCurve_finite_field: ...

EllipticCurve: _Factory_EllipticCurve

class _Factory_HyperellipticCurve:
    def __call__(
        self,
        f: object,
        h: int = ...,
        names: list[SageObject] = ...,
        check_squarefree: bool = ...,
        distinguished_point: object = ...,
    ) -> SageObject: ...

HyperellipticCurve: _Factory_HyperellipticCurve

class _Factory_FreeModule:
    @overload
    def __call__(
        self,
        base_ring: Parent[_Scalar],
        rank_or_basis_keys: ModuleRank,
        sparse: bool = ...,
        inner_product_matrix: MatrixData[_Scalar] | None = ...,
        *,
        with_basis: Literal["standard"] = ...,
        rank: None = ...,
        basis_keys: None = ...,
        **args: object,
    ) -> FreeModule_ambient[_Scalar]: ...
    @overload
    def __call__(
        self,
        base_ring: Parent[_Scalar],
        rank_or_basis_keys: Iterable[_BasisKey] | None = ...,
        sparse: bool = ...,
        inner_product_matrix: None = ...,
        *,
        with_basis: Literal["standard"] = ...,
        rank: None = ...,
        basis_keys: Iterable[_BasisKey] | None = ...,
        **args: object,
    ) -> CombinatorialFreeModule: ...
    @overload
    def __call__(
        self,
        base_ring: Parent[_Scalar],
        rank_or_basis_keys: ModuleRank | None = ...,
        sparse: bool = ...,
        inner_product_matrix: None = ...,
        *,
        with_basis: None,
        rank: ModuleRank | None = ...,
        basis_keys: None = ...,
        **args: object,
    ) -> FiniteRankFreeModule: ...

FreeModule: _Factory_FreeModule

class _Factory_VectorSpace:
    @overload
    def __call__(
        self,
        K: Parent[_FieldScalar],
        dimension_or_basis_keys: ModuleRank,
        sparse: bool = ...,
        inner_product_matrix: MatrixData[_FieldScalar] | None = ...,
        *,
        with_basis: Literal["standard"] = ...,
        dimension: None = ...,
        basis_keys: None = ...,
        **args: object,
    ) -> FreeModule_ambient_field[_FieldScalar]: ...
    @overload
    def __call__(
        self,
        K: Parent[_FieldScalar],
        dimension_or_basis_keys: Iterable[_BasisKey] | None = ...,
        sparse: bool = ...,
        inner_product_matrix: None = ...,
        *,
        with_basis: Literal["standard"] = ...,
        dimension: None = ...,
        basis_keys: Iterable[_BasisKey] | None = ...,
        **args: object,
    ) -> CombinatorialFreeModule: ...
    @overload
    def __call__(
        self,
        K: Parent[_FieldScalar],
        dimension_or_basis_keys: ModuleRank | None = ...,
        sparse: bool = ...,
        inner_product_matrix: None = ...,
        *,
        with_basis: None,
        dimension: ModuleRank | None = ...,
        basis_keys: None = ...,
        **args: object,
    ) -> FiniteRankFreeModule: ...

VectorSpace: _Factory_VectorSpace

class _Factory_PermutationGroup:
    def __call__(
        self,
        group_generators: Iterable[PermutationGroupGeneratorInput] | None = ...,
        *args: ElementConstructorInput,
        **kwds: ElementConstructorInput,
    ) -> PermutationGroup_generic: ...

PermutationGroup: _Factory_PermutationGroup

class _Factory_Ideal:
    def __call__(self, *args: object, **kwds: object) -> Ideal_generic: ...

Ideal: _Factory_Ideal

class _Factory_PowerSeriesRing:
    def __call__(
        self,
        base_ring: Ring,
        name: str | None = None,
        arg2: object = None,
        names: str | None = None,
        default_prec: int | None = None,
        sparse: bool = False,
        implementation: str | None = None,
    ) -> PowerSeriesRing_generic: ...

PowerSeriesRing: _Factory_PowerSeriesRing

class _Factory_PolynomialQuotientRing:
    def __call__(
        self, ring: Ring, polynomial: Polynomial, names: str | None = None
    ) -> PolynomialQuotientRing_generic: ...

PolynomialQuotientRing: _Factory_PolynomialQuotientRing

class _Factory_QuotientRing:
    def __call__(
        self,
        R: Ring,
        I: object,
        names: str | tuple[str, ...] | None = None,
        **kwds: object,
    ) -> QuotientRing_generic: ...

QuotientRing: _Factory_QuotientRing

class _Factory_FractionField:
    def __call__(self, R: object, names: str | None = None) -> FractionField_generic: ...

FractionField: _Factory_FractionField

class _Factory_ProjectiveSpace:
    def __call__(
        self, n: int, R: object = None, names: str | tuple[str, ...] | None = None
    ) -> ProjectiveSpace_abstract: ...

ProjectiveSpace: _Factory_ProjectiveSpace

class _Factory_AffineSpace:
    def __call__(
        self, n: int, R: object = None, names: str | tuple[str, ...] | None = None
    ) -> AffineSpace_generic: ...

AffineSpace: _Factory_AffineSpace

class _Factory_QuaternionAlgebra:
    def __call__(self, *args: object, **kwds: object) -> QuaternionAlgebra_abstract: ...

QuaternionAlgebra: _Factory_QuaternionAlgebra

class _Factory_AbelianGroup:
    def __call__(self, *args: object, **kwds: object) -> AbelianGroup_class: ...

AbelianGroup: _Factory_AbelianGroup

class _Factory_AdditiveAbelianGroup:
    def __call__(self, *args: object, **kwds: object) -> AdditiveAbelianGroup_class: ...

AdditiveAbelianGroup: _Factory_AdditiveAbelianGroup

# ---------------------------------------------------------------------------
# High-frequency arithmetic/modular helper functions (yellow in VS Code)
# ---------------------------------------------------------------------------

def mod(x: Element | int | Integer, m: int | Integer) -> IntegerMod_abstract: ...
def crt(
    a: int | Integer | Sequence[int | Integer],
    b: int | Integer | Sequence[int | Integer],
    m: int | Integer | None = None,
    n: int | Integer | None = None,
) -> Integer: ...
def CRT_list(
    values: Sequence[int | Integer], moduli: Sequence[int | Integer]
) -> Integer: ...
def xgcd(a: int | Integer, b: int | Integer) -> tuple[Integer, Integer, Integer]: ...
def inverse_mod(a: int | Integer, m: int | Integer) -> Integer: ...
def power_mod(a: int | Integer, n: int | Integer, m: int | Integer) -> Integer: ...
def is_pseudoprime(n: int | Integer, flag: int = 0) -> bool: ...
def is_square(
    n: int | Integer | Element, root: bool = False
) -> bool | tuple[bool, Integer]: ...
def prime_divisors(n: int | Integer) -> list[Integer]: ...
def prime_factors(n: int | Integer) -> list[Integer]: ...
def divisors(n: int | Integer) -> list[Integer]: ...

# ---------------------------------------------------------------------------
# Global singletons & constants
# ---------------------------------------------------------------------------

deprecationWarning: Callable[[int, str], None]
true: bool
false: bool
CC: ComplexField_class
RR: RealField_class
oo: PlusInfinity
i: Element
copying: Callable[[], None]
copyright: Callable[[], None]

def sage_globals() -> dict[str, SageGlobal]: ...
