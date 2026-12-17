"""High-frequency SageMath UX typing regression tests."""

from typing import assert_type

from sage.all import (
    CC,
    CDF,
    CRT,
    GF,
    GL,
    QQ,
    RDF,
    RR,
    SL,
    ZZ,
    AbelianGroup,
    BooleanPolynomialRing,
    CyclotomicField,
    EllipticCurve,
    EllipticCurve_from_j,
    FractionField,
    Ideal,
    Matrix,
    NumberField,
    PolynomialQuotientRing,
    PolynomialRing,
    PowerSeriesRing,
    Qp,
    QuotientRing,
    Zmod,
    Zp,
    expand,
    matrix,
    plot,
    simplify,
    solve_mod,
    var,
)
from sage.matrix.matrix_complex_double_dense import Matrix_complex_double_dense
from sage.matrix.matrix_integer_dense import Matrix_integer_dense
from sage.matrix.matrix_polynomial_dense import Matrix_polynomial_dense
from sage.matrix.matrix_rational_dense import Matrix_rational_dense
from sage.matrix.matrix_real_double_dense import Matrix_real_double_dense
from sage.rings.complex_mpfr import ComplexNumber
from sage.rings.finite_rings.element_base import FinitePolyExtElement, FiniteRingElement
from sage.rings.finite_rings.integer_mod import IntegerMod_abstract
from sage.rings.integer import Integer
from sage.rings.number_field.number_field_element import NumberFieldElement
from sage.rings.padics.generic_nodes import pAdicFieldGeneric, pAdicRingGeneric
from sage.rings.padics.padic_generic_element import pAdicGenericElement
from sage.rings.polynomial.multi_polynomial import MPolynomial
from sage.rings.polynomial.multi_polynomial_ideal import MPolynomialIdeal
from sage.rings.polynomial.multi_polynomial_ring_base import MPolynomialRing_base
from sage.rings.polynomial.polynomial_element import Polynomial
from sage.rings.polynomial.polynomial_integer_dense_flint import (
    Polynomial_integer_dense_flint,
)
from sage.rings.polynomial.polynomial_quotient_ring_element import (
    PolynomialQuotientRingElement,
)
from sage.rings.polynomial.polynomial_rational_flint import Polynomial_rational_flint
from sage.rings.polynomial.polynomial_ring import PolynomialRing_generic
from sage.rings.power_series_poly import PowerSeries_poly
from sage.rings.power_series_ring import PowerSeriesRing_generic
from sage.rings.real_mpfr import RealNumber
from sage.schemes.elliptic_curves.ell_finite_field import EllipticCurve_finite_field
from sage.schemes.elliptic_curves.ell_padic_field import EllipticCurve_padic_field
from sage.schemes.elliptic_curves.ell_point import EllipticCurvePoint_finite_field
from sage.schemes.elliptic_curves.ell_rational_field import EllipticCurve_rational_field
from sage.structure.element import RingElement
from sage.structure.factorization import Factorization
from sage.symbolic.expression import Expression


def test_ring_subscripts_and_calls() -> None:
    R_uni = ZZ["x"]
    assert_type(R_uni, PolynomialRing_generic[Polynomial_integer_dense_flint])
    x = R_uni.gen()
    assert_type(x, Polynomial_integer_dense_flint)

    R_multi = QQ["x", "y"]
    assert_type(R_multi, MPolynomialRing_base)
    xs = R_multi.gens()
    assert_type(xs, tuple[MPolynomial, ...])

    R_ps = QQ[["t"]]
    assert_type(R_ps, PowerSeriesRing_generic)
    assert_type(R_ps(1), PowerSeries_poly)

    assert_type(RR(1.5), RealNumber)
    assert_type(CC(1, 2), ComplexNumber)

    K = NumberField(x**2 + 1, "i")
    assert_type(K(1), NumberFieldElement)

    PQ = PolynomialQuotientRing(R_uni, x**2 + 1)
    assert_type(PQ(1), PolynomialQuotientRingElement)


def test_element_division_and_mixed_arithmetic() -> None:
    F = GF(29)
    a = F(2)
    b = F(3)
    assert_type(a / b, FiniteRingElement)
    assert_type(~a, FiniteRingElement)
    assert_type(a.lift(), Integer)
    assert_type(a.log(b), Integer)

    Zm = Zmod(15)
    m1 = Zm(2)
    m2 = Zm(7)
    assert_type(m1 / m2, IntegerMod_abstract)

    r1 = RR(1.5)
    r2 = RR(2.0)
    assert_type(r1 / r2, RealNumber)
    assert_type(~r1, RealNumber)

    PS = PowerSeriesRing(QQ, "t")
    t = PS.gen()
    assert_type(t + t, PowerSeries_poly)
    assert_type(t * t, PowerSeries_poly)
    assert_type(t / 2, PowerSeries_poly)

    x = QQ["x"].gen()
    assert_type(ZZ(5) * x, Polynomial_rational_flint)
    assert_type(ZZ(5) + x, Polynomial_rational_flint)
    assert_type(QQ(1) * x, Polynomial_rational_flint)


def test_polynomials_and_small_roots() -> None:
    R = Zmod(15)["x"]
    x = R.gen()
    f = x**3 + 2 * x + 1
    assert_type(f.small_roots(), list[Integer])
    assert_type(f.roots(multiplicities=False), list[RingElement])
    assert_type(f.diff(), Polynomial)
    assert_type(f.truncate(2), Polynomial)

    MP = PolynomialRing(QQ, 2, "x")
    assert_type(MP, MPolynomialRing_base)
    x0, x1 = MP.gens()
    g = x0**2 + x1**2
    assert_type(g.factor(), Factorization)
    assert_type(g.monomials(), list[MPolynomial])
    assert_type(g.variables(), tuple[MPolynomial, ...])
    assert_type(g.total_degree(), Integer)
    assert_type(g.lm(), MPolynomial)
    assert_type(g.lt(), MPolynomial)


def test_matrix_lll_and_methods() -> None:
    Mz = matrix(ZZ, [[1, 2], [3, 4]])
    assert_type(Mz, Matrix_integer_dense)
    assert_type(Mz.T, Matrix_integer_dense)
    assert_type(Mz.T.LLL(), Matrix_integer_dense)
    assert_type(Mz.nullity(), int)
    _ = Mz.kernel()

    Mq = matrix(QQ, [[1, 2], [3, 4]])
    assert_type(Mq, Matrix_rational_dense)
    assert_type(Mq.LLL(), Matrix_rational_dense)

    Mz2 = Matrix(ZZ, [[1, 0], [0, 1]])
    assert_type(Mz2, Matrix_integer_dense)


def test_elliptic_curve_and_symbolic_and_exports() -> None:
    E = EllipticCurve(GF(101), [1, 1])
    assert_type(E, EllipticCurve_finite_field)
    assert_type(E.quadratic_twist(), EllipticCurve_finite_field)
    P = E.gens()[0]
    assert_type(P, EllipticCurvePoint_finite_field)
    assert_type(ZZ(5) * P, EllipticCurvePoint_finite_field)
    _ = P.curve()

    x = var("x")
    assert_type(x, Expression)
    assert_type(x + 1, Expression)
    xs = var("x", "y")
    assert_type(xs, tuple[Expression, ...])

    _ = (
        CRT,
        solve_mod,
        BooleanPolynomialRing,
        GL,
        SL,
        Ideal,
        QuotientRing,
        FractionField,
        CyclotomicField,
        AbelianGroup,
        simplify,
        expand,
        plot,
    )


def test_specialized_subclasses() -> None:
    # 1. Specialized ZZ["x"] / QQ["x"] polynomials
    xq = QQ["x"].gen()
    fq = xq**2 - 2
    assert_type(fq, Polynomial_rational_flint)
    assert_type(fq.hensel_lift(7, 3), list[Polynomial_rational_flint])
    assert_type(fq.factor_mod(7), Factorization)

    xz = ZZ["x"].gen()
    fz = xz**2 + 1
    assert_type(fz, Polynomial_integer_dense_flint)
    assert_type(fz.factor_mod(5), Factorization)

    # 2. p-adic rings/fields and elements
    K5 = Qp(5, 20)
    assert_type(K5, pAdicFieldGeneric)
    assert_type(K5(10), pAdicGenericElement)
    Z5 = Zp(5, 20)
    assert_type(Z5, pAdicRingGeneric)
    assert_type(Z5(10), pAdicGenericElement)

    # 3. Multivariate polynomial ideals
    u, v = QQ["x", "y"].gens()
    ideal = Ideal(u**2 + v**2 - 1, u - v)
    assert_type(ideal, MPolynomialIdeal)
    _ = ideal.groebner_basis()

    # 4. Specialized matrices (RDF, CDF, PolynomialRing)
    assert_type(matrix(RDF, [[1, 2], [3, 4]]), Matrix_real_double_dense)
    assert_type(matrix(CDF, [[1, 2], [3, 4]]), Matrix_complex_double_dense)
    assert_type(matrix(ZZ["x"], [[xz, 1], [0, xz]]), Matrix_polynomial_dense)

    # 5. Extension finite field GF(q, "a")
    Fext = GF(2**8, "a")
    a = Fext.gen()
    assert_type(a, FinitePolyExtElement)
    assert_type(a.pth_power(), FinitePolyExtElement)
    assert_type(Fext.fetch_int(5), FinitePolyExtElement)

    # 6. p-adic EllipticCurve and EllipticCurve_from_j
    Ep = EllipticCurve(K5, [1, 2])
    assert_type(Ep, EllipticCurve_padic_field)
    assert_type(EllipticCurve_from_j(GF(101)(17)), EllipticCurve_finite_field)
    assert_type(EllipticCurve_from_j(1728), EllipticCurve_rational_field)
