---
id: analysis/distributions-and-function-spaces/l2-spaces
title: L2 spaces
summary: Spaces of square-integrable functions, the natural setting for wave functions and Fourier theory.
prerequisites: [algebra/linear-algebra/inner-product, analysis/fourier-analysis-and-transforms/fourier-series]
tags: [l2, square-integrable, wave-functions]
aliases: [spazi L2]
references:
  - title: "Lp space"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Lp_space"
    license: "CC-BY-SA-4.0"
    note: "Identification of functions equal almost everywhere, completeness (Riesz-Fischer), comparison of the 1-norm and 2-norm by Cauchy-Schwarz."
  - title: "Riesz–Fischer theorem"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Riesz%E2%80%93Fischer_theorem"
    license: "CC-BY-SA-4.0"
    note: "Date and authors of the theorem (Riesz and Fischer, 1907) and its use as a name for the completeness of the space."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

How far apart are two functions? One could compare them at their worst point, but a single narrow spike would then dominate. A more physical choice is the *mean-square* distance: square the difference, integrate, take the root. This is how one measures the error of a fit, the energy in a signal, or the total probability of a quantum particle. The space $L^2$ collects all functions for which that measure is finite. The picture to keep in mind is a vector with a continuous index: the value $f(x)$ plays the part of a component, and the integral replaces the sum over components. With it, functions acquire lengths, angles and perpendicularity.

## Definition

Let $\Omega$ be an interval, the whole line, or a region of space. The space $L^2(\Omega)$ consists of the complex-valued (measurable) functions $f$ with finite **norm** $\|f\|$, and carries the [inner product](../../algebra/linear-algebra/inner-product.md) $\langle f,g\rangle$:

$$
\|f\|^2=\int_\Omega|f(x)|^2\,\dd x<\infty,\qquad\langle f,g\rangle=\int_\Omega f^*(x)\,g(x)\,\dd x .
$$

The star is complex conjugation. The integral is Lebesgue's, which agrees with the familiar one whenever the latter converges absolutely.

**Sums stay in the space.** From $|f+g|^2\le2|f|^2+2|g|^2$, the sum of two square-integrable functions is square integrable, so $L^2$ is a vector space. From $2|fg|\le|f|^2+|g|^2$, the inner product is always finite.

**Cauchy–Schwarz inequality.** For $g\neq0$ choose $c=\langle g,f\rangle/\|g\|^2$ and expand

$$
0\le\|f-cg\|^2=\|f\|^2-\frac{|\langle g,f\rangle|^2}{\|g\|^2},\qquad\text{so}\qquad|\langle f,g\rangle|\le\|f\|\,\|g\| .
$$

For real functions this lets us define an angle by $\cos\theta=\langle f,g\rangle/(\|f\|\|g\|)$. Two functions are *orthogonal* when $\langle f,g\rangle=0$.

**Equal almost everywhere.** Changing $f$ at a single point changes no integral, so $\|f-g\|=0$ does not force $f=g$ at every point. Functions that differ only on a set of zero length are therefore counted as the same element. As a result, "the value of $f$ at $x_0$" has no meaning for a general element of $L^2$.

**Units.** On a line, if $x$ is in metres, $\|f\|$ has the units of $f$ times $\mathrm{m^{1/2}}$. A wave function with units $\mathrm{m^{-1/2}}$ has a dimensionless norm, as a total probability requires.

## Which functions belong

There are two ways to fail: blowing up too fast at a point, or decaying too slowly at infinity. Powers show where the borders lie. Near zero, $\int_0^1x^{-2a}\,\dd x$ converges only for $a<\frac12$; at infinity, $\int_1^\infty x^{-2a}\,\dd x$ converges only for $a>\frac12$.

| Function | $\int\lvert f\rvert$ | $\int\lvert f\rvert^2$ | In $L^2$? |
|---|---|---|---|
| $x^{-1/2}$ on $(0,1)$ | $2$ | infinite | no |
| $1/x$ on $(1,\infty)$ | infinite | $1$ | yes |
| $e^{-x^2/2}$ on the line | $\sqrt{2\pi}$ | $\sqrt\pi$ | yes |
| $e^{\mathrm{i}kx}$ on the line | infinite | infinite | no |

So on an infinite domain neither "integrable" nor "square integrable" implies the other. On an interval of finite length $\ell$, Cauchy–Schwarz with $g=1$ gives $\int|f|\,\dd x\le\sqrt\ell\,\|f\|$, and square integrable does imply integrable.

The last row matters in physics: a plane wave is not an element of $L^2(\mathbb R)$, which is why the [continuous spectrum](continuous-spectrum.md) needs special treatment.

## Completeness

A sequence is called a *Cauchy sequence* if its members get arbitrarily close to one another. In a good space such a sequence has a limit. Continuous functions, with the mean-square distance, fail this test. Take ramps on $(-1,1)$:

$$
f_n(x)=\begin{cases}nx&|x|<1/n\\ \operatorname{sgn}x&|x|\ge1/n\end{cases},\qquad
\|f_n-\operatorname{sgn}\|^2=2\int_0^{1/n}(1-nx)^2\,\dd x=\frac{2}{3n}.
$$

The distance is $0.258$ for $n=10$ and $0.082$ for $n=100$. The ramps approach the step, so they approach one another, yet the step is not continuous: the limit has escaped from the space of continuous functions. It has not escaped from $L^2$. The **Riesz–Fischer theorem** (1907) says that this always works: every Cauchy sequence in $L^2$ has a limit in $L^2$.

![Left: continuous ramps of slope n = 1 (dotted), 3 (dashed) and 10 (thin solid) approach the discontinuous step (thick line). Right: the mean-square distance from the ramps to the step falls as $\sqrt{2/(3n)}$ (circles), while the largest vertical gap stays equal to 1 (squares). Convergence in $L^2$ is about total error, not the error at the worst point.](../../../figures/analysis/distributions-and-function-spaces/l2-convergence-of-ramps.svg)

The right panel of the figure carries a warning. Near the origin there are always points where the gap is almost $1$. Convergence in $L^2$ means that the *integrated* squared error vanishes, not the error at each point. The gain is worth the price: a sum of infinitely many functions can be handled safely by checking only that its partial sums form a Cauchy sequence, and the limit is guaranteed to be an acceptable function.

## Orthonormal bases and a worked example

On $(-\pi,\pi)$ the functions $e_n(x)=e^{\mathrm{i}nx}/\sqrt{2\pi}$, with $n$ any integer, are orthogonal and have norm one. Every $f$ in $L^2(-\pi,\pi)$ equals its [Fourier series](../fourier-analysis-and-transforms/fourier-series.md) $\sum_n\langle e_n,f\rangle\,e_n$, with convergence in norm, and its squared length is the sum of the squared components:

$$
\|f\|^2=\sum_n|\langle e_n,f\rangle|^2 .
$$

This is [Parseval's identity](../fourier-analysis-and-transforms/parseval-and-plancherel-theorems.md), Pythagoras with infinitely many axes. On the whole line the [Hermite functions](../../differential-equations/special-functions/hermite-polynomials.md) form a basis of the same kind.

**Example.** Let $f(x)=x$ on $(-\pi,\pi)$. Directly,

$$
\|f\|^2=\int_{-\pi}^{\pi}x^2\,\dd x=\frac{2\pi^3}{3}\approx20.67 .
$$

Its series is $x=\sum_{n\ge1}\frac{2(-1)^{n+1}}{n}\sin nx$, and $\int_{-\pi}^\pi\sin^2nx\,\dd x=\pi$, so the components give

$$
\|f\|^2=\pi\sum_{n\ge1}\frac4{n^2}=4\pi\cdot\frac{\pi^2}{6}=\frac{2\pi^3}{3}.
$$

The two agree. The first three terms already supply $4\pi\left(1+\frac14+\frac19\right)=17.10$, or $83\%$ of the total.

## Wave functions

In quantum mechanics $|\psi(x)|^2\,\dd x$ is the probability of finding a particle between $x$ and $x+\dd x$, so $\psi$ must lie in $L^2$ and have $\|\psi\|=1$. Suppose $\psi(x)=A\,e^{-|x|/a}$ with $a=0.1\unit{nm}$, the bound state of a very narrow attractive well. Then

$$
\int_{-\infty}^\infty A^2e^{-2|x|/a}\,\dd x=A^2a=1\quad\Rightarrow\quad A=\frac1{\sqrt a}=10^5\unit{m^{-1/2}} .
$$

The probability of being within $a$ of the centre is $1-e^{-2}=0.865$. The momentum description of the same state is also in $L^2$ and has the same norm: the Fourier transform with the symmetric factor $1/\sqrt{2\pi}$ preserves lengths, by Plancherel's theorem.

## Common mistakes

- **"Square integrable means it goes to zero at infinity."** Put a rectangular bump of height $1$ and width $1/n^2$ at each integer $n\ge1$. The integral of the square is $\sum1/n^2=\pi^2/6$, yet the function keeps returning to $1$. Wave functions in practice also have finite kinetic energy, and that does force decay on the line.
- **Reading norm convergence as pointwise convergence**, as the ramps show.
- **Forgetting the conjugate.** For complex $f$, $\int f^2\,\dd x$ can vanish without $f$ vanishing; the norm uses $|f|^2$.
- **Assuming every operation is allowed.** The derivative of an $L^2$ function, or its product with $x$, may leave the space. That is the subject of [bounded and unbounded operators](bounded-and-unbounded-operators.md).

## Connections

$L^2$ extends the [inner product](../../algebra/linear-algebra/inner-product.md) from finite vectors to functions, and gives the [Fourier series](../fourier-analysis-and-transforms/fourier-series.md) its natural notion of convergence. It is the main example of a [Hilbert space](hilbert-spaces.md), where the geometry begun here (projections, best approximations, general bases) is developed. Eigenfunctions of [Sturm–Liouville problems](../../differential-equations/ordinary-differential-equations/sturm-liouville-problems.md) are orthogonal in $L^2$, sometimes with a weight in the integral.
