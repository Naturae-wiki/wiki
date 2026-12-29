---
id: optimisation/convex-optimisation/convex-functions
title: "Convex functions"
summary: "Functions that lie below their chords, tests with derivatives, Jensen's inequality and why local minima are global."
prerequisites: [optimisation/convex-optimisation/convex-sets, calculus/multivariable-calculus/extrema-of-functions-of-several-variables]
tags: [convexity, optimisation, inequalities]
aliases: [funzioni convesse, disuguaglianza di Jensen]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Convex function"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Convex_function"
    license: "CC-BY-SA-4.0"
    note: "Definition by chords and epigraph, gradient and Hessian tests, Jensen's inequality, local minima are global, convex sublevel sets. Checked in words; formulas are derived on the page."
---

Join two points of the graph of a bowl-shaped function with a straight string. The string hangs above the graph, or touches it, all the way along. That is the whole definition of a convex function, and it has a remarkable effect on the search for minima. On a general landscape a walker who reaches the bottom of a valley cannot know whether a deeper valley lies behind the next ridge. On a convex landscape there are no ridges: if no nearby point is lower, no point anywhere is lower.

## Definition

Let $C\subset\mathbb{R}^n$ be a nonempty [convex set](convex-sets.md). A function $f:C\to\mathbb{R}$ is **convex** if for all $x,y\in C$ and $t\in[0,1]$

$$
f\big((1-t)x+ty\big)\le(1-t)f(x)+tf(y) .
$$

The left side is the function at a point of the segment, the right side is the height of the chord above that point. If the inequality is strict whenever $x\neq y$ and $0<t<1$, then $f$ is **strictly convex**. A function $f$ is **concave** if $-f$ is convex. Affine functions $a\cdot x+b$ give equality, so they are both convex and concave. The set $C$ has to be convex, or the left side might not be defined.

An equivalent statement uses the **epigraph** $\{(x,s):x\in C,\ s\ge f(x)\}$, the region on and above the graph: $f$ is convex exactly when this region is a convex set. If $f$ is convex, $s\ge f(x)$ and $s'\ge f(y)$, then $(1-t)s+ts'\ge(1-t)f(x)+tf(y)\ge f((1-t)x+ty)$, so the segment stays in the region. Conversely, the convexity of the region, applied to the points $(x,f(x))$ and $(y,f(y))$, is the defining inequality. Also, if $f$ is convex, each sublevel set $\{x\in C:f(x)\le\alpha\}$ is convex, because $f(x)\le\alpha$ and $f(y)\le\alpha$ bound the right side above by $\alpha$. The converse fails: $\sqrt{|x|}$ has intervals as sublevel sets, but at $\tfrac12=\tfrac12\cdot0+\tfrac12\cdot1$ its value $0.707$ exceeds the chord height $0.5$.

![The function x²/4, a chord between x = −1 and x = 3, and the tangent at x = 2. The graph lies below the chord between its endpoints and above the tangent. At x = 1 the chord has height 1.25 and the function 0.25.](../../../figures/optimisation/convex-optimisation/chord-above-tangent-below.svg)

## Tests with derivatives

**Theorem 1.** Let $U\subset\mathbb{R}^n$ be open and convex and $f:U\to\mathbb{R}$ differentiable. Then $f$ is convex if and only if

$$
f(y)\ge f(x)+\nabla f(x)\cdot(y-x)\qquad\text{for all }x,y\in U .
$$

*Proof.* Let $f$ be convex and $0<t\le1$. The definition can be rearranged to

$$
\frac{f(x+t(y-x))-f(x)}{t}\le f(y)-f(x),
$$

and the left side tends to $\nabla f(x)\cdot(y-x)$ as $t\to0$. Conversely, assume the inequality of the theorem and put $z=(1-t)x+ty$. Apply it at $z$ twice:

$$
f(x)\ge f(z)+\nabla f(z)\cdot(x-z),\qquad f(y)\ge f(z)+\nabla f(z)\cdot(y-z).
$$

Multiply by $1-t$ and $t$ and add. The gradient terms cancel, since $(1-t)(x-z)+t(y-z)=z-z=0$, and what remains is $(1-t)f(x)+tf(y)\ge f(z)$. $\blacksquare$

So the graph lies above each of its tangent planes: information at a single point gives a bound valid everywhere.

**Theorem 2.** Let $U$ be open and convex and $f$ of class $C^2$ on $U$, with Hessian matrix $H$. Then $f$ is convex if and only if $h^TH(x)h\ge0$ for all $x\in U$ and $h\in\mathbb{R}^n$.

*Proof.* For $x,y\in U$ and $h=y-x$, [Taylor's theorem](../../calculus/derivatives/taylors-theorem.md) along the segment gives a $\theta\in(0,1)$ with

$$
f(y)=f(x)+\nabla f(x)\cdot h+\tfrac12\,h^TH(x+\theta h)\,h .
$$

If the last term is never negative, Theorem 1 applies. Conversely, suppose $h^TH(x)h<0$ for some $x$ and $h$. By continuity $h^TH(x+sh)h<0$ for all small $s>0$. The formula with $sh$ in place of $h$ then gives $f(x+sh)<f(x)+\nabla f(x)\cdot sh$, against Theorem 1. $\blacksquare$

If $h^TH(x)h>0$ for all $x$ and all $h\neq0$, the same argument gives a strict inequality in Theorem 1 for $y\neq x$, and $f$ is strictly convex. This is sufficient but not necessary: $x^4$ is strictly convex although its second derivative vanishes at $0$.

## Local minima are global

**Theorem 3.** Let $f$ be convex on the convex set $C$. If $x\in C$ is a local minimum of $f$ on $C$, it is a global minimum on $C$. If $f$ is strictly convex, there is at most one minimum point.

*Proof.* Suppose some $y\in C$ has $f(y)<f(x)$. For each $t\in(0,1]$

$$
f\big((1-t)x+ty\big)\le(1-t)f(x)+tf(y)<f(x),
$$

and for small $t$ these points are as close to $x$ as we like, so $x$ is not a local minimum. If $f$ is strictly convex and $x\neq y$ both have the minimal value $m$, the midpoint has a value below $m$, a contradiction. $\blacksquare$

On an open convex set a differentiable convex function has a minimum at $x$ exactly when $\nabla f(x)=0$: one direction is the usual condition for [extrema](../../calculus/multivariable-calculus/extrema-of-functions-of-several-variables.md), the other is Theorem 1 with zero gradient.

**Example.** Let $f(x,y)=x^2+xy+y^2-3x$ on $\mathbb{R}^2$. Its Hessian is constant,

$$
H=\begin{pmatrix}2&1\\1&2\end{pmatrix},
$$

with eigenvalues $1$ and $3$, so $f$ is strictly convex. The equations $2x+y-3=0$ and $x+2y=0$ have the solution $(2,-1)$, where $f=4-2+1-6=-3$. No comparison with other points is needed. As a check, completing squares gives

$$
f(x,y)=\Big(x+\frac y2-\frac32\Big)^2+\frac34\,(y+1)^2-3 ,
$$

which is at least $-3$, with equality only at $(2,-1)$.

## Jensen's inequality

**Theorem 4.** Let $f$ be convex on $C$, $x_1,\dots,x_m\in C$, $\lambda_i\ge0$ and $\sum_i\lambda_i=1$. Then

$$
f\Big(\sum_{i=1}^m\lambda_ix_i\Big)\le\sum_{i=1}^m\lambda_if(x_i) .
$$

*Proof.* Induction on $m$. For $m=1$ it is an equality. For $m\ge2$, if $\lambda_m=1$ the other coefficients vanish and it is again an equality. Otherwise set $z=\sum_{i<m}\frac{\lambda_i}{1-\lambda_m}x_i$, a convex combination of $m-1$ points of $C$. The definition and then the inductive hypothesis give

$$
f\big((1-\lambda_m)z+\lambda_mx_m\big)\le(1-\lambda_m)f(z)+\lambda_mf(x_m)\le\sum_{i=1}^m\lambda_if(x_i) .\qquad\blacksquare
$$

If the $\lambda_i$ are probabilities, this says that $f$ of the mean is at most the mean of $f$; for $f(x)=x^2$ it is the fact that a [variance](../../probability-and-statistics/probability/expectation-and-variance.md) is not negative.

Take $f(x)=-\ln x$ on $(0,\infty)$, convex because $f''(x)=1/x^2>0$. With equal weights, and after changing sign and taking exponentials, Jensen's inequality becomes the inequality between geometric and arithmetic means of positive numbers:

$$
(x_1x_2\cdots x_m)^{1/m}\le\frac{x_1+\dots+x_m}{m} .
$$

For $1,4,16$ the two sides are $64^{1/3}=4$ and $21/3=7$.

## Common mistakes and where it leads

- *Assuming that a minimum exists.* The function $e^x$ is strictly convex on $\mathbb{R}$ and has no minimum. Convexity says what a minimum is like, not that there is one.
- *Looking only at the diagonal of the Hessian.* For $x^2+3xy+y^2$ both diagonal entries are $2$, yet the value at $(1,-1)$ and at $(-1,1)$ is $-1$, while at their midpoint it is $0$: the function is not convex.
- *Ignoring the domain.* The function $1/x^2$ has a positive second derivative wherever it is defined, but $\mathbb{R}\setminus\{0\}$ is not convex. It is convex on each half-line separately.
- *Applying Theorem 3 to maxima.* On $[-1,2]$ the function $x^2$ has a local maximum at $-1$, with value $1$, that is not global: $f(2)=4$.

When the minimum is sought under inequalities, a zero gradient is replaced by the [Karush-Kuhn-Tucker conditions](karush-kuhn-tucker-conditions.md). When the equations cannot be solved by hand, [gradient descent](../../machine-learning/learning-foundations/gradient-descent.md) follows the slope downhill, and convexity rules out its getting trapped in a poor local minimum.
