---
id: calculus/limits-and-continuity/intermediate-and-extreme-value-theorems
title: "Intermediate and extreme value theorems"
summary: "A continuous function on a closed interval takes every value in between and reaches a maximum and a minimum."
prerequisites: [calculus/limits-and-continuity/continuity]
tags: [continuity, existence-theorems]
aliases: ["Teorema dei valori intermedi", "Teorema degli zeri", "Teorema di Weierstrass"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Basic Analysis: Introduction to Real Analysis"
    author: "Jiří Lebl"
    url: "https://github.com/jirilebl/ra"
    license: "CC-BY-SA-4.0"
    note: "Section on extreme and intermediate value theorems (ch-contfunc.tex): both statements, bisection proof, proof by Bolzano-Weierstrass."
---

If the temperature varies continuously from five degrees in the morning to fifteen at noon, at some moment it was exactly ten, and at some moment of that morning it was at its highest. Both claims sound obvious, and both are theorems about continuous functions on a closed bounded interval. They promise that a point exists without saying where it is. They also rest on the completeness of the real numbers, so with rational numbers alone they would be false.

## Statements

Throughout, $a < b$ are real numbers and $f$ is a real function defined and [continuous](continuity.md) on the closed bounded interval $[a,b]$; at the ends, this means continuity from inside the interval.

**Intermediate value theorem.** If $y$ is a number strictly between $f(a)$ and $f(b)$, there is a point $c$ with $a < c < b$ and $f(c) = y$.

**Extreme value theorem.** There are points $p, q \in [a,b]$ such that $f(p) \le f(x) \le f(q)$ for all $x \in [a,b]$.

The second theorem says more than that $f$ is bounded: the bounds $f(p)$ and $f(q)$ are values of the function, a minimum and a maximum.

![The function $x^3 - 3x$ on the interval from $0$ to $3$. The level $5$, between the end values $0$ and $18$, is reached at $c \approx 2.28$. The minimum $-2$ is reached at $1$ and the maximum $18$ at the end $3$.](../../../figures/calculus/limits-and-continuity/intermediate-and-extreme-values.svg)

## Proof of the intermediate value theorem

The proof is a method: halve the interval again and again, always keeping the half in which the sign changes.

It is enough to treat $f(a) < 0 < f(b)$ and find a zero. In general, replace $f$ by $f - y$ if $f(a) < y < f(b)$, or by $y - f$ if $f(a) > y > f(b)$; these functions are also continuous.

Set $a_1 = a$ and $b_1 = b$. Given $a_n < b_n$ with $f(a_n) < 0 \le f(b_n)$, let $m = \frac{a_n + b_n}{2}$ and define

$$
(a_{n+1}, b_{n+1}) =
\begin{cases}
(a_n, m) & \text{if } f(m) \ge 0, \\
(m, b_n) & \text{if } f(m) < 0.
\end{cases}
$$

Again $f(a_{n+1}) < 0 \le f(b_{n+1})$, and the length has been halved, so

$$
b_n - a_n = \frac{b - a}{2^{\,n-1}} .
$$

The left ends form an increasing sequence bounded above by $b$. By the monotone convergence theorem for [sequences](limits-of-sequences.md) it converges to some $c \in [a,b]$. Since $b_n = a_n + (b_n - a_n)$ and the second term tends to zero, $b_n \to c$ as well. Continuity at $c$ and the preservation of weak inequalities in the limit give

$$
f(c) = \lim_{n\to\infty} f(a_n) \le 0
\qquad\text{and}\qquad
f(c) = \lim_{n\to\infty} f(b_n) \ge 0 .
$$

So $f(c) = 0$. As $f(a) < 0$ and $f(b) > 0$, the point $c$ is neither end. $\blacksquare$

## Proof of the extreme value theorem

**Step 1: $f$ is bounded above.** Suppose it is not. Then for each positive integer $n$ there is $x_n \in [a,b]$ with $f(x_n) > n$. The sequence $x_n$ is bounded, so by the Bolzano-Weierstrass theorem a subsequence $x_{n_k}$ converges to some $c$, and $c \in [a,b]$ because the inequalities $a \le x_{n_k} \le b$ pass to the limit. Continuity gives $f(x_{n_k}) \to f(c)$. But a convergent sequence is bounded, while $f(x_{n_k}) > n_k$ is not. Contradiction.

**Step 2: the supremum is attained.** The set of values is not empty and is bounded above, so it has a least upper bound $M$. For each $n$ the number $M - \frac1n$ is not an upper bound, hence there is $z_n \in [a,b]$ with

$$
M - \frac1n < f(z_n) \le M .
$$

Thus $f(z_n) \to M$. Take a subsequence $z_{n_k}$ converging to some $q \in [a,b]$. By continuity $f(z_{n_k}) \to f(q)$, and by uniqueness of limits $f(q) = M$.

**Step 3: the minimum.** Apply the first two steps to $-f$, whose maximum is attained where $f$ has its minimum. $\blacksquare$

**The two theorems combined.** Let $m = f(p)$ and $M = f(q)$ be the minimum and the maximum. Every number between them is a value of $f$, by the intermediate value theorem on the interval with ends $p$ and $q$. So the image of a closed bounded interval under a continuous function is the closed bounded interval $[m, M]$, reduced to one point if $f$ is constant.

## Worked examples

**Locating a root.** Let $f(x) = x^3 - x - 1$. Since $f(1) = -1$ and $f(2) = 5$, there is a root between $1$ and $2$. Bisection narrows it down:

| Interval | Midpoint | Value at midpoint |
|---|---|---|
| $[1, 2]$ | $1.5$ | $0.875$ |
| $[1, 1.5]$ | $1.25$ | $-0.297$ |
| $[1.25, 1.5]$ | $1.375$ | $0.225$ |
| $[1.25, 1.375]$ | $1.3125$ | $-0.052$ |

After these four halvings the root is in $[1.3125, 1.375]$. After ten halvings the length is $2^{-10} \approx 0.00098$ and the interval is about $[1.32422, 1.32520]$. The root is $1.324718$ to six decimals, inside both. Bisection is slow but certain; its error bound is known before starting and needs only the continuity of the function and the change of sign. Faster methods are compared in [root finding](../../numerical-analysis/core-algorithms/root-finding.md).

**A minimum checked by algebra.** On $[0,3]$ let $g(x) = x^3 - 3x$. The theorem guarantees a minimum and a maximum. We can confirm them without derivatives. First,

$$
g(x) + 2 = x^3 - 3x + 2 = (x-1)^2 (x+2) \ge 0
$$

on $[0,3]$, with equality at $x = 1$, so the minimum is $g(1) = -2$. Also $18 - g(x) = (3 - x)(x^2 + 3x + 6) \ge 0$, so the maximum is $g(3) = 18$, at an end of the interval. The image is $[-2, 18]$, although the end values are $0$ and $18$.

**A fixed point.** Let $h$ be continuous on $[0,1]$ with values in $[0,1]$. Then $h(x) = x$ for some $x$. Indeed $k(x) = h(x) - x$ satisfies $k(0) \ge 0$ and $k(1) \le 0$. If one of these is an equality, we are done; otherwise $k$ has a zero in between. For $h(x) = \cos x$ the fixed point is $x \approx 0.7391$.

## Why each hypothesis is needed

- **Continuity.** Let $f(x) = -1$ for $0 \le x < 1$ and $f(x) = 1$ for $1 \le x \le 2$. It jumps over the value $0$. For extremes, let $f(x) = x$ for $0 \le x < 1$ and $f(1) = 0$: the supremum $1$ is not attained.
- **A closed interval.** On $(0,1)$ the function $x$ has no maximum and no minimum, and $1/x$ is not even bounded.
- **A bounded interval.** On $[0,\infty)$ the function $\frac{x}{1+x}$ has supremum $1$ and does not reach it.
- **An interval without gaps.** The function $x^2 - 2$ considered for rational $x$ in $[0,2]$ goes from $-2$ to $2$ but is never zero, because $\sqrt2$ is irrational.

## Common mistakes

- **Reading uniqueness into the theorem.** The point $c$ need not be unique: $g(x) = -1$ has two solutions in $[0,3]$, near $0.347$ and $1.532$.
- **Arguing that equal signs mean no root.** For $x^2 - 1$ on $[-2,2]$ both end values are $3$, and there are two roots. The theorem then says nothing.
- **Believing the converse.** The function equal to $\sin(1/x)$ for $x \ne 0$ and to $0$ at $0$ takes all intermediate values on every interval, and is nevertheless discontinuous at $0$.
- **Looking for extremes only where the slope is zero.** As the example shows, they may be at the ends.

The extreme value theorem is the starting point for the [mean value theorem](../derivatives/mean-value-theorem.md) and for the search for [maxima and minima](../derivatives/maxima-minima-and-curve-sketching.md). In [topology](../../topology/general-topology/topological-spaces.md) the two results separate: the first becomes a statement about [connected](../../topology/general-topology/connectedness.md) spaces, the second about [compact](../../topology/general-topology/compactness.md) ones.
