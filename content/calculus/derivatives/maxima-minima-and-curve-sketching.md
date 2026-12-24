---
id: calculus/derivatives/maxima-minima-and-curve-sketching
title: "Maxima, minima and curve sketching"
summary: "Using the signs of the first two derivatives to find extrema, concavity and inflection points and to solve optimisation problems."
prerequisites: [calculus/derivatives/mean-value-theorem, calculus/derivatives/derivatives-of-elementary-functions]
tags: [derivatives, optimisation]
aliases: [Massimi e minimi, Studio di funzione, Punti di flesso]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Active Calculus"
    author: "Matthew Boelkins"
    url: "https://github.com/active-calculus/active-calculus-single-mbx"
    license: "CC-BY-SA-4.0"
    note: "Sections 3.3 (critical numbers, first and second derivative tests, concavity, inflection points) and 3.5 (global optimisation on closed intervals)."
  - title: "Basic Analysis: Introduction to Real Analysis"
    author: "Jiří Lebl"
    url: "https://github.com/jirilebl/ra"
    license: "CC-BY-SA-4.0"
    note: "ch-der.tex: sign of the derivative and monotonicity, first derivative test, second derivative test."
---

Walk along the graph of a function from left to right. Where the first derivative is positive you climb, where it is negative you descend, and a summit is a place where climbing turns into descending. The second derivative tells how the slope itself changes: whether the path bends upwards like a cup or downwards like a cap. The signs of these two functions, on a handful of intervals, fix the shape of the graph, and they also locate the largest and smallest values, which is what an optimisation problem asks for.

## Critical points and the first derivative test

A *local maximum* of $f$ is a point $c$ of the domain with $f(x)\le f(c)$ for all $x$ of the domain near $c$. It is a *global maximum* if the inequality holds on the whole domain. Minima are defined with the opposite inequality, and *extremum* means either.

An interior point $c$ of the domain is a *critical point* if $f'(c)=0$ or $f'(c)$ does not exist. As shown on the page about the [mean value theorem](mean-value-theorem.md), an extremum at an interior point where $f$ is differentiable has $f'(c)=0$. So the candidates for extrema are the critical points and the endpoints of the domain. They are only candidates.

**First derivative test.** Let $f$ be continuous on an open interval containing $c$ and differentiable there except possibly at $c$. If $f'<0$ on the left of $c$ and $f'>0$ on the right, near $c$, then $f$ has a strict local minimum at $c$. With the signs exchanged it has a strict local maximum. If $f'$ has the same strict sign on both sides, there is no extremum at $c$.

*Proof.* Let $x$ be near $c$. By the mean value theorem on the interval between $x$ and $c$ there is $\xi$ strictly between them with
$$
f(x)-f(c)=f'(\xi)(x-c).
$$
In the first case, if $x<c$ both factors on the right are negative, and if $x>c$ both are positive. Either way $f(x)>f(c)$. The second case follows by applying this to $-f$. In the third case the product changes sign with $x-c$, so $f$ takes values above and below $f(c)$ arbitrarily close to $c$. $\blacksquare$

## The second derivative: test, concavity, inflection

**Second derivative test.** Let $f$ be differentiable near $c$, with $f'(c)=0$, and suppose $f''(c)$ exists. If $f''(c)>0$, $f$ has a strict local minimum at $c$; if $f''(c)<0$, a strict local maximum.

*Proof.* By definition, and since $f'(c)=0$,
$$
f''(c)=\lim_{x\to c}\frac{f'(x)-f'(c)}{x-c}=\lim_{x\to c}\frac{f'(x)}{x-c}.
$$
If this limit is positive, the quotient is positive for all $x\ne c$ near $c$, so $f'(x)$ has the sign of $x-c$: negative on the left, positive on the right. The first derivative test gives a minimum. For $f''(c)<0$ use $-f$. $\blacksquare$

If $f''(c)=0$ the test says nothing: at $0$ the functions $x^4$, $-x^4$ and $x^3$ have a minimum, a maximum and neither.

A differentiable function is *concave up* (convex) on an interval if $f'$ is strictly increasing there, and *concave down* if $f'$ is strictly decreasing. If $f''>0$ on the interval, then $f$ is concave up; if $f''<0$, concave down. A concave-up graph lies above its tangent lines: for $x\neq a$ in the interval, the mean value theorem gives $\xi$ between $a$ and $x$ with
$$
f(x)-f(a)-f'(a)(x-a)=\bigl(f'(\xi)-f'(a)\bigr)(x-a)>0,
$$
because $\xi-a$ and $x-a$ have the same sign, and so do the two factors.

An *inflection point* is a point where $f$ is continuous and the concavity changes. If $f''(c)$ exists there, then $f''(c)=0$: the derivative $f'$ increases on one side of $c$ and decreases on the other, and it is continuous at $c$ because it is differentiable there, so it has a local extremum at $c$, and its own derivative vanishes. The converse is false, as $x^4$ shows at $0$.

## A graph from two sign tables

Take $f(x)=x^4-4x^3=x^3(x-4)$, defined on all of $\mathbb R$.

1. **Zeros and ends.** $f=0$ at $x=0$ and $x=4$; $f<0$ between them and $f>0$ outside. As $x\to\pm\infty$, $f\to+\infty$. There are no asymptotes.
2. **First derivative.** $f'(x)=4x^3-12x^2=4x^2(x-3)$, zero at $0$ and $3$. It is negative for $x<0$ and for $0<x<3$, positive for $x>3$. So $f$ decreases up to $3$ and increases afterwards. There is a minimum at $3$, with $f(3)=81-108=-27$, and it is global. At $0$ the tangent is horizontal but there is no extremum.
3. **Second derivative.** $f''(x)=12x^2-24x=12x(x-2)$: positive for $x<0$, negative for $0<x<2$, positive for $x>2$. The inflection points are $(0,0)$ and $(2,-16)$.

![Graph of $x^4-4x^3$. Blue arcs are concave up, the red arc is concave down. Circles mark the inflection points and the square the minimum.](../../../figures/calculus/derivatives/quartic-signs-of-derivatives.svg)

As a check, $f''(3)=36>0$ agrees with a minimum at $3$, while $f''(0)=0$ leaves the second derivative test silent at $0$ and the first derivative test decides.

For functions with a restricted domain, such as [rational functions](../functions-and-numbers/polynomials-and-rational-functions.md), add the limits at the excluded points, which show any vertical asymptotes, the limits at infinity, and the symmetries.

## Optimisation

**On a closed bounded interval.** A continuous $f$ on $[a,b]$ has a global maximum and minimum by the [extreme value theorem](../limits-and-continuity/intermediate-and-extreme-value-theorems.md). They are found among the endpoints and critical points, so if these are finitely many it is enough to compare the values. For the function above on $[-1,2]$ the candidates are $f(-1)=5$, $f(0)=0$ and $f(2)=-16$: the maximum is $5$ and the minimum $-16$, both at endpoints where $f'\neq0$.

**On an open interval** existence is not guaranteed, but the sign of $f'$ can settle it. Which closed cylindrical can of volume $V$ uses the least sheet metal? With radius $r>0$ and height $h$, the constraint $\pi r^2h=V$ gives $h=V/(\pi r^2)$, so the surface is
$$
S(r)=2\pi r^2+2\pi rh=2\pi r^2+\frac{2V}{r},\qquad S'(r)=4\pi r-\frac{2V}{r^2}=\frac{4\pi}{r^2}\left(r^3-\frac{V}{2\pi}\right).
$$
$S'$ is negative before $r_0=\sqrt[3]{V/(2\pi)}$ and positive after, so $r_0$ gives the global minimum. From $V=2\pi r_0^3$ we get $h=2r_0$: the height equals the diameter. For $V=330\ \mathrm{cm^3}$, $r_0\approx3.74$ cm, $h\approx7.49$ cm and $S\approx264.4\ \mathrm{cm^2}$. Checking on both sides, $r=3$ cm gives about $276.5\ \mathrm{cm^2}$ and $r=4.5$ cm about $273.9\ \mathrm{cm^2}$, both larger.

## Common mistakes

- **Treating $f'(c)=0$ as sufficient.** It is necessary for a differentiable function at an interior point; $x^3$ at $0$ is not an extremum.
- **Forgetting points without a derivative.** $|x|$ has its minimum at $0$, where $f'$ does not exist.
- **Forgetting endpoints**, or accepting critical points outside the allowed interval.
- **Marking an inflection wherever $f''=0$.** The sign must change.
- **Reversing the first derivative test.** A minimum need not come with a clean change of sign of $f'$. The function $x^2\bigl(2+\sin(1/x)\bigr)$, with value $0$ at $0$, is at least $x^2$, so it has a strict minimum at $0$. Its derivative for $x\ne0$ is $2x\bigl(2+\sin(1/x)\bigr)-\cos(1/x)$, which takes both signs arbitrarily close to $0$ on each side.

## Where it leads

When $f''(c)=0$, higher derivatives can decide, through [Taylor's theorem](taylors-theorem.md). With more variables the second derivative becomes a matrix and saddle points appear: see [extrema of functions of several variables](../multivariable-calculus/extrema-of-functions-of-several-variables.md).
