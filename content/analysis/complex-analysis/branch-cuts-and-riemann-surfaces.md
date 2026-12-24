---
id: analysis/complex-analysis/branch-cuts-and-riemann-surfaces
title: Branch cuts and Riemann surfaces
summary: Handling multivalued functions such as the logarithm and square root with cuts or multi-sheeted surfaces.
prerequisites: [analysis/complex-analysis/analytic-continuation]
tags: [complex-analysis, multivalued-functions, branch-cuts]
aliases: [tagli e superfici di Riemann, superfici di Riemann, punti di diramazione]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
references:
  - title: "Branch point"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Branch_point"
    license: "CC-BY-SA-4.0"
    note: "Definition of a branch point, branch cuts of log z and √z, and the role of Riemann surfaces."
---

Some functions refuse to be single-valued. Start at $z = 1$ with $\sqrt z = 1$ and walk once around the origin, continuing the function smoothly as you go: you come back to $z=1$ with the value $-1$. Do the same with $\log z$ and you return with $2\pi i$ added. Nothing went wrong along the way; the function is perfectly holomorphic on every small piece of the path. What fails is the global bookkeeping. There are two standard remedies. A **branch cut** forbids paths that go around the troublesome point, by removing a curve from the plane. A **Riemann surface** keeps all the values, by replacing the plane with several stacked copies glued so that walking around the point carries you to another copy. The picture to keep in mind is a multi-storey car park with a spiral ramp: each loop around the central pillar takes you up one floor.

## Branch points

When [analytic continuation](analytic-continuation.md) along a closed loop returns a different value, the loop must encircle a singularity. A **branch point** is a point $z_0$ such that continuation around *every* sufficiently small loop encircling it once changes the value. It differs from a pole or an essential singularity: there the function is single-valued on a punctured disk and has a [Laurent series](laurent-series.md); at a branch point it is not single-valued on any punctured disk, so no Laurent series and no residue exist.

The point at infinity is treated the same way, using loops of large radius. A large loop around the origin also encircles infinity (seen from infinity it is a small loop), so for $\log z$ and $\sqrt z$ infinity is a branch point too. Because a cut must prevent every loop around every branch point, **a cut has to join branch points**, possibly through infinity.

## The logarithm

For $z = re^{i\theta}$, every solution of $e^w = z$ is $w = \ln r + i(\theta + 2\pi k)$, $k\in\mathbb Z$. The **principal branch**

$$
\mathrm{Log}\,z = \ln|z| + i\,\mathrm{Arg}\,z, \qquad -\pi < \mathrm{Arg}\,z \le \pi,
$$

is holomorphic on the plane minus the half-line $(-\infty, 0]$, with derivative $1/z$. That half-line is the branch cut. Across it the function jumps: just above $z = -1$, $\mathrm{Log}$ is close to $i\pi$; just below, close to $-i\pi$; the jump is $2\pi i$, the same as $\oint \dd z/z = 2\pi i$ around the origin. The *location* of the cut is a convention (any curve from $0$ to $\infty$ works, and the positive real axis is often more convenient in integrals), but the branch points $0$ and $\infty$ are intrinsic.

**Example.** $\mathrm{Log}(1+i) = \ln\sqrt2 + i\pi/4 \approx 0.3466 + 0.7854\,i$; the other branches differ by $2\pi i k$. General powers are defined by $z^a = e^{a\log z}$ and inherit the ambiguity: $i^i = \exp\bigl(i\,(i\pi/2 + 2\pi i k)\bigr) = e^{-\pi/2 - 2\pi k}$, all real, with principal value $e^{-\pi/2}\approx 0.2079$. A rational exponent $p/q$ (in lowest terms) gives $q$ distinct values; an irrational one gives infinitely many.

## Square roots and how to place cuts

$\sqrt z = \sqrt r\,e^{i\theta/2}$ changes sign after one turn around the origin and returns after two. With the principal cut along the negative real axis, $\sqrt{-4}$ is $+2i$ just above the cut and $-2i$ just below.

**Worked example: $\sqrt{z^2 - 1}$.** The branch points are $z = \pm1$. A large loop encircles both, each factor $\sqrt{z\mp1}$ flips sign, and the two flips cancel: infinity is *not* a branch point. So one cut along the segment $[-1, 1]$ should suffice, giving a function that behaves like $z$ at large $|z|$. But which formula realises it? Compare two candidates numerically, just above and just below the real axis:

| point | $\sqrt{z-1}\,\sqrt{z+1}$ (principal roots) | $\sqrt{z^2-1}$ (principal root) |
|---|---|---|
| $z = 2$ | $1.732$ on both sides | $1.732$ on both sides |
| $z = -2$ | $-1.732$ on both sides | $+1.732$ on both sides |
| $z = 0.5$ | $+0.866\,i$ above, $-0.866\,i$ below | $+0.866\,i$ above, $-0.866\,i$ below |
| $z = 2i$ (left / right of axis) | $2.236\,i$ on both sides | $-2.236\,i$ / $+2.236\,i$ |

The product of principal roots has cuts $(-\infty, 1]$ and $(-\infty,-1]$, but on $(-\infty,-1)$ both factors jump sign together and the product is continuous: its only cut is $[-1, 1]$, and it behaves like $z$ (negative at $z=-2$). The principal root of $z^2 - 1$ is cut wherever $z^2 - 1$ is negative real, which is $[-1,1]$ *and* the whole imaginary axis. Same algebra, different functions: the cut belongs to the choice of branch, not to the expression.

## Riemann surfaces

Instead of cutting, glue. Take two copies (sheets) of the plane, each cut along the negative real axis, and join the upper edge of the cut on sheet 1 to the lower edge on sheet 2, and vice versa. Walking once around the origin carries you from sheet 1 to sheet 2, a second turn brings you back. On this surface $\sqrt z$ is single-valued and holomorphic, with value $+\sqrt r e^{i\theta/2}$ on one sheet and its negative on the other. The surface is in fact a copy of the plane in disguise: the variable $w = \sqrt z$ labels its points one-to-one, with $z = w^2$. For $\log z$ infinitely many sheets are stacked in an endless spiral staircase, and $w = \log z$ maps the surface onto the whole $w$-plane. In this language a branch point is a point where sheets meet, and a cut is merely a seam drawn to cut the surface into flat pieces; moving the cut moves the seam, not the surface.

## Integrals around a cut: the keyhole contour

A closed contour may not cross a cut, but it may run along both sides of one, and the jump across the cut is then exactly what produces the answer.

![Keyhole contour around a branch cut along the positive real axis: a large circle, a small circle around the branch point at the origin, and the two edges of the cut, along which the argument of z is 0 above and 2π below; the pole at z = −1 lies inside](../../../figures/analysis/complex-analysis/branch-cut-keyhole-contour.svg)

**Worked example.** For $0 < a < 1$ compute $I = \int_0^\infty \dfrac{x^{a-1}}{1+x}\,\dd x$. Take $z^{a-1} = |z|^{a-1}e^{i(a-1)\arg z}$ with the cut along the positive real axis and $0 < \arg z < 2\pi$, and the contour of the figure. On the upper edge $\arg z = 0$ and the integrand is the real one; on the lower edge, traversed back towards the origin, $\arg z = 2\pi$ and the integrand carries the extra factor $e^{2\pi i(a-1)} = e^{2\pi i a}$. The large circle contributes at most $2\pi R\cdot R^{a-1}/(R-1)\to0$ because $a<1$, and the small one at most $2\pi\varepsilon\cdot\varepsilon^{a-1}/(1-\varepsilon) \to 0$ because $a>0$. The only pole enclosed is $z = -1 = e^{i\pi}$, with residue $e^{i\pi(a-1)} = -e^{i\pi a}$. The [residue theorem](residue-theorem.md) gives

$$
(1 - e^{2\pi i a})\,I = -2\pi i\,e^{i\pi a}
\quad\Longrightarrow\quad
I = \frac{-2\pi i}{e^{-i\pi a} - e^{i\pi a}} = \frac{\pi}{\sin\pi a}.
$$

For $a = 1/2$, $I = \pi \approx 3.1416$; for $a = 1/3$, $I = 2\pi/\sqrt3 \approx 3.6276$. Numerical quadrature on $(0,\infty)$ agrees with both. **Checks:** $I$ is real and positive, as the integrand is; and $I\to\infty$ as $a\to0$ or $a\to1$, where the integrand becomes non-integrable at $0$ or at $\infty$ respectively. Without the cut the two edges would cancel and the method would give $0 = 2\pi i\,\mathrm{Res}$, a contradiction: the jump is the information.

## Common mistakes

- **Using real-variable rules for multivalued functions.** $\mathrm{Log}\bigl((-1)(-1)\bigr) = \mathrm{Log}\,1 = 0$, but $\mathrm{Log}(-1) + \mathrm{Log}(-1) = 2\pi i$. Likewise $\sqrt{(-1)(-1)} = 1$ while $\sqrt{-1}\,\sqrt{-1} = -1$, and $(z^a)^b \ne z^{ab}$ in general.
- **Thinking the cut is a property of the function.** Only the branch points are; the cut is a choice, and it must be chosen consistently with the formula being used (see the $\sqrt{z^2-1}$ table).
- **Letting a contour cross a cut**, or using the phase from the wrong side of it.
- **Treating a branch point as a pole.** There is no residue at a branch point; the keyhole contour goes *around* it.
- **Forgetting infinity.** Whether infinity is a branch point decides whether a finite cut can work.

## Connections and uses in physics

This page continues [analytic continuation](analytic-continuation.md) to the case where the result depends on the path, and supplies the keyhole contour used alongside the semicircles of [real integrals by contour methods](real-integrals-by-contour-methods.md). In physics, scattering amplitudes have branch cuts starting at each threshold energy where a new set of particles can be produced, and the discontinuity across the cut is tied to the probability of producing them; resonances are poles reached by continuing through the cut onto a second sheet. Square-root branch points, called exceptional points, appear where two eigenvalues of a non-Hermitian system coalesce as a parameter is varied, and dispersion relations rebuild such an amplitude from its discontinuity across the cuts, by the same kind of argument as the [Kramers-Kronig relations](kramers-kronig-relations.md) for functions holomorphic in the upper half plane.
