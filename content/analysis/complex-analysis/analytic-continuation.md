---
id: analysis/complex-analysis/analytic-continuation
title: Analytic continuation
summary: Extending a holomorphic function beyond its original domain in a unique way.
prerequisites: [analysis/complex-analysis/cauchy-integral-theorem-and-formula]
tags: [complex-analysis, analytic-continuation, uniqueness]
aliases: [prolungamento analitico, continuazione analitica]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

A function defined by a formula or series may be holomorphic only in part of the plane, and yet it can often be extended to a larger region. Remarkably, if an extension exists, it is unique.

## Uniqueness: the identity theorem

Let $f$ and $g$ be holomorphic on a connected open set $\Omega$. If $f = g$ on a subset that has an accumulation point inside $\Omega$ (for example on a segment of the real axis, or on a small disk), then $f = g$ everywhere on $\Omega$. The reason: $h = f - g$ is holomorphic, its Taylor coefficients at the accumulation point must all vanish, so $h = 0$ near that point, and the zero set spreads over all of $\Omega$. This follows from the series expansion guaranteed by the [Cauchy integral formula](cauchy-integral-theorem-and-formula.md).

So a [holomorphic function](holomorphic-functions.md) known on a tiny piece of the real axis is known everywhere it can be extended. For instance, $\sin z$ is the unique holomorphic extension of $\sin x$, and the identity $\sin^2 z + \cos^2 z = 1$, valid for real $z$, then holds for all complex $z$.

## Continuation by re-expansion

A power series $\sum a_n(z - z_0)^n$ converges inside a disk whose radius reaches the nearest singularity. We can re-expand the function about a new centre inside that disk and obtain a new disk which may reach beyond the first. Chaining such disks continues the function.

**Example.** $f(z) = \sum_{n\ge0}z^n = \dfrac{1}{1 - z}$ converges only for $|z| < 1$, but the closed form is holomorphic on $\mathbb C\setminus\{1\}$, and this is the continuation. Re-expanding about $z_0 = -1$: $\dfrac{1}{1-z} = \dfrac{1}{2 - (z+1)} = \sum_{n\ge0}\dfrac{(z+1)^n}{2^{n+1}}$, converging for $|z + 1| < 2$, a disk that contains points outside the original one. At $z = -2$ (outside $|z|<1$) the new series gives $\sum_{n}\dfrac{(-1)^n}{2^{n+1}} = \dfrac{1/2}{1 + 1/2} = \dfrac13$, which equals $1/(1 - (-2)) = 1/3$. The series $\sum z^n$ itself diverges at $z=2$, but the continuation assigns the value $1/(1-2) = -1$.

## Continuation around singularities and special functions

The continuation process can run into trouble when circling a singularity: continuing along different paths may give different values, which leads to multivalued functions (see [branch cuts and Riemann surfaces](branch-cuts-and-riemann-surfaces.md)). On a simply connected region free of singularities the result is path independent.

Important special functions are defined this way. The Gamma function $\Gamma(z) = \int_0^\infty t^{z-1}e^{-t}\,\dd t$ converges for $\mathrm{Re}\,z > 0$, and the relation $\Gamma(z+1) = z\,\Gamma(z)$ continues it to the whole plane with simple poles at $0, -1, -2,\dots$.

**Use in physics.** Response functions computed for imaginary frequencies (Matsubara) are continued to real frequencies, Euclidean-time correlators are continued to real time, and scattering amplitudes are continued to complex energy to find resonances as poles. Dimensional regularisation also relies on continuing in the dimension. Analytic continuation supplies the structure behind the [Kramers-Kronig relations](kramers-kronig-relations.md).
