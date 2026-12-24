---
id: analysis/complex-analysis/laurent-series
title: Laurent series
summary: Expansion of a function about a singularity in positive and negative powers, classifying poles and essential singularities.
prerequisites: [analysis/complex-analysis/cauchy-integral-theorem-and-formula]
tags: [complex-analysis, series, singularities]
aliases: [serie di Laurent]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Near an isolated point where a function fails to be holomorphic, a Taylor series cannot exist. A Laurent series, which allows negative powers, still does, and its negative-power part reveals the nature of the singularity.

## The expansion

Let $f$ be holomorphic in an annulus $r_1 < |z - z_0| < r_2$. Then in this annulus

$$
f(z) = \sum_{n=-\infty}^{\infty} a_n\,(z - z_0)^n, \qquad a_n = \frac{1}{2\pi i}\oint_C \frac{f(z)}{(z - z_0)^{n+1}}\,\dd z ,
$$

where $C$ is any counterclockwise circle in the annulus around $z_0$. The coefficients come from the [Cauchy integral formula](cauchy-integral-theorem-and-formula.md) applied to the annulus. The part with $n \ge 0$ is the regular part, the part with $n < 0$ is the **principal part**. If there are no negative powers, the series is just the Taylor series. The Laurent expansion is unique in a given annulus but different annuli can give different series.

## Classifying isolated singularities

Suppose $z_0$ is an isolated singularity, with an expansion valid for $0 < |z - z_0| < R$:

- **Removable**: no negative powers; defining $f(z_0) = a_0$ makes $f$ holomorphic. Example: $\sin z/z$ at $0$.
- **Pole of order $m$**: the lowest power is $(z - z_0)^{-m}$, $m \ge 1$ finite. A pole of order $1$ is called simple.
- **Essential singularity**: infinitely many negative powers. In every neighborhood of it the function takes every complex value infinitely often, with at most one exception (great Picard theorem).

The coefficient $a_{-1}$ is the **residue** of $f$ at $z_0$, the key quantity of the [residue theorem](residue-theorem.md).

**Example 1.** $f(z) = 1/[z(z - 1)]$ has partial fractions $\frac{1}{z-1} - \frac{1}{z}$. For $0 < |z| < 1$, using $\frac{1}{1-z} = \sum z^n$,
$$
f(z) = -\frac{1}{z}\cdot\frac{1}{1 - z} = -\frac1z - 1 - z - z^2 - \cdots
$$
a simple pole with residue $-1$. For $|z| > 1$ the expansion is different: $f = \frac{1}{z^2}\frac{1}{1 - 1/z} = \frac{1}{z^2} + \frac{1}{z^3} + \cdots$, which has no $1/z$ term.

**Example 2.** $\dfrac{\sin z}{z^3} = \dfrac{1}{z^2} - \dfrac16 + \dfrac{z^2}{120} - \cdots$ is a pole of order $2$ with residue $0$. And $e^{1/z} = \sum_{n\ge0}\frac{1}{n!\,z^n}$ has infinitely many negative powers, so $z=0$ is an essential singularity with residue $1$.

**Use in physics.** Poles of a Green's function or propagator give the energies and lifetimes of particles and resonances, and in two-dimensional electrostatics the order of a pole of the complex field identifies its source: order $1$ a line charge, order $2$ a dipole, and so on. Essential singularities appear in non-perturbative effects, for instance $e^{-1/g}$.
