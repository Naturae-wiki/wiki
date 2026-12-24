---
id: real-analysis/metric-spaces/compact-metric-spaces
title: "Compact metric spaces"
summary: "Spaces where every sequence has a convergent subsequence, equivalent forms and the Heine-Borel theorem."
prerequisites: [real-analysis/metric-spaces/complete-metric-spaces]
tags: [metric-spaces, compactness, heine-borel, total-boundedness]
aliases: [Spazi metrici compatti, Teorema di Heine-Borel, Compattezza per successioni]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Basic Analysis: Introduction to Real Analysis"
    author: "J. Lebl"
    url: "https://github.com/jirilebl/ra"
    license: "CC-BY-SA-4.0"
    note: "ch-metric.tex, section Completeness and compactness: Lebesgue covering lemma, open covers and sequences, Heine-Borel theorem"
  - title: "An Infinitely Large Napkin"
    author: "E. Chen"
    url: "https://github.com/vEnhance/napkin"
    license: "CC-BY-SA-4.0"
    note: "tex/topology/metric-prop.tex: total boundedness, and its link with Cauchy subsequences and compactness"
---

In a set of real numbers, a sequence can avoid having any convergent subsequence in two ways: its terms can run off to infinity, or they can close in on points that are missing from the set. In a closed bounded interval neither is possible, and however wildly a sequence jumps about, infinitely many of its terms must pile up near some point of the interval. Compact spaces are those that keep this property. They behave in many respects like finite sets: a continuous function on them reaches a maximum, and conditions that hold near each point can often be made to hold with one constant for all points.

## Three descriptions of the same property

Let $(X,d)$ be a [metric space](metric-spaces.md), with open balls $B(p,r)$.

- $X$ is **sequentially compact** if every sequence in $X$ has a subsequence that converges to a point of $X$.
- $X$ is **compact** if from every family of open sets whose union is $X$ (an open cover) one can extract finitely many that still cover $X$.
- $X$ is **totally bounded** if for every $\varepsilon>0$ it is the union of finitely many balls of radius $\varepsilon$.

A subset $K\subset X$ is called compact if it is compact as a metric space with the distance of $X$.

**Theorem.** *For a metric space $X$ the following are equivalent: (a) $X$ is compact; (b) $X$ is sequentially compact; (c) $X$ is [complete](complete-metric-spaces.md) and totally bounded.*

For general [topological spaces](../../topology/general-topology/compactness.md) the first two notions can differ; the distance is what ties them together.

## Proof of the equivalence

We may assume that $X$ is not empty.

**(a)⇒(b).** Let $(x_n)$ be a sequence in $X$. Suppose every $x\in X$ had a ball $B(x,r_x)$ containing $x_n$ for only finitely many indices $n$. Finitely many of these balls cover $X$, so only finitely many indices would exist, which is absurd. So there is $x\in X$ such that every ball around $x$ contains $x_n$ for infinitely many $n$. Choose $n_1$ with $x_{n_1}\in B(x,1)$, then $n_2>n_1$ with $x_{n_2}\in B(x,\frac12)$, and in general $n_j>n_{j-1}$ with $x_{n_j}\in B(x,\frac1j)$. Then $x_{n_j}\to x$.

**(b)⇒(c).** *Complete:* a Cauchy sequence has a convergent subsequence by (b), and then the whole sequence converges to the same point. *Totally bounded:* suppose for some $\varepsilon>0$ no finite set of balls of radius $\varepsilon$ covers $X$. Pick $x_1$, then $x_2\notin B(x_1,\varepsilon)$, then $x_3\notin B(x_1,\varepsilon)\cup B(x_2,\varepsilon)$, and so on. All the distances satisfy $d(x_n,x_m)\ge\varepsilon$ for $n\neq m$, so no subsequence is Cauchy, and none converges. This contradicts (b).

**(c)⇒(b).** Let $(x_n)$ be a sequence. Finitely many balls of radius $1$ cover $X$, so one of them contains $x_n$ for an infinite set $I_1$ of indices. Finitely many balls of radius $\frac12$ cover $X$, so one of them contains $x_n$ for all $n$ in an infinite set $I_2\subset I_1$. Continuing with radii $\frac1j$ we get infinite sets $I_1\supset I_2\supset\cdots$. Choose $n_j\in I_j$ with $n_1<n_2<\cdots$. For $i,k\ge j$ the points $x_{n_i},x_{n_k}$ lie in one ball of radius $\frac1j$, so their distance is less than $\frac2j$. The subsequence is Cauchy, and it converges because $X$ is complete.

**(b)⇒(a).** Let $(U_\lambda)$ be an open cover.

*Step 1: there is $\delta>0$ such that each ball $B(x,\delta)$ is contained in some $U_\lambda$.* If not, for each $n$ there is $x_n$ with $B(x_n,\frac1n)$ not contained in any $U_\lambda$. By (b) a subsequence converges to some $x$, and $x\in U_\lambda$ for some $\lambda$, so $B(x,r)\subset U_\lambda$ for some $r>0$. Take an index $n$ of the subsequence with $\frac1n<\frac r2$ and $d(x_n,x)<\frac r2$. Then $B(x_n,\frac1n)\subset B(x,r)\subset U_\lambda$, a contradiction.

*Step 2.* We have already shown that (b) gives total boundedness, so finitely many balls of radius $\delta$ cover $X$. Each lies in one $U_\lambda$, and these finitely many $U_\lambda$ cover $X$. $\square$

## The Heine-Borel theorem

**Theorem.** *A subset $K$ of $\mathbb R^n$ with the Euclidean distance is compact if and only if it is closed and bounded.*

*Proof.* Let $K$ be compact. By (c) it is complete, hence closed in $\mathbb R^n$. It is also covered by finitely many balls of radius $1$, so it is bounded.

Let $K$ be closed and bounded. A closed subset of the complete space $\mathbb R^n$ is complete. For total boundedness, put $K$ in a cube of side $L$ and cut the cube into $N^n$ equal cubes of side $L/N$. Two points of a small cube have distance at most $\sqrt n\,L/N$. Given $\varepsilon$, choose $N$ so that this is less than $\varepsilon$, and for each small cube that meets $K$ pick a point of $K$ in it. The balls of radius $\varepsilon$ around these finitely many points cover $K$. By (c), $K$ is compact. $\square$

In dimension one this contains the Bolzano-Weierstrass theorem: a bounded sequence of [real numbers](../../calculus/functions-and-numbers/real-numbers.md) lies in some $[a,b]$, so it has a convergent subsequence.

## Worked example: counting balls

How many balls of radius $\varepsilon=0.25$ are enough for the unit square $[0,1]^2$? Cut it into $N^2$ squares and put a ball at the centre of each. The points of a small square farthest from its centre are the corners, at distance $\frac{\sqrt2}{2N}$. We need $\frac{\sqrt2}{2N}<0.25$, that is $N>2.83$. With $N=3$ the distance is $0.236$, so $9$ balls suffice. (We do not claim that $9$ is the smallest number.)

![The unit square covered by nine discs of radius 0.25, centred in a 3 by 3 grid. The corners of each small square are at distance 0.236 from its centre.](../../../figures/real-analysis/metric-spaces/finite-net-of-the-square.svg)

Now take the space $C([0,1])$ of continuous functions with $d_\infty(f,g)=\max|f-g|$, and in it the closed ball $D=\{f:|f(t)|\le1\text{ for all }t\}$. For $n\ge1$ let $g_n$ be a triangular spike of height $1$ on the interval $[\frac1{n+1},\frac1n]$, zero elsewhere. These intervals overlap at most at endpoints, so where one spike reaches $1$ the others vanish, and

$$
d_\infty(g_n,g_m)=1\qquad(n\neq m).
$$

A ball of radius $\frac12$ contains at most one $g_n$, since two points in it have distance less than $1$. So no finite number of such balls covers $D$. The set $D$ is closed and bounded, and the space is complete, but $D$ is not compact: Heine-Borel does not carry over to this space. The right condition for functions is given by the [Arzelà-Ascoli theorem](arzela-ascoli-theorem.md).

## Continuous functions on compact spaces

**Theorem.** *Let $X$ be a nonempty compact metric space and $f\colon X\to\mathbb R$ continuous. Then $f$ has a maximum and a minimum, and $f$ is uniformly continuous.*

*Proof.* Let $M=\sup f$, possibly $+\infty$, and choose $x_n$ with $f(x_n)\to M$. A subsequence $x_{n_j}$ converges to some $x\in X$, and by continuity $f(x)=\lim f(x_{n_j})=M$. So $M$ is finite and is attained. For the minimum use $-f$.

If $f$ were not uniformly continuous, there would be $\varepsilon>0$ and points with $d(x_n,y_n)<\frac1n$ and $|f(x_n)-f(y_n)|\ge\varepsilon$. A subsequence $x_{n_j}$ converges to some $x$, and then $y_{n_j}\to x$ too. So $f(x_{n_j})-f(y_{n_j})\to f(x)-f(x)=0$, a contradiction. $\square$

Compactness matters: on $(0,1]$, which is bounded but not closed in $\mathbb R$, the function $1/x$ is continuous, has no maximum and is not uniformly continuous.

## Common mistakes and where this leads

- **Using "closed and bounded" outside $\mathbb R^n$.** It is necessary for compactness in any metric space, but not sufficient, as the spikes show. Even the set $(0,1)$, seen as a space in itself, is closed in itself and bounded, and not compact.
- **Finding one finite cover.** Every space has the finite cover $\{X\}$. Compactness is about extracting a finite cover from *each* open cover.
- **Expecting the whole sequence to converge.** In $[-1,1]$ the sequence $(-1)^n$ has convergent subsequences, but it diverges.

Compactness is the usual tool for proving that a minimum exists, and in one dimension it gives the [extreme value theorem](../../calculus/limits-and-continuity/intermediate-and-extreme-value-theorems.md). The [Cantor set](cantor-set.md) is a compact set of a surprising shape.
