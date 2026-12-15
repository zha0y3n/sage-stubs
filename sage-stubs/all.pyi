from collections.abc import Callable, Iterable, Sequence as _Sequence
from copy import copy as copy
from copy import deepcopy as deepcopy
from time import sleep as sleep
from typing import Literal, TypeVar, overload

from cypari2.pari_instance import Pari
from sage.algebras.free_algebra import FreeAlgebra as FreeAlgebra
from sage.algebras.quatalg.quaternion_algebra import QuaternionAlgebra_abstract
from sage.groups.abelian_gps.abelian_group import AbelianGroup_class
from sage.groups.additive_abelian.additive_abelian_group import AdditiveAbelianGroup_class
from sage.rings.fraction_field import FractionField_generic
from sage.rings.function_field.constructor import FunctionField as FunctionField
from sage.rings.ideal import Ideal_generic
from sage.rings.number_field.number_field import CyclotomicField as CyclotomicField
from sage.rings.polynomial.polynomial_quotient_ring import PolynomialQuotientRing_generic
from sage.rings.power_series_ring import PowerSeriesRing_generic
from sage.rings.quotient_ring import QuotientRing_generic
from sage.schemes.curves.constructor import Curve as Curve
from sage.schemes.affine.affine_space import AffineSpace_generic
from sage.schemes.projective.projective_space import ProjectiveSpace_abstract
from sage.arith.functions import lcm as lcm
from sage.arith.misc import (
    bernoulli as bernoulli,
    binomial as binomial,
    carmichael_lambda as carmichael_lambda,
    CRT as CRT,
    euler_phi as euler_phi,
    factor as factor,
    factorial as factorial,
    four_squares as four_squares,
    fundamental_discriminant as fundamental_discriminant,
    gcd as gcd,
    is_prime as is_prime,
    is_prime_power as is_prime_power,
    is_squarefree as is_squarefree,
    jacobi_symbol as jacobi_symbol,
    kronecker as kronecker,
    kronecker_symbol as kronecker_symbol,
    legendre_symbol as legendre_symbol,
    moebius as moebius,
    next_prime as next_prime,
    nth_prime as nth_prime,
    number_of_divisors as number_of_divisors,
    previous_prime as previous_prime,
    prime_range as prime_range,
    primes as primes,
    primes_first_n as primes_first_n,
    primitive_root as primitive_root,
    random_prime as random_prime,
    rational_reconstruction as rational_reconstruction,
    sigma as sigma,
    subfactorial as subfactorial,
    three_squares as three_squares,
    trial_division as trial_division,
    two_squares as two_squares,
)
from sage.arith.srange import (
    srange as srange,
    xsrange as xsrange,
)
from sage.calculus.calculus import laplace as laplace
from sage.calculus.desolvers import desolve as desolve
from sage.calculus.functional import (
    derivative as derivative,
    diff as diff,
    expand as expand,
    integral as integral,
    integrate as integrate,
    limit as limit,
    simplify as simplify,
    taylor as taylor,
)
from sage.calculus.var import function as function, var as var
from sage.categories.map import Map
from sage.categories.morphism import Morphism
from sage.coding.linear_code import LinearCode as LinearCode
from sage.combinat.all import (
    CombinatorialObject as CombinatorialObject,
    Poset as Poset,
    Subsets as Subsets,
)
from sage.combinat.combinat import fibonacci as fibonacci
from sage.combinat.combination import Combinations as Combinations
from sage.combinat.free_module import CombinatorialFreeModule
from sage.combinat.partition import (
    Partition as Partition,
    Partitions as Partitions,
)
from sage.combinat.permutation import (
    Permutation as Permutation,
    Permutations as Permutations,
)
from sage.combinat.subset import uniq as uniq
from sage.combinat.tuple import Tuples as Tuples
from sage.functions.generalized import sgn as sgn, sign as sign
from sage.functions.hyperbolic import (
    cosh as cosh,
    sinh as sinh,
    tanh as tanh,
)
from sage.functions.log import exp as exp
from sage.functions.log import ln as ln
from sage.functions.other import (
    ceil as ceil,
    conjugate as conjugate,
    floor as floor,
    imag_part as imag_part,
    real_part as real_part,
    sqrt as sqrt,
)
from sage.functions.prime_pi import prime_pi as prime_pi
from sage.functions.trig import (
    acos as acos,
    asin as asin,
    atan as atan,
    cos as cos,
    sin as sin,
    tan as tan,
)
from sage.geometry.polyhedron.constructor import Polyhedron as Polyhedron
from sage.graphs.digraph import DiGraph as DiGraph
from sage.graphs.digraph_generators import digraphs as digraphs
from sage.graphs.graph import Graph as Graph
from sage.graphs.graph_generators import graphs as graphs
from sage.groups.free_group import FreeGroup as FreeGroup
from sage.groups.generic import (
    discrete_log as discrete_log,
    discrete_log_lambda as discrete_log_lambda,
    discrete_log_rho as discrete_log_rho,
    order_from_multiple as order_from_multiple,
)
from sage.groups.matrix_gps.finitely_generated import MatrixGroup as MatrixGroup
from sage.groups.matrix_gps.linear import GL as GL, SL as SL
from sage.groups.matrix_gps.orthogonal import SO as SO
from sage.groups.matrix_gps.symplectic import Sp as Sp
from sage.interfaces.ecm import ecm as ecm
from sage.interfaces.gap import gap as gap
from sage.interfaces.gp import gp as gp
from sage.interfaces.maxima import maxima as maxima
from sage.interfaces.singular import singular as singular
from sage.libs.gap.libgap import libgap as libgap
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
    Matrix as Matrix,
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
from sage.misc.banner import version as version
from sage.misc.cachefunc import (
    cached_function as cached_function,
    cached_method as cached_method,
)
from sage.misc.flatten import flatten as flatten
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
from sage.misc.latex import latex as latex
from sage.misc.misc_c import prod as prod
from sage.misc.persist import (
    dumps as dumps,
    load as load,
    loads as loads,
    save as save,
)
from sage.misc.prandom import (
    choice as choice,
    randint as randint,
    randrange as randrange,
    shuffle as shuffle,
)
from sage.misc.randstate import set_random_seed as set_random_seed
from sage.misc.unknown import Unknown as Unknown
from sage.numerical.mip import MixedIntegerLinearProgram as MixedIntegerLinearProgram
from sage.numerical.optimize import find_root as find_root
from sage.parallel.decorate import parallel as parallel
from sage.plot.contour_plot import implicit_plot as implicit_plot
from sage.plot.line import line as line
from sage.plot.plot import (
    graphics_array as graphics_array,
    list_plot as list_plot,
    parametric_plot as parametric_plot,
    plot as plot,
)
from sage.plot.plot3d.plot3d import plot3d as plot3d
from sage.plot.point import point as point
from sage.plot.text import text as text
from sage.repl.rich_output.pretty_print import show as show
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
    NonNegativeIntegerSemiring as NonNegativeIntegerSemiring,
    QQbar as QQbar,
    Rational as Rational,
    RationalField as RationalField,
    ideal as ideal,
)
from sage.rings.complex_arb import CBF as CBF
from sage.rings.complex_double import (
    CDF as CDF,
    ComplexDoubleField as ComplexDoubleField,
)
from sage.rings.complex_interval_field import ComplexIntervalField_class
from sage.rings.complex_mpfr import ComplexField_class, ComplexNumber as ComplexNumber
from sage.rings.continued_fraction import (
    continued_fraction as continued_fraction,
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
    PlusInfinity,
    infinity as infinity,
)
from sage.rings.integer import Int
from sage.rings.integer_ring import IntegerRing_class, crt_basis as crt_basis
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
from sage.rings.polynomial.polynomial_ring_constructor import (
    BooleanPolynomialRing_constructor as _BooleanPolynomialRing,
)
from sage.rings.real_arb import (
    RBF as RBF,
    RealBallField as RealBallField,
)
from sage.rings.real_double import (
    RDF as RDF,
    RealDoubleField as RealDoubleField,
)
from sage.rings.real_lazy import CLF as CLF, RLF as RLF
from sage.rings.real_mpfi import RealIntervalField as RealIntervalField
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
    Set as Set,
)
from sage.sets.primes import Primes as Primes
from sage.structure.element import (
    Element,
    FieldElement,
    RingElement,
)
from sage.structure.element_wrapper import ElementWrapper as ElementWrapper
from sage.structure.parent import ElementConstructorInput, Parent as Parent
from sage.structure.sage_object import SageObject
from sage.structure.sequence import Sequence as Sequence
from sage.structure.unique_representation import (
    UniqueRepresentation as UniqueRepresentation,
)
from sage.symbolic.assumptions import assume as assume, forget as forget
from sage.symbolic.relation import solve_mod as solve_mod
from sage.symbolic.constants import (
    e as e,
    golden_ratio as golden_ratio,
    pi as pi,
)
from sage.symbolic.relation import solve as solve
from sage.symbolic.ring import (
    SR as SR,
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
        q: Int,
        name: str = "a",
        modulus: int | str | Polynomial | None = None,
        proof: bool = True,
        **kwds: FactoryArgument,
    ) -> _FiniteFieldType: ...

GF: _Factory_GF
FiniteField: _Factory_GF

class _Factory_IntegerModRing:
    def __call__(self, order: Int = ...) -> IntegerModRing_generic: ...

IntegerModRing: _Factory_IntegerModRing
Integers: _Factory_IntegerModRing
Zmod: _Factory_IntegerModRing

class _Factory_IntegerRing:
    def __call__(self) -> IntegerRing_class: ...

IntegerRing: _Factory_IntegerRing

class _Factory_PolynomialRing:
    @overload
    def __call__(
        self, base_ring: Ring, n: Int, names: str | list[str] | tuple[str, ...], *args: object, **kwds: object
    ) -> MPolynomialRing_base: ...
    @overload
    def __call__(
        self, base_ring: Ring, names: str, n: Int, *args: object, **kwds: object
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
        self, prec: Int = ..., sci_not: int = ..., rnd: object = ...
    ) -> RealField_class: ...

RealField: _Factory_RealField

class _Factory_ComplexField:
    def __call__(
        self, prec: Int = ..., names: str | None = ...
    ) -> ComplexField_class: ...

ComplexField: _Factory_ComplexField

class _Factory_NumberField:
    def __call__(
        self,
        polynomial: Polynomial | MPolynomial,
        name: str | None = ...,
        check: bool = ...,
        names: str | tuple[str, ...] | None = ...,
        embedding: Map | Morphism | Element | float | complex | None = ...,
        latex_name: str | None = ...,
        assume_disc_small: bool = ...,
        maximize_at_primes: object = ...,
        structure: object = ...,
        *,
        latex_names: str | tuple[str, ...] | None = ...,
        **kwds: ElementConstructorInput,
    ) -> NumberField_generic: ...

NumberField: _Factory_NumberField

class _Factory_QuadraticField:
    def __call__(
        self,
        D: ElementConstructorInput,
        name: str | None = ...,
        check: bool = ...,
        embedding: Map | Morphism | Element | bool | float | complex = ...,
        latex_name: str = ...,
        **args: ElementConstructorInput,
    ) -> NumberField_generic: ...

QuadraticField: _Factory_QuadraticField

class _Factory_Qp:
    def __call__(
        self,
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
    ) -> Field: ...

Qp: _Factory_Qp

class _Factory_Zp:
    def __call__(
        self,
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
    ) -> Ring: ...

Zp: _Factory_Zp

class _Factory_EllipticCurve:
    def __call__(self, *args: object, **kwds: object) -> EllipticCurve_finite_field: ...

EllipticCurve: _Factory_EllipticCurve

class _Factory_HyperellipticCurve:
    def __call__(
        self,
        f: object,
        h: object = ...,
        names: str | _Sequence[str] = ...,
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
        gens: Iterable[PermutationGroupGeneratorInput] | None = ...,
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
        sparse: bool = False,
        default_prec: Int | None = None,
        order: str = "negdeglex",
        num_gens: Int | None = None,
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

BooleanPolynomialRing = _BooleanPolynomialRing

def mod(n: Element | Int, m: Int, parent: Parent | None = None) -> IntegerMod_abstract: ...
@overload
def crt(
    a: Int | _Sequence[Int],
    b: Int | _Sequence[Int],
    m: Int | None = None,
    n: Int | None = None,
) -> Integer: ...
@overload
def crt(
    a: Element | _Sequence[Element],
    b: Element | _Sequence[Element],
    m: Element | None = None,
    n: Element | None = None,
) -> Element: ...
def CRT_list(
    values: _Sequence[Int | Element], moduli: _Sequence[Int | Element] | None = None
) -> Integer: ...
@overload
def xgcd(a: Int, b: Int | None = None) -> tuple[Integer, Integer, Integer]: ...
@overload
def xgcd(a: Element, b: Element | None = None) -> tuple[Element, Element, Element]: ...
def inverse_mod(a: Int, m: Int) -> Integer: ...
def power_mod(a: Int, n: Int, m: Int) -> Integer: ...
def is_pseudoprime(n: Int) -> bool: ...
@overload
def is_square(n: Int | Element, root: Literal[False] = False) -> bool: ...
@overload
def is_square(n: Int | Element, root: Literal[True]) -> tuple[bool, Integer]: ...
@overload
def is_square(n: Int | Element, root: bool) -> bool | tuple[bool, Integer]: ...
def prime_divisors(n: Int) -> list[Integer]: ...
def prime_factors(n: Int) -> list[Integer]: ...
def divisors(n: Int) -> list[Integer]: ...

# ---------------------------------------------------------------------------
# Global singletons & constants
# ---------------------------------------------------------------------------

deprecationWarning: Callable[[int, str], None]
true: bool
false: bool
CC: ComplexField_class
RR: RealField_class
RIF: RealIntervalField
CIF: ComplexIntervalField_class
pari: Pari
codes: object
oo: PlusInfinity
i: Element
copying: Callable[[], None]
copyright: Callable[[], None]

def sage_globals() -> dict[str, SageGlobal]: ...
