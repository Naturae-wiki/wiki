---
id: analysis/complex-analysis/residue-theorem
title: Residue theorem
summary: A contour integral equals 2 pi i times the sum of residues at enclosed singularities.
prerequisites: [analysis/complex-analysis/laurent-series]
tags: [complex-analysis, residues, contour-integrals]
aliases: [teorema dei residui]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

The residue theorem turns a contour integral into an algebraic task: find the singularities inside the contour and add up a single coefficient from each.

## Statement

Let $C$ be a counterclockwise simple closed contour and let $f$ be holomorphic on and inside $C$ except at finitely many isolated singularities $z_1,\dots,z_N$ inside $C$. Then

$$
\oint_C f(z)\,\dd z = 2\pi i\sum_{k=1}^{N}\mathrm{Res}\,(f, z_k),
$$

where $\mathrm{Res}(f,z_k)$ is the coefficient $a_{-1}$ of $(z - z_k)^{-1}$ in the [Laurent series](laurent-series.md) of $f$ about $z_k$. The proof shrinks the contour onto small circles around each singularity, using [Cauchy's theorem](cauchy-integral-theorem-and-formula.md), and uses $\oint (z - z_k)^n\,\dd z = 2\pi i\,\delta_{n,-1}$ on each. For a contour winding $w_k$ times around $z_k$ the contribution is multiplied by $w_k$.

## Computing residues

Without writing the series, for a pole of order $m$ at $z_0$:

$$
\mathrm{Res}(f, z_0) = \frac{1}{(m-1)!}\lim_{z\to z_0}\frac{\dd^{\,m-1}}{\dd z^{m-1}}\Big[(z - z_0)^m f(z)\Big].
$$

For a simple pole ($m = 1$) this is $\lim_{z\to z_0}(z - z_0)f(z)$. If $f = g/h$ with $g(z_0)\neq0$, $h(z_0) = 0$, $h'(z_0)\neq0$, then the residue is $g(z_0)/h'(z_0)$. Removable singularities have residue $0$.

**Example 1.** Let $C$ be the circle $|z| = 2$ and $f(z) = \dfrac{z}{(z - 1)(z + 3)}$. Only the pole at $z = 1$ is inside, since $|-3| > 2$. Its residue is $\dfrac{1}{1 + 3} = \dfrac14$, so $\oint_C f\,\dd z = 2\pi i/4 = i\pi/2$.

**Example 2.** For $C: |z| = 1$ and $f = e^z/z^2$, we have a double pole at $0$ and $\mathrm{Res} = \frac{\dd}{\dd z}e^z\big|_0 = 1$, so the integral is $2\pi i$. This agrees with the series $e^z/z^2 = 1/z^2 + 1/z + \tfrac12 + \cdots$, whose $1/z$ coefficient is $1$.

**Check.** For $f = 1/[z(z-1)]$ on $|z| = 2$ the residues are $-1$ at $0$ and $+1$ at $1$, which sum to $0$. Indeed the integral must vanish, because the function decays as $1/z^2$ and the contour can be enlarged to infinity.

## Use in physics

The theorem evaluates the definite integrals met in [real-integral calculations](real-integrals-by-contour-methods.md), inverts Fourier and Laplace transforms, and extracts physical content from propagators, where poles correspond to particles. It also yields the argument principle, which counts the zeros minus the poles of a function inside a contour (used in stability analysis), and the [Kramers-Kronig relations](kramers-kronig-relations.md).
