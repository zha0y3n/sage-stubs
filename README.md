# sage-stubs

面向 **SageMath 10.9** 的 PEP 561 类型存根包（包含 `sage-stubs` 与 `cypari2-stubs`），适用于 VSCode。

> 特别感谢上游项目 [dzackgarza/sage-stubs](https://github.com/dzackgarza/sage-stubs) 的作者 **D. Zack Garza**（[@dzackgarza](https://github.com/dzackgarza)）。本仓库基于其工作 Fork 而来。

## 项目简介

本分支维护了一套与 **SageMath 10.9** 对齐的类型存根树（覆盖 `sage-stubs/` 与 `cypari2-stubs/` 下约 2,970 个 `.pyi` 模块），针对日常 SageMath、密码学与代数计算工作流做了大量体验增强。

### 主要特性

- **SageMath 10.9 对齐**：版本对应 `10.9.0`，核心模块导出、MRO 与函数签名均按 SageMath 10.9 校准（`sage.all` 零无效导出，跨存根零断链导入）。
- **广泛的 `sage.all` 覆盖**：覆盖 260+ 高频导出，涵盖环、域、矩阵、多项式、椭圆曲线、数论、符号计算、群论、编码理论、绘图与外部接口等。
- **贴合 Sage 习惯用法的类型推导**：
  - **环下标语法**：支持 `ZZ['x']`、`GF(29)['x']`、`Zmod(N)['x']`、`QQ['x', 'y']`、`QQ[['t']]` 等常见写法。
  - **元素构造与泛型**：支持 `RR(1.5) -> RealNumber`、`CC(1, 2) -> ComplexNumber`、`NumberField(...)(1) -> NumberFieldElement`、`PowerSeriesRing(...)(1) -> PowerSeries_poly`、`PolynomialQuotientRing(...)(1) -> PolynomialQuotientRingElement`。
  - **算术运算类型保持**：在 `RingElement`、`ModuleElement`、`MonoidElement` 与 `MultiplicativeGroupElement` 上保持 `Self` 返回类型，并为 `Integer` 与 `Rational` 补充通用 `Element` 重载（如 `ZZ(5) * P`、`ZZ(5) * x`）。
  - **多项式与格计算**：支持 `Polynomial.small_roots()`、`MPolynomial` 常用方法（`factor`、`monomials`、`variables`、`total_degree`、`lc`、`lm`、`lt`、`reduce`、`resultant`）、一元/多元 `PolynomialRing` 重载、`matrix(ZZ/QQ, ...).T.LLL()`、`Matrix.kernel()` / `nullity()`。
  - **椭圆曲线与符号计算**：支持单/多变量 `var()` 重载、有限域椭圆曲线点运算、双线性对、`P.log(Q)`、`quadratic_twist` 与 `isogeny`。

## 安装

直接安装到你的 SageMath Python 环境中：

```bash
sage -python -m pip install git+https://github.com/zha0y3n/sage-stubs.git
```

或从本地克隆目录安装：

```bash
sage -python -m pip install .
```

## 版本兼容

| `sage-stubs` 版本 | SageMath 版本 | Python 版本 |
| ----------------- | ------------- | ----------- |
| `10.9.x`          | `10.9`        | `>= 3.12`   |

## 目录结构

```text
.
├── sage-stubs/         # sage.* 的 PEP 561 类型存根
├── cypari2-stubs/      # cypari2.* 的 PEP 561 类型存根（Sage 底层 PARI 接口依赖）
├── typing-tests/       # 端到端使用体验、分派、范畴、环、模与 GAP 类型测试
├── pyproject.toml      # 打包、ruff 与 mypy 配置
└── pyrightconfig.json  # 严格模式 pyright / basedpyright 配置
```

## 类型检查与代码规范

```bash
basedpyright
mypy
ruff check
```
