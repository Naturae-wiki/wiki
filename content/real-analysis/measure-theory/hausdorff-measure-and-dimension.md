---
id: real-analysis/measure-theory/hausdorff-measure-and-dimension
title: "Hausdorff measure and dimension"
summary: "Measuring sets of fractional dimension, computed for the Cantor set and self-similar sets."
prerequisites: [real-analysis/measure-theory/lebesgue-measure, real-analysis/metric-spaces/cantor-set]
tags: [measure-theory, fractals]
aliases: [Misura di Hausdorff, Dimensione di Hausdorff, Insiemi autosimili]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Basic Analysis: Introduction to Real Analysis"
    author: "Jiří Lebl"
    url: "https://github.com/jirilebl/ra"
    license: "CC-BY-SA-4.0"
    note: "ch-multivar-int.tex: the Cantor set and the exercise on the Cantor function, used in the lower bound. Hausdorff measure itself is not in this source."
  - title: "Hausdorff dimension"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Hausdorff_dimension"
    license: "CC-BY-SA-4.0"
    note: "Checked in words: dimension as critical exponent, countable sets, Cantor set value ln 2/ln 3, self-similar sets under the open set condition. Formulas not compared."
---

If you enlarge a segment three times, you get three copies of it; a square enlarged three times gives nine copies, and a cube gives twenty-seven. The number of copies is three raised to the dimension. The Cantor set enlarged three times gives two copies of itself, so its dimension ought to be the exponent that turns three into two, a number between zero and one. Hausdorff measure makes sense of this: it measures the size of a set in any dimension, whole or fractional, and lets the set choose its own dimension: below it the size is infinite, above it the size is zero.

## Definition

For a subset $U$ of $\mathbb{R}^n$ let $|U|$ be its *diameter*, the supremum of the distances between its points. Let $E \subseteq \mathbb{R}^n$, $s \ge 0$ and $\delta > 0$. Put

$$
\mathcal{H}^s_\delta(E) = \inf \left\{ \sum_{i=1}^\infty |U_i|^s \; : \; E \subseteq \bigcup_{i=1}^\infty U_i, \ |U_i| \le \delta \right\},
$$

where for $s = 0$ each nonempty set counts $1$ and the empty set $0$. When $\delta$ decreases, fewer coverings are allowed, so the infimum increases, and the limit

$$
\mathcal{H}^s(E) = \lim_{\delta \to 0^+} \mathcal{H}^s_\delta(E) \in [0, +\infty]
$$

exists. It is the **$s$-dimensional Hausdorff measure** of $E$. The construction resembles that of [Lebesgue outer measure](lebesgue-measure.md), with two changes: the size of a covering piece is a power of its diameter, and the pieces must be small, so that the covering follows the details of the set.

Like Lebesgue outer measure, $\mathcal{H}^s$ is an outer measure, and it is a measure on the Borel sets; we do not prove the second statement here. For $s = 0$ it counts points. For $s = 1$ on the line it is the length. For $s = n$ in $\mathbb{R}^n$ it is a constant multiple of Lebesgue measure. Many books put a constant in front of the sum to make the two equal; this does not affect the dimension.

**Scaling.** If $f$ satisfies $|f(x) - f(y)| \le c|x-y|$ for all $x, y \in E$, then $\mathcal{H}^s(f(E)) \le c^s \mathcal{H}^s(E)$: a covering of $E$ by sets $U_i$ gives the covering of $f(E)$ by the sets $f(U_i \cap E)$, with diameters at most $c|U_i|$. For a similarity of ratio $r$, which multiplies all distances by $r > 0$, the same bound for the inverse gives the equality $\mathcal{H}^s(f(E)) = r^s \mathcal{H}^s(E)$.

## The critical exponent

**Proposition.** If $\mathcal{H}^s(E) < \infty$ and $t > s$, then $\mathcal{H}^t(E) = 0$.

*Proof.* Take a covering of $E$ with $|U_i| \le \delta$ and $\sum |U_i|^s \le \mathcal{H}^s_\delta(E) + 1$. Then

$$
\mathcal{H}^t_\delta(E) \le \sum |U_i|^t \le \delta^{t-s} \sum |U_i|^s \le \delta^{t-s} \left( \mathcal{H}^s(E) + 1 \right) \to 0
$$

as $\delta \to 0$. $\blacksquare$

So there is a single value of $s$ below which $\mathcal{H}^s(E) = +\infty$ and above which $\mathcal{H}^s(E) = 0$. (It is at most $n$: a unit cube is covered by $k^n$ cubes of diameter $\sqrt{n}/k$, and $k^n (\sqrt{n}/k)^s \to 0$ for $s > n$.) This value is the **Hausdorff dimension**

$$
\dim_H E = \inf \{ s \ge 0 : \mathcal{H}^s(E) = 0 \} .
$$

At the critical exponent itself the measure may be zero, finite and positive, or infinite. If it is positive and finite at some $s$, then $s$ is the dimension. The dimension is monotone, and for a countable union it is the supremum of the dimensions of the pieces, because a countable union of sets with $\mathcal{H}^s = 0$ has $\mathcal{H}^s = 0$. In particular every countable set has dimension $0$, even the rationals, which are dense in the line.

## The Cantor set

Let $C$ be the [Cantor set](../metric-spaces/cantor-set.md) and $s = \dfrac{\ln 2}{\ln 3} \approx 0.6309$, so that $3^s = 2$.

**Theorem.** $\frac12 \le \mathcal{H}^s(C) \le 1$. Hence $\dim_H C = \dfrac{\ln 2}{\ln 3}$.

*Upper bound.* Stage $n$ of the construction covers $C$ by $2^n$ intervals of length $3^{-n}$, and

$$
2^n (3^{-n})^s = 2^n \cdot 2^{-n} = 1 .
$$

So $\mathcal{H}^s_\delta(C) \le 1$ for $\delta = 3^{-n}$, for every $n$.

*Lower bound.* An upper bound needs one good covering; a lower bound must deal with all of them. The tool is a mass spread evenly on $C$. Let $\nu$ be the measure on the line whose distribution function is the Cantor staircase. It has total mass $1$, it lives on $C$, and it gives mass $2^{-n}$ to each of the $2^n$ intervals of stage $n$. A single point has mass $0$, since the staircase is continuous.

We claim that $\nu(U) \le 2 |U|^s$ for every closed interval $U$. If $|U| = 0$ both sides are zero. If $|U| \ge 1$ the right side is at least $2$. If $0 < |U| < 1$, choose $n \ge 0$ with $3^{-(n+1)} \le |U| < 3^{-n}$. Different intervals of stage $n$ are at distance at least $3^{-n}$ from each other, so $U$ meets at most one of them, and

$$
\nu(U) \le 2^{-n} = 2 \cdot 2^{-(n+1)} = 2 \left( 3^{-(n+1)} \right)^s \le 2 |U|^s .
$$

Now let the sets $U_i$ cover $C$. Each bounded $U_i$ is contained in a closed interval with the same diameter, so we may assume that the $U_i$ are closed intervals. Then

$$
1 = \nu(C) \le \sum_i \nu(U_i) \le 2 \sum_i |U_i|^s ,
$$

that is, $\sum |U_i|^s \ge \frac12$ for every covering. $\blacksquare$

These bounds do not give the exact value of $\mathcal{H}^s(C)$, but they are enough for the dimension. The figure shows what happens to the sum over the natural covering when the exponent is not the critical one.

![The sum $2^n 3^{-ns}$ over the stage-$n$ intervals of the Cantor set, on a logarithmic scale. It blows up for $s = 0.5$, stays equal to $1$ at the critical exponent, and tends to zero for $s = 0.8$.](../../../figures/real-analysis/measure-theory/cantor-covering-sums.svg)

## Self-similar sets

Let $f_1, \dots, f_m$, with $m \ge 2$, be similarities of $\mathbb{R}^n$ with ratios $r_i \in (0,1)$. There is a unique nonempty compact set $K$ with $K = f_1(K) \cup \cdots \cup f_m(K)$; this is a consequence of the [contraction mapping theorem](../metric-spaces/contraction-mapping-theorem.md), applied to a space whose points are compact sets. Let $s$ be the solution of

$$
r_1^s + \cdots + r_m^s = 1 .
$$

It exists and is unique, because the left side is continuous, strictly decreasing in $s$, equal to $m > 1$ at $s = 0$, and tends to $0$.

**The dimension is at most $s$.** Apply the maps $k$ times. $K$ is covered by the $m^k$ sets $f_{i_1} \cdots f_{i_k}(K)$, of diameter $r_{i_1} \cdots r_{i_k} |K|$, and

$$
\sum_{i_1, \dots, i_k} (r_{i_1} \cdots r_{i_k})^s |K|^s = (r_1^s + \cdots + r_m^s)^k |K|^s = |K|^s .
$$

The diameters tend to $0$ with $k$, so $\mathcal{H}^s(K) \le |K|^s < \infty$.

**Equality when the pieces are disjoint.** Suppose the sets $f_i(K)$ are pairwise disjoint, and let $d > 0$ be the least distance between two of them. Choose indices $i_1, i_2, \dots$ independently at random, taking the value $i$ with probability $r_i^s$, and let $\nu$ be the law of the point of $K$ that lies in all the pieces $f_{i_1} \cdots f_{i_k}(K)$. Then $\nu(f_{i_1} \cdots f_{i_k}(K)) = (r_{i_1} \cdots r_{i_k})^s$. Let $U$ contain a point of $K$, with indices $i_1, i_2, \dots$, and let $0 < |U| < d$. Take the largest $k \ge 0$ with $|U| < d \, r_{i_1} \cdots r_{i_k}$. A point of $K$ outside $f_{i_1} \cdots f_{i_k}(K)$ has its first different index at some place $j \le k$, so it is at distance at least $d \, r_{i_1} \cdots r_{i_{j-1}} > |U|$ from the chosen point. So $U \cap K$ lies in that one piece, and with $r = \min r_i$

$$
\nu(U \cap K) \le (r_{i_1} \cdots r_{i_k})^s \le \left( \frac{|U|}{d \, r} \right)^s ,
$$

because $|U| \ge d \, r_{i_1} \cdots r_{i_{k+1}}$. If $|U| = 0$, then $\nu(U \cap K) = 0$, since the pieces that contain a given point have mass tending to $0$. Summing over a covering with $|U_i| < d$ gives $\sum |U_i|^s \ge (d r)^s$, hence $\mathcal{H}^s(K) > 0$ and $\dim_H K = s$. $\blacksquare$

**Pieces that touch.** A weaker hypothesis, the *open set condition*, asks for a nonempty bounded open set $V$ such that the images $f_i(V)$ are disjoint and contained in $V$. Under this condition it is still true that $\dim_H K = s$; we state this without proof. In the table, the Koch curve and the Sierpinski triangle need it, because their pieces share points.

| Set | Ratios | Dimension |
|---|---|---|
| Cantor set | two of $1/3$ | $\ln 2/\ln 3 \approx 0.631$ |
| Koch curve | four of $1/3$ | $\ln 4/\ln 3 \approx 1.262$ |
| Sierpinski triangle | three of $1/2$ | $\ln 3/\ln 2 \approx 1.585$ |

**Unequal ratios.** Take $f_1(x) = \frac{x}{2}$ and $f_2(x) = \frac{x}{4} + \frac34$ on the line. They send $[0,1]$ into the disjoint intervals $[0, \frac12]$ and $[\frac34, 1]$, so $K$ has disjoint pieces. With $u = 2^{-s}$ the equation is $u + u^2 = 1$, so $u = \frac{\sqrt5 - 1}{2} \approx 0.618$ and $s = -\log_2 u \approx 0.694$.

## Common mistakes

- **Using the formula when the pieces overlap.** The three maps $\frac{x}{2}$, $\frac{x}{2} + \frac14$, $\frac{x}{2} + \frac12$ have $K = [0,1]$, of dimension $1$. The equation $3 \cdot 2^{-s} = 1$ gives $1.585$, which is impossible for a subset of the line. The upper bound is still true, but useless.
- **Concluding from one family of coverings.** The natural covering gives an upper bound. The lower bound needs an argument about all coverings.
- **Confusing Hausdorff and box-counting dimension.** The latter uses pieces of equal size. For the rationals in $[0,1]$ it gives $1$, while the Hausdorff dimension is $0$.
- **Taking length zero for dimension less than one.** There are subsets of the line of length zero and dimension $1$: take a union of Cantor-type sets with dimensions tending to $1$.

## Where it leads

Hausdorff measure of whole dimension defines the length of a curve and the area of a surface inside a larger space without choosing a parametrisation, and it is the starting point of *geometric measure theory*. Fractional dimensions appear for the invariant sets of *dynamical systems*. The method of the lower bound, finding a mass that is not too concentrated, is the standard way to bound a dimension from below.
