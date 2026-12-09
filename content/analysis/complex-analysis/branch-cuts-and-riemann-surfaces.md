---
id: analysis/complex-analysis/branch-cuts-and-riemann-surfaces
title: Branch cuts and Riemann surfaces
summary: Handling multivalued functions such as the logarithm and square root with cuts or multi-sheeted surfaces.
prerequisites: [analysis/complex-analysis/analytic-continuation]
tags: [complex-analysis, multivalued-functions, branch-cuts]
aliases: [tagli e superfici di Riemann, superfici di Riemann]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Some functions cannot be defined as single-valued holomorphic functions on the full complex plane: after going once around a special point they return with a different value. Branch cuts and Riemann surfaces are the two standard ways to handle this.

## The logarithm

For $z = re^{i\theta}$ the inverse of the exponential is $\log z = \ln r + i\theta$, but $\theta$ is defined only modulo $2\pi$. [Analytic continuation](analytic-continuation.md) of $\log z$ around the origin once, counterclockwise, increases $\theta$ by $2\pi$ and adds $2\pi i$ to the value. The point $z = 0$ is a **branch point**. This matches the contour integral $\oint\dd z/z = 2\pi i$.

The **principal branch** $\mathrm{Log}\,z = \ln|z| + i\,\mathrm{Arg}\,z$ with $-\pi < \mathrm{Arg}\,z \le \pi$ is single-valued and holomorphic on the plane with the negative real axis removed. That removed half-line is a **branch cut**: the function jumps by $2\pi i$ when we cross it. The location of the cut is a convention (any curve from the branch point to infinity works), but the branch point is intrinsic.

**Example.** $\mathrm{Log}(1+i) = \ln\sqrt2 + i\pi/4 = 0.3466 + 0.7854\,i$, and other branches differ by $2\pi i k$. The power $i^i = \exp(i\log i) = \exp\bigl(i\,(i\pi/2 + 2\pi i k)\bigr) = e^{-\pi/2 - 2\pi k}$, whose principal value is $e^{-\pi/2} = 0.2079$, a real number.

## Square roots and Riemann surfaces

The function $\sqrt z = \sqrt r\,e^{i\theta/2}$ changes sign after one turn around the origin and returns after two. With the principal cut along the negative real axis, $\sqrt{-4}$ evaluated just above the cut is $+2i$ and just below it is $-2i$; the two sides differ by sign.

Instead of cutting, one can build a **Riemann surface**: two copies (sheets) of the plane, cut along the negative real axis and glued crosswise, so that going around the origin once moves you from sheet 1 to sheet 2 and a second turn returns to sheet 1. On that surface $\sqrt z$ is single-valued and holomorphic. For $\log z$ the surface has infinitely many sheets, forming a spiral staircase. The function $\sqrt{(z-a)(z-b)}$ has two branch points and its cut can be drawn as the segment between them; it is then single-valued outside the cut and behaves like $z$ at large $|z|$.

## Using cuts in integrals and physics

A closed contour must not cross a branch cut. To compute integrals such as $\int_0^\infty x^{a-1}/(1+x)\,\dd x = \pi/\sin\pi a$ for $0<a<1$, one uses a keyhole contour hugging the cut along the positive real axis, with $z^{a-1}$ taking phases $1$ above and $e^{2\pi i(a-1)}$ below it, and applies the [residue theorem](residue-theorem.md).

**Use in physics.** Scattering amplitudes have branch cuts starting at the threshold energy for producing new particles, and the discontinuity across the cut is related to the probability of producing them. Square-root branch points also occur where two energy levels of a quantum system meet as a parameter is varied in the complex plane, and Riemann surfaces describe the worldsheets of string theory.
