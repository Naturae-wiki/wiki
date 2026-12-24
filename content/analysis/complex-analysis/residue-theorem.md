---
id: analysis/complex-analysis/residue-theorem
title: Residue theorem
summary: A contour integral equals 2πi times the sum of the residues at the singularities it encloses.
prerequisites: [analysis/complex-analysis/laurent-series]
tags: [complex-analysis, residues, contour-integrals]
aliases: [teorema dei residui, teorema dei residui di Cauchy]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
references:
  - title: "Residue theorem"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Residue_theorem"
    license: "CC-BY-SA-4.0"
    note: "Statement with winding numbers on a simply connected domain, residue at infinity, and the Basel problem via π cot πz."
---

The residue theorem turns a contour integral into bookkeeping. Integrating a function around a closed loop usually means parametrising the loop and doing a hard integral. The theorem says that, for a function that is holomorphic except at isolated points, the answer depends only on those points that the loop encloses, and on a single number attached to each: its **residue**, the coefficient $a_{-1}$ of $1/(z - z_k)$ in the [Laurent series](laurent-series.md). The picture to keep in mind is that the loop can be shrunk freely, by the [Cauchy integral theorem](cauchy-integral-theorem-and-formula.md), until it is snagged on the singularities; what remains is a small circle around each, and on a small circle only the $1/(z-z_k)$ term survives.

## Statement

Let $U$ be a simply connected open set in $\mathbb C$, let $z_1,\dots,z_N$ be points of $U$, and let $f$ be holomorphic on $U\setminus\{z_1,\dots,z_N\}$. For every closed piecewise smooth curve $\gamma$ in $U$ that does not pass through any $z_k$,

$$
\oint_\gamma f(z)\,\dd z = 2\pi i\sum_{k=1}^{N} n(\gamma, z_k)\,\mathrm{Res}(f, z_k),
$$

where $n(\gamma, z_k) = \frac{1}{2\pi i}\oint_\gamma \frac{\dd z}{z - z_k}$ is the winding number of $\gamma$ around $z_k$ (an integer), and $\mathrm{Res}(f,z_k) = a_{-1}$ is the coefficient of $(z - z_k)^{-1}$ in the Laurent series of $f$ on a punctured disk around $z_k$. For the usual case of a simple closed contour $C$ traversed once counterclockwise, $n = 1$ for points inside and $0$ for points outside:

$$
\oint_C f(z)\,\dd z = 2\pi i\sum_{z_k\ \text{inside}\ C}\mathrm{Res}(f, z_k).
$$

The residue carries the units of $f$ times the units of $z$, the same as the integral, as it must.

## Why it is true

Take the simple-contour case. Draw a small counterclockwise circle $c_k$ of radius $\varepsilon$ around each enclosed $z_k$, small enough that the circles are disjoint and inside $C$. Cut narrow corridors joining $C$ to each circle. The resulting single closed curve (out along $C$, in along a corridor, clockwise around $c_k$, back out) encloses no singularity, so by Cauchy's theorem its integral is zero. The two sides of each corridor cancel, which leaves

$$
\oint_C f\,\dd z = \sum_k \oint_{c_k} f\,\dd z .
$$

On $c_k$, $f$ equals its Laurent series $\sum_n a_n^{(k)} (z - z_k)^n$, which converges uniformly on the circle and can be integrated term by term. With $z = z_k + \varepsilon e^{i\theta}$,

$$
\oint_{c_k}(z - z_k)^n\,\dd z = i\,\varepsilon^{n+1}\int_0^{2\pi} e^{i(n+1)\theta}\,\dd\theta = \begin{cases}2\pi i, & n = -1,\\ 0, & n \neq -1,\end{cases}
$$

because every term except $n = -1$ is a full period of an exponential and integrates to zero; the $n=-1$ term is the only one that has no single-valued antiderivative. Hence $\oint_{c_k} f\,\dd z = 2\pi i\,a_{-1}^{(k)}$ and the theorem follows. A curve that winds $n$ times around $z_k$ simply picks up that circle $n$ times.

![The contour of radius 2 around the poles at 0 and 1 of e to the z over z squared times z minus 1, the small circles it can be shrunk onto with the corridors joining them, and a second dashed contour of radius 1/2 that encloses only the double pole](../../../figures/analysis/complex-analysis/residue-theorem-contour-deformation.svg)

The figure shows this deformation for the worked example below: the outer circle is equivalent to the two small circles, joined by corridors whose two sides cancel.

## Computing residues

Writing the whole Laurent series is often unnecessary.

**Pole of order $m$.** Near $z_0$, $f = a_{-m}(z-z_0)^{-m} + \dots + a_{-1}(z-z_0)^{-1} + a_0 + \dots$. Multiplying by $(z-z_0)^m$ gives a holomorphic function $g(z) = a_{-m} + \dots + a_{-1}(z-z_0)^{m-1} + \dots$, in which $a_{-1}$ is the coefficient of $(z-z_0)^{m-1}$, that is $g^{(m-1)}(z_0)/(m-1)!$:

$$
\mathrm{Res}(f, z_0) = \frac{1}{(m-1)!}\lim_{z\to z_0}\frac{\dd^{\,m-1}}{\dd z^{m-1}}\Big[(z - z_0)^m f(z)\Big].
$$

For a simple pole this is $\lim_{z\to z_0}(z - z_0)f(z)$. If $f = g/h$ with $g(z_0)\neq0$, $h(z_0) = 0$ and $h'(z_0)\neq0$, then $h(z) = h'(z_0)(z - z_0) + \dots$ and the residue is $g(z_0)/h'(z_0)$.

**Essential singularity.** No finite formula exists; the series must be found. For $e^{1/z}$ the series $\sum 1/(n!\,z^n)$ gives residue $1$.

**Residue at infinity.** If $f$ is holomorphic for $|z| > R$, define $\mathrm{Res}(f,\infty) = -\frac{1}{2\pi i}\oint_{|z| = R'} f\,\dd z$ for any $R' > R$, which equals $-\mathrm{Res}\bigl(z^{-2}f(1/z), 0\bigr)$. When $f$ has finitely many singularities in the plane, the residues at all of them plus the residue at infinity add up to zero. This can save work: for $f = z^3/(z^4+1)$ on $|z| = 2$, there are four simple poles inside, each with residue $z^3/(4z^3) = 1/4$, total $1$; alternatively $f \approx 1/z$ at large $|z|$, so $\mathrm{Res}(f,\infty) = -1$ and the four residues must sum to $1$. Either way the integral is $2\pi i$.

## Worked example

Let $f(z) = \dfrac{e^z}{z^2(z - 1)}$, with a double pole at $0$ and a simple pole at $1$.

- At $z=1$: $\mathrm{Res} = \lim (z-1) f = e^1/1^2 = e \approx 2.718$.
- At $z=0$ (order $2$): $\mathrm{Res} = \dfrac{\dd}{\dd z}\Big[\dfrac{e^z}{z-1}\Big]_{z=0} = \Big[\dfrac{e^z(z-1) - e^z}{(z-1)^2}\Big]_{z=0} = \dfrac{-1-1}{1} = -2$.

On $|z| = 2$ both poles are inside, so $\oint f\,\dd z = 2\pi i\,(e - 2) \approx 4.513\,i$. On $|z| = 1/2$ only the double pole is inside, and the integral is $2\pi i\,(-2) = -4\pi i \approx -12.566\,i$. Integrating numerically along the parametrised circles gives the same two numbers to twenty digits. As a cross-check of the double-pole residue, the series $e^z/(z-1) = -(1 + z + \dots)(1 + z + \dots) = -1 - 2z - \dots$ gives $f = -1/z^2 - 2/z - \dots$, with $1/z$ coefficient $-2$.

Two quicker examples. On $|z| = 2$, $\dfrac{z}{(z - 1)(z + 3)}$ has only the pole at $1$ inside ($|-3|>2$), with residue $1/4$, so the integral is $i\pi/2$. On $|z|=1$, $e^z/z^2 = 1/z^2 + 1/z + \tfrac12 + \cdots$ has residue $1$ and integral $2\pi i$.

## Checks and two classic applications

**Check by enlarging the contour.** For $f = 1/[z(z-1)]$ the residues are $-1$ at $0$ and $+1$ at $1$, summing to $0$. That had to happen: $|f| \approx 1/R^2$ on $|z| = R$, so the integral is at most $2\pi R/R^2 \to 0$, and since the integral is the same for every $R > 1$ it is exactly $0$.

**Summing a series (the Basel problem).** The function $\pi\cot(\pi z)$ has a simple pole with residue $1$ at every integer, so $\pi\cot(\pi z)/z^2$ has residue $1/n^2$ at each $n \ne 0$, and at $0$ a triple pole with residue $-\pi^2/3$ (from $\pi\cot\pi z = 1/z - \pi^2 z/3 - \dots$). On a contour through the half-integers $\pm(N+\tfrac12)$ the integral tends to zero as $N\to\infty$, so $2\sum_{n\ge1}1/n^2 - \pi^2/3 = 0$, that is $\sum 1/n^2 = \pi^2/6$. Numerically, on the circle of radius $10.5$ the sum of enclosed residues is $-0.190$, already close to its limit $0$.

**Counting zeros (the argument principle).** If $f$ has a zero of order $k$ at $z_0$, then $f'/f = k/(z - z_0) + \dots$ has residue $k$; a pole of order $m$ gives residue $-m$. So $\frac{1}{2\pi i}\oint_C f'/f\,\dd z$ equals the number of zeros minus the number of poles inside $C$, counted with multiplicity. For $p(z) = z^5 + 3z^2 + 1$ on $|z| = 1$ the integral gives $2$: two of the five roots (both of modulus $0.575$) lie inside the unit circle. This is how the stability of a feedback system is tested (the Nyquist criterion): one counts the zeros of $1 + L$, with $L$ the open-loop transfer function, in the unstable half-plane without finding them.

## Common mistakes

- **Including poles outside the contour.** Always check $|z_k|$ against the radius, or which side of the curve each pole lies on.
- **Orientation.** A clockwise contour gives $-2\pi i\sum\mathrm{Res}$.
- **Using the simple-pole formula on a higher-order pole.** For $e^z/z^2$, $\lim z\,f(z)$ diverges, which signals that the pole has order $2$.
- **Applying $g/h'$ when $h'(z_0) = 0$.** Then $h$ has a zero of order $2$ or more, the formula divides by zero, and the general rule or the Laurent series is needed.
- **Thinking residue zero means no singularity.** $\sin z/z^3$ has a double pole with residue $0$; its integral around the origin vanishes, but the function is still singular.
- **Singularities on the contour.** The theorem needs the curve to avoid them. A simple pole on the path can be handled with an indentation that gives a principal value plus half a residue, as in [real integrals by contour methods](real-integrals-by-contour-methods.md). Branch points are not isolated singularities and need a cut ([branch cuts and Riemann surfaces](branch-cuts-and-riemann-surfaces.md)).

## Connections and uses in physics

The theorem rests on the [Cauchy integral theorem and formula](cauchy-integral-theorem-and-formula.md) and the [Laurent series](laurent-series.md); the Cauchy formula itself is the special case $f(z)/(z - z_0)$ with residue $f(z_0)$. It evaluates the definite integrals of [real integrals by contour methods](real-integrals-by-contour-methods.md), inverts Fourier and Laplace transforms (for a strictly proper rational transform, the inverse Laplace transform is a sum of residues at its poles), and underlies the [Kramers-Kronig relations](kramers-kronig-relations.md). In quantum mechanics and field theory, closing a frequency or energy integral around the poles of a propagator picks out the particles the propagator describes, and the location of the poles relative to the contour encodes causality.
