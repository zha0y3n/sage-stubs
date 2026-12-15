# sage-stubs

PEP 561 type stubs (`sage-stubs` & `cypari2-stubs`) for **SageMath 10.9**, tailored for VS Code (Pylance), `basedpyright`, and `mypy`.

Forked from [dzackgarza/sage-stubs](https://github.com/dzackgarza/sage-stubs) and enhanced for everyday SageMath / cryptography / algebra workflows with Sage 10.9 runtime alignment.

## Features

- **SageMath 10.9 alignment**: Versioned to `10.9.0`, with core module exports, MROs, and signatures verified against SageMath 10.9 (`0` broken cross-stub imports, `0` ghost exports in `sage.all`).
- **Rich `sage.all` coverage**: 260+ high-frequency exports including rings, fields, matrices, polynomials, elliptic curves, number theory, symbolic calculus, groups, coding, plotting, and interfaces.
- **Idiomatic Sage syntax support**:
  - Ring subscripting: `ZZ['x']`, `GF(29)['x']`, `Zmod(N)['x']`, `QQ['x', 'y']`, `QQ[['t']]`
  - Element construction & generics: `RR(1.5) -> RealNumber`, `CC(1, 2) -> ComplexNumber`, `NumberField(...)(1) -> NumberFieldElement`, `PowerSeriesRing(...)(1) -> PowerSeries_poly`, `PolynomialQuotientRing(...)(1) -> PolynomialQuotientRingElement`
  - Arithmetic type preservation: `Self`-preserving operators (`+`, `-`, `*`, `/`, `~`, `**`) across `RingElement`, `ModuleElement`, `MonoidElement`, and `MultiplicativeGroupElement`, plus generic `Element` overloads on `Integer` and `Rational` (e.g., `ZZ(5) * P`, `ZZ(5) * x`)
  - Polynomials & lattices: `Polynomial.small_roots()`, `MPolynomial` methods (`factor`, `monomials`, `variables`, `total_degree`, `lc`, `lm`, `lt`, `reduce`, `resultant`), `PolynomialRing` univariate/multivariate overloads, `matrix(ZZ/QQ, ...).T.LLL()`, `Matrix.kernel()` / `nullity()`
  - Symbolic & elliptic curves: single/multi-variable `var()` overloads, finite-field elliptic curve points, pairings, `discrete_log`, `quadratic_twist`, `isogeny`

## Installation

Install directly into your SageMath Python environment:

```bash
sage -python -m pip install git+https://github.com/zha0y3n/sage-stubs.git
```

Or from a local checkout:

```bash
sage -python -m pip install .
```

Because this package follows the PEP 561 `<package>-stubs` naming convention, Pylance, `basedpyright`, and `mypy` automatically discover stubs for `sage.*` and `cypari2.*` imports without extra path configuration.

## Version Compatibility

| `sage-stubs` version | SageMath version | Python version |
| -------------------- | ---------------- | -------------- |
| `10.9.x`             | `10.9`           | `>= 3.12`      |

## Repository Layout

```text
.
├── sage-stubs/         # PEP 561 type stubs for sage.*
├── cypari2-stubs/      # PEP 561 type stubs for cypari2.*
├── typing-tests/       # End-to-end UX & dispatch typing contracts
├── typing_tests/       # Category, ring, free-module, and GAP kernel tests
├── pyproject.toml      # Packaging, ruff, and mypy configuration
└── pyrightconfig.json  # Strict pyright / basedpyright configuration
```

## Type Checking

Run `basedpyright` or `mypy` against the stubs and typing tests:

```bash
basedpyright
mypy
```
