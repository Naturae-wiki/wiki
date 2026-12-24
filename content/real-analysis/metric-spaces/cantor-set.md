---
id: real-analysis/metric-spaces/cantor-set
title: "Cantor set"
summary: "An uncountable closed set of zero length, built by removing middle thirds, and the staircase function on it."
prerequisites: [calculus/series/infinite-series, discrete-mathematics/logic-and-proof/cardinality-and-countability, real-analysis/metric-spaces/metric-spaces]
tags: [cantor-set, measure-zero, counterexamples]
aliases: [Insieme di Cantor, Insieme ternario di Cantor, Scala del diavolo]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Basic Analysis: Introduction to Real Analysis"
    author: "Jiří Lebl"
    url: "https://github.com/jirilebl/ra"
    license: "CC-BY-SA-4.0"
    note: "ch-multivar-int.tex, sets of measure zero: ternary definition of the Cantor set, its properties, and the exercise on the Cantor function"
---

Take a segment and erase its middle third. Two pieces remain; erase the middle third of each, then of the four pieces that remain, and go on for ever. It looks as if nothing could be left apart from the endpoints of the pieces. In fact what remains, the Cantor set, has as many points as the whole segment, although its total length is zero. It is a small set in the sense of length and a large one in the sense of counting, and it is a standard test for statements about closed sets, continuity and integration.

## Construction

Let $C_0=[0,1]$. Given $C_{n-1}$, a union of finitely many disjoint closed intervals, form $C_n$ by removing from each interval its open middle third. So

$$
C_1=\left[0,\tfrac13\right]\cup\left[\tfrac23,1\right],\qquad
C_2=\left[0,\tfrac19\right]\cup\left[\tfrac29,\tfrac13\right]\cup\left[\tfrac23,\tfrac79\right]\cup\left[\tfrac89,1\right].
$$

By induction $C_n$ consists of $2^n$ disjoint closed intervals of length $3^{-n}$, and $C_0\supset C_1\supset C_2\supset\cdots$. The **Cantor set** is

$$
C=\bigcap_{n=0}^\infty C_n .
$$

An endpoint of an interval of some $C_n$ is never removed later, because only open middle thirds are taken away. So $C$ contains $0,1,\tfrac13,\tfrac23,\tfrac19,\dots$

There is a description with digits. Every $x\in[0,1]$ can be written in base three as

$$
x=\sum_{n=1}^\infty\frac{d_n}{3^n},\qquad d_n\in\{0,1,2\}.
$$

The first step removes the points of $(\tfrac13,\tfrac23)$, those for which $d_1=1$ is unavoidable. The endpoints survive, because they have a second expansion: $\tfrac13=0.1000\ldots=0.0222\ldots$ in base three, and $\tfrac23=0.2$. The second step does the same to the second digit, and so on. Hence

$$
C=\{x\in[0,1]:x\text{ has a base-three expansion with digits }0\text{ and }2\text{ only}\}.
$$

Such an expansion is unique. If two sequences of digits $0$ and $2$ first differ at position $n$, the terms at that position differ by $2/3^n$, and the later ones can compensate at most $\sum_{k>n}2/3^k=1/3^n$.

## Zero length, no intervals, closed

**The length is zero.** The step from $C_{n-1}$ to $C_n$ removes $2^{n-1}$ intervals of length $3^{-n}$. The total removed is a geometric [series](../../calculus/series/infinite-series.md):

$$
\sum_{n=1}^\infty\frac{2^{n-1}}{3^n}=\frac13\cdot\frac1{1-\tfrac23}=1 .
$$

More directly, $C\subset C_n$, and $C_n$ has total length $(2/3)^n$. Given $\varepsilon>0$, we can therefore cover $C$ by finitely many intervals of total length below $\varepsilon$; for $\varepsilon=0.01$ it is enough to take $n=12$, since $(2/3)^{12}\approx0.0077$. This is what "zero length", or measure zero, means.

**There is no interval inside.** An interval of length $\ell>0$ contained in $C$ would lie in every $C_n$. Being connected, it would lie in a single piece, so $\ell\le3^{-n}$ for all $n$. This is impossible.

**It is closed, hence compact.** Each $C_n$ is a finite union of closed intervals, so it is closed, and an intersection of closed sets is closed. As $C$ is also bounded, it is a [compact](./compact-metric-spaces.md) subset of $\mathbb R$.

**No point is isolated.** Let $x\in C$ have digits $d_1,d_2,\dots$, all $0$ or $2$. Change the $n$-th digit from $0$ to $2$ or from $2$ to $0$. The new point is in $C$, differs from $x$, and is at distance $2/3^n$, as small as we like. So in the [metric space](./metric-spaces.md) $C$ each point is a limit of other points.

## The set is uncountable

By the uniqueness above, the points of $C$ correspond one to one to the infinite sequences of digits $0$ and $2$.

**Proposition.** $C$ is uncountable.

*Proof.* Let $x_1,x_2,x_3,\dots$ be any list of points of $C$. Build a point $y$ whose $n$-th digit is $0$ if the $n$-th digit of $x_n$ is $2$, and $2$ if it is $0$. Then $y\in C$. It differs from $x_n$ at the $n$-th digit, and different sequences of digits $0$ and $2$ give different points, so $y\neq x_n$ for every $n$. No list contains all of $C$. $\blacksquare$

This is the [diagonal argument](../../discrete-mathematics/logic-and-proof/cardinality-and-countability.md). The endpoints of the removed intervals are rational, so they are countably many: most points of $C$ are not endpoints.

**Example.** The point $\tfrac14$ is one of them. In base three it is $0.020202\ldots$, because

$$
\sum_{k=1}^\infty\frac2{9^k}=2\cdot\frac{1/9}{1-1/9}=\frac14 .
$$

Its digits are $0$ and $2$, so $\tfrac14\in C$. But endpoints have the form $m/3^n$ with $m$ an integer, and $\tfrac14$ does not. On the other hand $\tfrac12=0.111\ldots$ has no other expansion, and it lies in the first gap.

## The Cantor staircase

If the digits $0,2$ of a point of $C$ are halved and read in base two, every number in $[0,1]$ is obtained. For

$$
x=\sum_{n=1}^\infty\frac{2b_n}{3^n}\in C,\quad b_n\in\{0,1\},\qquad\text{let}\qquad\varphi(x)=\sum_{n=1}^\infty\frac{b_n}{2^n}.
$$

At the two ends of a removed interval, $\varphi$ takes the same value. For the first gap, $\varphi(\tfrac13)=0.0111\ldots=\tfrac12$ and $\varphi(\tfrac23)=0.1=\tfrac12$ in base two; for the others only a common initial block of digits is added. We define $\varphi$ on each gap as that common constant. The result $\varphi:[0,1]\to[0,1]$ is the **Cantor function**.

**It is non-decreasing.** For $x<y$ in $C$, at the first digit where they differ $x$ has $0$ and $y$ has $2$; in base two this gives $\varphi(x)\le\varphi(y)$. On the gaps nothing changes.

**It is continuous.** The function is non-decreasing and takes every value in $[0,1]$, because each number there has a binary expansion. A monotone function on an interval can only have jumps as discontinuities, and a jump would leave out some values.

**Its derivative is zero outside $C$**, since $\varphi$ is constant on each gap. Two sample values, one on $C$ and one on a gap: $\varphi(\tfrac14)=0.0101\ldots=\tfrac13$ in base two, while on the gap $(\tfrac19,\tfrac29)$ the value is $\tfrac14$.

![Above: the stages $C_0,\dots,C_5$ of the construction. Below: the Cantor function, constant on each removed interval. It climbs from 0 to 1 although its flat parts have total length 1.](../../../figures/real-analysis/metric-spaces/cantor-staircase.svg)

So $\varphi'=0$ except on a set of zero length, and still

$$
\varphi(1)-\varphi(0)=1\neq0 .
$$

The formula $\int_0^1\varphi'(x)\,\dd x=\varphi(1)-\varphi(0)$ fails, even when the integral is read in Lebesgue's sense, which ignores sets of measure zero. The [fundamental theorem of calculus](../../calculus/integrals/fundamental-theorem-of-calculus.md) needs more than continuity and a derivative at almost every point.

## Common mistakes and where it leads

- **"Only the endpoints remain."** They are countably many, and $C$ is not; $\tfrac14$ is an explicit example.
- **"Uncountable sets have positive length."** $C$ is a counterexample. The implication that does hold is that countable sets have measure zero.
- **"No intervals implies zero length."** This fails for a variant. If at step $n$ we remove from each of the $2^{n-1}$ pieces a central open interval of length $4^{-n}$, the total removed is $\sum_{n\ge1}2^{n-1}/4^n=\tfrac12$. What remains contains no interval, yet it has length $\tfrac12$.

The idea of length used here is made precise by the [Lebesgue measure](../measure-theory/lebesgue-measure.md). The set $C$ is also made of two copies of itself reduced by a factor of three, which leads to the notion of *Hausdorff dimension*: for $C$ it equals $\ln2/\ln3\approx0.631$.
