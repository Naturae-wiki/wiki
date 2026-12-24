---
id: calculus/derivatives/mean-value-theorem
title: "Mean value theorem"
summary: "Somewhere the instantaneous rate equals the average rate, the bridge from the derivative to the function."
prerequisites: [calculus/derivatives/derivative, calculus/limits-and-continuity/intermediate-and-extreme-value-theorems]
tags: [derivatives, real-analysis]
aliases: [Teorema di Lagrange, Teorema del valor medio, Teorema di Rolle]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Basic Analysis: Introduction to Real Analysis"
    author: "Jiří Lebl"
    url: "https://github.com/jirilebl/ra"
    license: "CC-BY-SA-4.0"
    note: "Section 'Mean value theorem' (ch-der.tex): interior extrema, Rolle, mean value and Cauchy theorems with hypotheses, zero derivative and monotonicity."
---

If a car covers 180 kilometres in two hours, its average speed is 90 kilometres per hour. It may have crawled at first and raced later, but at some instant its speedometer must have shown exactly 90. The mean value theorem is this statement for any function that is continuous on a closed interval and differentiable inside it: somewhere in between, the instantaneous rate of change equals the average one.

The theorem does not say where that instant is, and it rarely matters. Its use is to turn information about the [derivative](derivative.md), which is local and defined by a limit, into information about differences of values of the function, with no limit left.

## Interior extrema and Rolle's theorem

Everything starts from an observation about peaks and valleys. A function $f$ has a *local maximum* at $c$ if $f(x)\le f(c)$ for all points $x$ of its domain close enough to $c$; a *local minimum* is defined with $\ge$.

**Lemma (Fermat).** Let $f:(a,b)\to\mathbb R$ have a local maximum or minimum at $c\in(a,b)$. If $f$ is differentiable at $c$, then $f'(c)=0$.

*Proof.* Take a maximum. For $x$ slightly larger than $c$ the numerator of
$$
\frac{f(x)-f(c)}{x-c}
$$
is $\le 0$ and the denominator is positive, so the quotient is $\le 0$, and so is its limit $f'(c)$. For $x$ slightly smaller than $c$ the numerator is still $\le 0$ but the denominator is negative, so the quotient is $\ge 0$, and $f'(c)\ge 0$. Hence $f'(c)=0$. For a minimum, apply this to $-f$. $\blacksquare$

**Theorem (Rolle).** Let $f:[a,b]\to\mathbb R$ be continuous on $[a,b]$, differentiable on $(a,b)$, with $f(a)=f(b)$. Then there is $c\in(a,b)$ with $f'(c)=0$.

*Proof.* By the [extreme value theorem](../limits-and-continuity/intermediate-and-extreme-value-theorems.md), $f$ attains a maximum and a minimum on $[a,b]$. If at least one of them is attained at an interior point $c$, the lemma gives $f'(c)=0$. Otherwise both are attained only at endpoints, where the values are equal; then the maximum equals the minimum, $f$ is constant, and its derivative vanishes at every interior point. $\blacksquare$

## The theorem and its proof

**Theorem (mean value theorem).** Let $a<b$ and let $f:[a,b]\to\mathbb R$ be continuous on $[a,b]$ and differentiable on $(a,b)$. Then there is $c\in(a,b)$ with
$$
f'(c)=\frac{f(b)-f(a)}{b-a}.
$$

*Proof.* The right-hand side, call it $m$, is the slope of the chord joining the endpoints of the graph. Subtract the chord from the function:
$$
g(x)=f(x)-f(a)-m(x-a).
$$
This $g$ is continuous on $[a,b]$ and differentiable on $(a,b)$. Moreover $g(a)=0$, and $g(b)=f(b)-f(a)-m(b-a)=0$ by the definition of $m$. Rolle's theorem gives $c\in(a,b)$ with $0=g'(c)=f'(c)-m$. $\blacksquare$

Geometrically, at least one tangent line is parallel to the chord.

![The function $x^3-x$ on the interval from 0 to 2. The dashed chord has slope 3, and the tangent at $c=2/\sqrt3$ is parallel to it.](../../../figures/calculus/derivatives/mean-value-chord-and-tangent.svg)

**Cauchy's version.** If $f$ and $g$ are both continuous on $[a,b]$ and differentiable on $(a,b)$, there is one $c\in(a,b)$ with
$$
\bigl(f(b)-f(a)\bigr)\,g'(c)=\bigl(g(b)-g(a)\bigr)\,f'(c).
$$
To prove it, apply Rolle's theorem to
$$
h(x)=\bigl(f(b)-f(a)\bigr)g(x)-\bigl(g(b)-g(a)\bigr)f(x).
$$
Both $h(a)$ and $h(b)$ equal $f(b)g(a)-g(b)f(a)$, so $h'(c)=0$ for some $c$, which is the claim. Taking $g(x)=x$ returns the mean value theorem. The point is that the *same* $c$ serves both functions; using the theorem separately on $f$ and $g$ would in general give two different points.

## Worked examples

**Finding the point.** Let $f(x)=x^3-x$ on $[0,2]$. The average slope is $(6-0)/2=3$. The equation $f'(c)=3c^2-1=3$ gives $c^2=4/3$, so $c=2/\sqrt3\approx1.155$, which does lie in $(0,2)$; the other root is negative and is discarded.

**Estimating a root.** Apply the theorem to $\sqrt x$ on $[100,101]$: for some $c$ between 100 and 101,
$$
\sqrt{101}-10=\frac{1}{2\sqrt c}.
$$
Since $c>100$, the right-hand side is less than $1/20=0.05$. So $\sqrt{101}<10.05$, and as $c<101$ we also have $\sqrt c<10.05$, so the right-hand side exceeds $1/20.1>0.0497$. Therefore
$$
10.0497<\sqrt{101}<10.05 .
$$
The true value is $10.04988\ldots$, inside the bounds. We never needed to know $c$, only the interval that contains it.

## What follows from it

Let $I$ be an interval and $f:I\to\mathbb R$ differentiable. For any $x<y$ in $I$ the theorem applies on $[x,y]$ and gives $f(y)-f(x)=f'(c)(y-x)$ with $y-x>0$. Reading off the sign or the size of $f'(c)$:

- **Zero derivative.** If $f'=0$ on $I$, then $f(y)=f(x)$ for every pair, so $f$ is constant. Consequently two functions with the same derivative on an interval differ by a constant.
- **Monotonicity.** If $f'\ge0$ on $I$, then $f$ is increasing; if $f'>0$ on $I$, strictly increasing. The signs reverse for decreasing functions.
- **Bounded growth.** If $|f'|\le M$ on $I$, then $|f(y)-f(x)|\le M|y-x|$. For instance $|\sin y-\sin x|\le|y-x|$ for all real $x,y$.

The first point is what makes an antiderivative unique up to a constant, a step in the [fundamental theorem of calculus](../integrals/fundamental-theorem-of-calculus.md). The third is a common way to check the hypothesis of the [contraction mapping theorem](../../real-analysis/metric-spaces/contraction-mapping-theorem.md).

## The hypotheses, and common mistakes

Each hypothesis is needed.

- **Differentiable at every interior point.** For $|x|$ on $[-1,1]$ the average slope is $0$, but the derivative is $-1$ or $1$ wherever it exists. One corner is enough to break the conclusion.
- **Continuous at the endpoints.** Let $f(x)=x$ for $0\le x<1$ and $f(1)=0$. The average slope on $[0,1]$ is $0$, while $f'=1$ throughout $(0,1)$.
- **Domain an interval.** The function equal to $-1$ for $x<0$ and $1$ for $x>0$ has zero derivative on its whole domain and is not constant. The domain has a gap, and the theorem cannot be applied across it.
- **Real values.** The map $t\mapsto(\cos t,\sin t)$ on $[0,2\pi]$ returns to its starting point, yet its velocity $(-\sin t,\cos t)$ always has length 1. For curves in the plane the equality fails in general; what survives is an inequality of the bounded-growth type.

Two further mistakes concern the converses. A strictly increasing differentiable function need not have $f'>0$ everywhere: $x^3$ is strictly increasing and has derivative $0$ at the origin. And $c$ need not be unique, nor the midpoint: for $x^3-x$ on $[-1,1]$ the average slope is $0$ and there are two points, $\pm1/\sqrt3$.

## Where it leads

The sign rules above are the basis of [curve sketching and optimisation](maxima-minima-and-curve-sketching.md). Cauchy's version proves [L'Hôpital's rule](lhopitals-rule.md). Writing the theorem as $f(x)=f(a)+f'(c)(x-a)$ shows it as an approximation by a constant with an exact expression for the error; [Taylor's theorem](taylors-theorem.md) replaces the constant by a polynomial and the first derivative by a higher one.
