from collections.abc import Callable, Iterable
from collections.abc import Sequence as _Sequence
from copy import copy as copy
from copy import deepcopy as deepcopy
from time import sleep as sleep
from typing import Literal, TypeVar, overload

from cypari2.pari_instance import Pari
from sage.algebras.free_algebra import FreeAlgebra as FreeAlgebra
from sage.algebras.quatalg.quaternion_algebra import QuaternionAlgebra_abstract
from sage.arith.functions import lcm as lcm
from sage.arith.misc import CRT as CRT
from sage.arith.misc import bernoulli as bernoulli
from sage.arith.misc import binomial as binomial
from sage.arith.misc import carmichael_lambda as carmichael_lambda
from sage.arith.misc import euler_phi as euler_phi
from sage.arith.misc import factor as factor
from sage.arith.misc import factorial as factorial
from sage.arith.misc import four_squares as four_squares
from sage.arith.misc import fundamental_discriminant as fundamental_discriminant
from sage.arith.misc import gcd as gcd
from sage.arith.misc import is_prime as is_prime
from sage.arith.misc import is_prime_power as is_prime_power
from sage.arith.misc import is_squarefree as is_squarefree
from sage.arith.misc import jacobi_symbol as jacobi_symbol
from sage.arith.misc import kronecker as kronecker
from sage.arith.misc import kronecker_symbol as kronecker_symbol
from sage.arith.misc import legendre_symbol as legendre_symbol
from sage.arith.misc import moebius as moebius
from sage.arith.misc import next_prime as next_prime
from sage.arith.misc import nth_prime as nth_prime
from sage.arith.misc import number_of_divisors as number_of_divisors
from sage.arith.misc import previous_prime as previous_prime
from sage.arith.misc import prime_range as prime_range
from sage.arith.misc import primes as primes
from sage.arith.misc import primes_first_n as primes_first_n
from sage.arith.misc import primitive_root as primitive_root
from sage.arith.misc import random_prime as random_prime
from sage.arith.misc import rational_reconstruction as rational_reconstruction
from sage.arith.misc import sigma as sigma
from sage.arith.misc import subfactorial as subfactorial
from sage.arith.misc import three_squares as three_squares
from sage.arith.misc import trial_division as trial_division
from sage.arith.misc import two_squares as two_squares
from sage.arith.srange import srange as srange
from sage.arith.srange import xsrange as xsrange
from sage.calculus.calculus import laplace as laplace
from sage.calculus.desolvers import desolve as desolve
from sage.calculus.functional import derivative as derivative
from sage.calculus.functional import diff as diff
from sage.calculus.functional import expand as expand
from sage.calculus.functional import integral as integral
from sage.calculus.functional import integrate as integrate
from sage.calculus.functional import limit as limit
from sage.calculus.functional import simplify as simplify
from sage.calculus.functional import taylor as taylor
from sage.calculus.var import function as function
from sage.calculus.var import var as var
from sage.categories.map import Map
from sage.categories.morphism import Morphism
from sage.coding.linear_code import LinearCode as LinearCode
from sage.combinat.all import CombinatorialObject as CombinatorialObject
from sage.combinat.all import Poset as Poset
from sage.combinat.all import Subsets as Subsets
from sage.combinat.combinat import fibonacci as fibonacci
from sage.combinat.combination import Combinations as Combinations
from sage.combinat.free_module import CombinatorialFreeModule
from sage.combinat.partition import Partition as Partition
from sage.combinat.partition import Partitions as Partitions
from sage.combinat.permutation import Permutation as Permutation
from sage.combinat.permutation import Permutations as Permutations
from sage.combinat.subset import uniq as uniq
from sage.combinat.tuple import Tuples as Tuples
from sage.functions.generalized import sgn as sgn
from sage.functions.generalized import sign as sign
from sage.functions.hyperbolic import cosh as cosh
from sage.functions.hyperbolic import sinh as sinh
from sage.functions.hyperbolic import tanh as tanh
from sage.functions.log import exp as exp
from sage.functions.log import ln as ln
from sage.functions.other import ceil as ceil
from sage.functions.other import conjugate as conjugate
from sage.functions.other import floor as floor
from sage.functions.other import imag_part as imag_part
from sage.functions.other import real_part as real_part
from sage.functions.other import sqrt as sqrt
from sage.functions.prime_pi import prime_pi as prime_pi
from sage.functions.trig import acos as acos
from sage.functions.trig import asin as asin
from sage.functions.trig import atan as atan
from sage.functions.trig import cos as cos
from sage.functions.trig import sin as sin
from sage.functions.trig import tan as tan
from sage.geometry.polyhedron.constructor import Polyhedron as Polyhedron
from sage.graphs.digraph import DiGraph as DiGraph
from sage.graphs.digraph_generators import digraphs as digraphs
from sage.graphs.graph import Graph as Graph
from sage.graphs.graph_generators import graphs as graphs
from sage.groups.abelian_gps.abelian_group import AbelianGroup_class
from sage.groups.additive_abelian.additive_abelian_group import (
    AdditiveAbelianGroup_class,
)
from sage.groups.free_group import FreeGroup as FreeGroup
from sage.groups.generic import discrete_log as discrete_log
from sage.groups.generic import discrete_log_lambda as discrete_log_lambda
from sage.groups.generic import discrete_log_rho as discrete_log_rho
from sage.groups.generic import order_from_multiple as order_from_multiple
from sage.groups.matrix_gps.finitely_generated import MatrixGroup as MatrixGroup
from sage.groups.matrix_gps.linear import GL as GL
from sage.groups.matrix_gps.linear import SL as SL
from sage.groups.matrix_gps.orthogonal import SO as SO
from sage.groups.matrix_gps.symplectic import Sp as Sp
from sage.groups.perm_gps.permgroup import (
    PermutationGroup_generic,
    PermutationGroupGeneratorInput,
)
from sage.groups.perm_gps.permgroup_named import AlternatingGroup as AlternatingGroup
from sage.groups.perm_gps.permgroup_named import (
    CyclicPermutationGroup as CyclicPermutationGroup,
)
from sage.groups.perm_gps.permgroup_named import DihedralGroup as DihedralGroup
from sage.groups.perm_gps.permgroup_named import SymmetricGroup as SymmetricGroup
# from sage.interfaces.ecm import ecm as ecm
from sage.interfaces.gap import gap as gap
from sage.interfaces.gp import gp as gp
from sage.interfaces.maxima import maxima as maxima
from sage.interfaces.singular import singular as singular
from sage.libs.gap.libgap import libgap as libgap
from sage.matrix.constructor import Matrix as Matrix
from sage.matrix.constructor import block_diagonal_matrix as block_diagonal_matrix
from sage.matrix.constructor import block_matrix as block_matrix
from sage.matrix.constructor import column_matrix as column_matrix
from sage.matrix.constructor import companion_matrix as companion_matrix
from sage.matrix.constructor import diagonal_matrix as diagonal_matrix
from sage.matrix.constructor import elementary_matrix as elementary_matrix
from sage.matrix.constructor import identity_matrix as identity_matrix
from sage.matrix.constructor import jordan_block as jordan_block
from sage.matrix.constructor import matrix as matrix
from sage.matrix.constructor import ones_matrix as ones_matrix
from sage.matrix.constructor import random_matrix as random_matrix
from sage.matrix.constructor import zero_matrix as zero_matrix
from sage.matrix.matrix_space import MatrixSpace as MatrixSpace
from sage.misc.banner import version as version
from sage.misc.cachefunc import cached_function as cached_function
from sage.misc.cachefunc import cached_method as cached_method
from sage.misc.flatten import flatten as flatten
from sage.misc.functional import N as N
from sage.misc.functional import charpoly as charpoly
from sage.misc.functional import denominator as denominator
from sage.misc.functional import det as det
from sage.misc.functional import is_even as is_even
from sage.misc.functional import is_odd as is_odd
from sage.misc.functional import isqrt as isqrt
from sage.misc.functional import log as log
from sage.misc.functional import minpoly as minpoly
from sage.misc.functional import multiplicative_order as multiplicative_order
from sage.misc.functional import n as n
from sage.misc.functional import norm as norm
from sage.misc.functional import numerator as numerator
from sage.misc.functional import numerical_approx as numerical_approx
from sage.misc.functional import order as order
from sage.misc.functional import rank as rank
from sage.misc.latex import latex as latex
from sage.misc.lazy_attribute import lazy_attribute as lazy_attribute
from sage.misc.lazy_attribute import lazy_class_attribute as lazy_class_attribute
from sage.misc.misc_c import prod as prod
from sage.misc.persist import dumps as dumps
from sage.misc.persist import load as load
from sage.misc.persist import loads as loads
from sage.misc.persist import save as save
from sage.misc.prandom import choice as choice
from sage.misc.prandom import randint as randint
from sage.misc.prandom import randrange as randrange
from sage.misc.prandom import shuffle as shuffle
from sage.misc.randstate import set_random_seed as set_random_seed
from sage.misc.superseded import deprecation as deprecation
from sage.misc.unknown import Unknown as Unknown
from sage.modules.free_module import (
    FreeModule_ambient,
    FreeModule_ambient_field,
    MatrixData,
    ModuleRank,
)
from sage.modules.free_module import span as span
from sage.modules.free_module_element import random_vector as random_vector
from sage.modules.free_module_element import vector as vector
from sage.modules.free_module_element import zero_vector as zero_vector
from sage.numerical.mip import MixedIntegerLinearProgram as MixedIntegerLinearProgram
from sage.numerical.optimize import find_root as find_root
from sage.parallel.decorate import parallel as parallel
from sage.plot.contour_plot import implicit_plot as implicit_plot
from sage.plot.line import line as line
from sage.plot.plot import graphics_array as graphics_array
from sage.plot.plot import list_plot as list_plot
from sage.plot.plot import parametric_plot as parametric_plot
from sage.plot.plot import plot as plot
from sage.plot.plot3d.plot3d import plot3d as plot3d
from sage.plot.point import point as point
from sage.plot.text import text as text
from sage.repl.rich_output.pretty_print import show as show
from sage.rings.all import AA as AA
from sage.rings.all import NN as NN
from sage.rings.all import QQ as QQ
from sage.rings.all import ZZ as ZZ
from sage.rings.all import AlgebraicField as AlgebraicField
from sage.rings.all import AlgebraicNumber as AlgebraicNumber
from sage.rings.all import AlgebraicReal as AlgebraicReal
from sage.rings.all import AlgebraicRealField as AlgebraicRealField
from sage.rings.all import Integer as Integer
from sage.rings.all import NonNegativeIntegerSemiring as NonNegativeIntegerSemiring
from sage.rings.all import QQbar as QQbar
from sage.rings.all import Rational as Rational
from sage.rings.all import RationalField as RationalField
from sage.rings.all import ideal as ideal
from sage.rings.complex_arb import CBF as CBF
from sage.rings.complex_double import CDF as CDF
from sage.rings.complex_double import ComplexDoubleField as ComplexDoubleField
from sage.rings.complex_interval_field import ComplexIntervalField_class
from sage.rings.complex_mpfr import ComplexField_class
from sage.rings.complex_mpfr import ComplexNumber as ComplexNumber
from sage.rings.continued_fraction import (
    continued_fraction as continued_fraction,
)
from sage.rings.finite_rings.element_base import FinitePolyExtElement, FiniteRingElement
from sage.rings.finite_rings.finite_field_base import FiniteField as _FiniteFieldType
from sage.rings.finite_rings.integer_mod import IntegerMod_abstract
from sage.rings.finite_rings.integer_mod import Mod as Mod
from sage.rings.finite_rings.integer_mod_ring import IntegerModRing_generic
from sage.rings.fraction_field import FractionField_generic
from sage.rings.function_field.constructor import FunctionField as FunctionField
from sage.rings.ideal import Ideal_generic
from sage.rings.imaginary_unit import I as I
from sage.rings.infinity import Infinity as Infinity
from sage.rings.infinity import PlusInfinity
from sage.rings.infinity import infinity as infinity
from sage.rings.integer import Int
from sage.rings.integer_ring import IntegerRing_class
from sage.rings.integer_ring import crt_basis as crt_basis
from sage.rings.number_field.number_field import CyclotomicField as CyclotomicField
from sage.rings.number_field.number_field import (
    NumberField_generic,
    NumberField_quadratic,
)
from sage.rings.number_field.number_field_element import NumberFieldElement
from sage.rings.number_field.number_field_element_quadratic import (
    NumberFieldElement_quadratic,
)
from sage.rings.number_field.number_field_ideal import NumberFieldIdeal
from sage.rings.padics.generic_nodes import pAdicFieldGeneric, pAdicRingGeneric
from sage.rings.polynomial.laurent_polynomial_ring_base import (
    LaurentPolynomialRing_generic,
)
from sage.rings.polynomial.multi_polynomial import MPolynomial
from sage.rings.polynomial.multi_polynomial_ideal import MPolynomialIdeal
from sage.rings.polynomial.multi_polynomial_ring_base import MPolynomialRing_base
from sage.rings.polynomial.polynomial_element import Polynomial
from sage.rings.polynomial.polynomial_integer_dense_flint import (
    Polynomial_integer_dense_flint,
)
from sage.rings.polynomial.polynomial_quotient_ring import (
    PolynomialQuotientRing_generic,
)
from sage.rings.polynomial.polynomial_rational_flint import Polynomial_rational_flint
from sage.rings.polynomial.polynomial_ring import PolynomialRing_generic
from sage.rings.polynomial.polynomial_ring import polygen as polygen
from sage.rings.polynomial.polynomial_ring import polygens as polygens
from sage.rings.polynomial.polynomial_ring_constructor import (
    BooleanPolynomialRing_constructor as _BooleanPolynomialRing,
)
from sage.rings.power_series_ring import PowerSeriesRing_generic
from sage.rings.quotient_ring import QuotientRing_generic
from sage.rings.real_arb import RBF as RBF
from sage.rings.real_arb import RealBallField as RealBallField
from sage.rings.real_double import RDF as RDF
from sage.rings.real_double import RealDoubleField as RealDoubleField
from sage.rings.real_lazy import CLF as CLF
from sage.rings.real_lazy import RLF as RLF
from sage.rings.real_mpfi import RealIntervalField as RealIntervalField
from sage.rings.real_mpfr import RealField_class
from sage.rings.real_mpfr import RealNumber as RealNumber
from sage.rings.ring import Field, Ring
from sage.schemes.affine.affine_space import AffineSpace_generic
from sage.schemes.curves.constructor import Curve as Curve
from sage.schemes.elliptic_curves.constructor import (
    EllipticCurve_from_cubic as EllipticCurve_from_cubic,
)
from sage.schemes.elliptic_curves.constructor import (
    EllipticCurve_from_j as EllipticCurve_from_j,
)
from sage.schemes.elliptic_curves.ell_field import EllipticCurve_field
from sage.schemes.elliptic_curves.ell_finite_field import EllipticCurve_finite_field
from sage.schemes.elliptic_curves.ell_generic import EllipticCurve_generic
from sage.schemes.elliptic_curves.ell_number_field import EllipticCurve_number_field
from sage.schemes.elliptic_curves.ell_padic_field import EllipticCurve_padic_field
from sage.schemes.elliptic_curves.ell_rational_field import EllipticCurve_rational_field
from sage.schemes.projective.projective_space import ProjectiveSpace_abstract
from sage.sets.all import DisjointSet as DisjointSet
from sage.sets.all import Family as Family
from sage.sets.all import Set as Set
from sage.sets.primes import Primes as Primes
from sage.structure.element import (
    Element,
    FieldElement,
    RingElement,
)
from sage.structure.element_wrapper import ElementWrapper as ElementWrapper
from sage.structure.factory import FactoryArgument
from sage.structure.parent import ElementConstructorInput
from sage.structure.parent import Parent as Parent
from sage.structure.sage_object import SageObject
from sage.structure.sequence import Sequence as Sequence
from sage.structure.unique_representation import (
    UniqueRepresentation as UniqueRepresentation,
)
from sage.symbolic.assumptions import assume as assume
from sage.symbolic.assumptions import forget as forget
from sage.symbolic.constants import e as e
from sage.symbolic.constants import golden_ratio as golden_ratio
from sage.symbolic.constants import pi as pi
from sage.symbolic.relation import solve as solve
from sage.symbolic.relation import solve_mod as solve_mod
from sage.symbolic.ring import (
    SR as SR,
)
from sage.tensor.modules.finite_rank_free_module import FiniteRankFreeModule

_Scalar = TypeVar("_Scalar", bound=RingElement)
_FieldScalar = TypeVar("_FieldScalar", bound=FieldElement)
_BasisKey = TypeVar("_BasisKey")

type _SageGlobal = (
    Parent | Element | bool | Callable[..., Parent | Element | bool | None]
)

# ---------------------------------------------------------------------------
# Callable factory objects (typed variables -> highlighted in blue in VS Code)
# ---------------------------------------------------------------------------

class _Factory_GF:
    @overload
    def __call__(
        self,
        q: Int,
        name: str,
        modulus: Int | str | Polynomial | None = None,
        proof: bool = True,
        **kwds: FactoryArgument,
    ) -> _FiniteFieldType[FinitePolyExtElement]: ...
    @overload
    def __call__(
        self,
        q: Int,
        *,
        modulus: Polynomial,
        proof: bool = True,
        **kwds: FactoryArgument,
    ) -> _FiniteFieldType[FinitePolyExtElement]: ...
    @overload
    def __call__(
        self,
        q: Int,
        name: str = "a",
        modulus: Int | str | Polynomial | None = None,
        proof: bool = True,
        **kwds: FactoryArgument,
    ) -> _FiniteFieldType[FiniteRingElement]: ...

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
        self, base_ring: Ring, names: str, n: Int, *args: object, **kwds: object
    ) -> MPolynomialRing_base: ...
    @overload
    def __call__(
        self, base_ring: Ring, n: Int, names: str | list[str] | tuple[str, ...], *args: object, **kwds: object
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
        self,
        base_ring: IntegerRing_class,
        name: str,
        *,
        sparse: bool = ...,
        order: str = ...,
        implementation: str | None = ...,
    ) -> PolynomialRing_generic[Polynomial_integer_dense_flint]: ...
    @overload
    def __call__(
        self,
        base_ring: IntegerRing_class,
        *,
        names: str = ...,
        sparse: bool = ...,
        order: str = ...,
        implementation: str | None = ...,
    ) -> PolynomialRing_generic[Polynomial_integer_dense_flint]: ...
    @overload
    def __call__(
        self,
        base_ring: RationalField,
        name: str,
        *,
        sparse: bool = ...,
        order: str = ...,
        implementation: str | None = ...,
    ) -> PolynomialRing_generic[Polynomial_rational_flint]: ...
    @overload
    def __call__(
        self,
        base_ring: RationalField,
        *,
        names: str = ...,
        sparse: bool = ...,
        order: str = ...,
        implementation: str | None = ...,
    ) -> PolynomialRing_generic[Polynomial_rational_flint]: ...
    @overload
    def __call__(
        self,
        base_ring: Ring,
        name: str,
        *,
        sparse: bool = ...,
        order: str = ...,
        implementation: str | None = ...,
    ) -> PolynomialRing_generic: ...
    @overload
    def __call__(
        self,
        base_ring: Ring,
        *,
        names: str = ...,
        sparse: bool = ...,
        order: str = ...,
        implementation: str | None = ...,
    ) -> PolynomialRing_generic: ...
    @overload
    def __call__(
        self, base_ring: Ring, *args: object, **kwds: object
    ) -> PolynomialRing_generic | MPolynomialRing_base: ...

PolynomialRing: _Factory_PolynomialRing

class _Factory_LaurentPolynomialRing:
    def __call__(
        self, base_ring: Ring, *args: object, **kwds: object
    ) -> LaurentPolynomialRing_generic: ...

LaurentPolynomialRing: _Factory_LaurentPolynomialRing

class _Factory_RealField:
    def __call__(
        self, prec: Int = ..., sci_not: Int = ..., rnd: object = ...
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
        embedding: Map | Morphism | Element | complex | None = ...,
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
        embedding: Map | Morphism | Element | bool | complex = ...,
        latex_name: str = ...,
        **args: ElementConstructorInput,
    ) -> NumberField_quadratic: ...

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
        print_pos: Int | None = None,
        print_sep: str | None = None,
        print_alphabet: tuple[str, ...] | None = None,
        print_max_terms: Int | None = None,
        show_prec: bool | str | None = None,
        check: bool = True,
        label: str | None = None,
    ) -> pAdicFieldGeneric: ...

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
        print_pos: Int | None = None,
        print_sep: str | None = None,
        print_alphabet: tuple[str, ...] | None = None,
        print_max_terms: Int | None = None,
        show_prec: bool | str | None = None,
        check: bool = True,
        label: str | None = None,
    ) -> pAdicRingGeneric: ...

Zp: _Factory_Zp

class _Factory_EllipticCurve:
    @overload
    def __call__(
        self, K: _FiniteFieldType, *args: object, **kwds: object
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
        self, data: _Sequence[FiniteRingElement], *args: object, **kwds: object
    ) -> EllipticCurve_finite_field: ...
    @overload
    def __call__(
        self, data: _Sequence[Int | Rational], *args: object, **kwds: object
    ) -> EllipticCurve_rational_field: ...
    @overload
    def __call__(
        self, *args: object, **kwds: object
    ) -> EllipticCurve_generic: ...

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
        rank_or_basis_keys: None = ...,
        sparse: bool = ...,
        inner_product_matrix: MatrixData[_Scalar] | None = ...,
        *,
        with_basis: Literal["standard"] = ...,
        rank: ModuleRank,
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
        dimension_or_basis_keys: None = ...,
        sparse: bool = ...,
        inner_product_matrix: MatrixData[_FieldScalar] | None = ...,
        *,
        with_basis: Literal["standard"] = ...,
        dimension: ModuleRank,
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
    @overload
    def __call__(
        self, gens: _Sequence[MPolynomial], *, coerce: bool = ...
    ) -> MPolynomialIdeal: ...
    @overload
    def __call__(
        self, f: MPolynomial, *more: MPolynomial, coerce: bool = ...
    ) -> MPolynomialIdeal: ...
    @overload
    def __call__(
        self, gens: _Sequence[NumberFieldElement], *, coerce: bool = ...
    ) -> NumberFieldIdeal: ...
    @overload
    def __call__(
        self, a: NumberFieldElement, *more: NumberFieldElement, coerce: bool = ...
    ) -> NumberFieldIdeal: ...
    @overload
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
        self, n: Int, R: object = None, names: str | tuple[str, ...] | None = None
    ) -> ProjectiveSpace_abstract: ...

ProjectiveSpace: _Factory_ProjectiveSpace

class _Factory_AffineSpace:
    def __call__(
        self, n: Int, R: object = None, names: str | tuple[str, ...] | None = None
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
@overload
def CRT_list(
    values: _Sequence[Int], moduli: _Sequence[Int] | None = None
) -> Integer: ...
@overload
def CRT_list(
    values: _Sequence[Int | Element], moduli: _Sequence[Int | Element] | None = None
) -> Element: ...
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
def is_square(n: Int, root: Literal[True]) -> tuple[bool, Integer | None]: ...
@overload
def is_square(n: Int | Element, root: Literal[True]) -> tuple[bool, Element | None]: ...
@overload
def is_square(n: Int | Element, root: bool) -> bool | tuple[bool, Element | None]: ...
def prime_divisors(n: Int) -> list[Integer]: ...
def prime_factors(n: Int) -> list[Integer]: ...
def divisors(n: Int) -> list[Integer]: ...

# ---------------------------------------------------------------------------
# Global singletons & constants
# ---------------------------------------------------------------------------

true: bool
false: bool
CC: ComplexField_class
RR: RealField_class
RIF: RealIntervalField
CIF: ComplexIntervalField_class
pari: Pari
codes: object
oo: PlusInfinity
i: NumberFieldElement_quadratic
copying: Callable[[], None]
copyright: Callable[[], None]

def sage_globals() -> dict[str, _SageGlobal]: ...
