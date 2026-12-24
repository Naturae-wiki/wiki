---
id: real-analysis/measure-theory/lebesgue-measure
title: "Lebesgue measure"
summary: "Length, area and volume extended to very general sets, and a set that has none."
prerequisites: [real-analysis/measure-theory/measures-and-sigma-algebras, calculus/functions-and-numbers/real-numbers]
tags: [measure-theory, real-analysis, lebesgue-measure]
aliases: [misura di Lebesgue, misura esterna, insieme di Vitali]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "An Infinitely Large Napkin, chapter Constructing the Borel and Lebesgue measure"
    author: "Evan Chen"
    url: "https://github.com/vEnhance/napkin/blob/main/tex/measure/caratheodory.tex"
    license: "CC-BY-SA-4.0"
    note: "Checked outer measure, the Carathéodory condition and theorem, completeness, the open-set criterion and the Cantor set."
  - title: "An Infinitely Large Napkin, chapter Measure spaces"
    author: "Evan Chen"
    url: "https://github.com/vEnhance/napkin/blob/main/tex/measure/measure-space.tex"
    license: "CC-BY-SA-4.0"
    note: "Checked the argument, given there on the circle, that a set of representatives modulo rational shifts has no measure."
---

Everybody agrees on the length of an interval. What is the length of the set of rational numbers, or of what remains of a segment after infinitely many holes have been cut in it? The idea of Lebesgue measure is to cover the set with intervals, add up their lengths, and make the covering as economical as possible. This gives a number for every set. For a huge family of sets, including all those met in ordinary analysis, the number behaves exactly as a length should. For some strange sets it does not, and nothing can be done to repair them.

## Covering from outside

For an interval $I$ with endpoints $a \le b$, let $\ell(I) = b - a$. The **outer measure** of a set $E \subseteq \mathbb{R}$ is

$$
\lambda^*(E) = \inf \Bigl\{ \sum_{n=1}^{\infty} \ell(I_n) \; : \; E \subseteq \bigcup_{n=1}^{\infty} I_n, \ I_n \text{ bounded intervals} \Bigr\}.
$$

It is a number in $[0, +\infty]$; the infimum exists by the completeness of the [real numbers](../../calculus/functions-and-numbers/real-numbers.md). In $\mathbb{R}^d$ intervals are replaced by boxes, and length by the product of the sides.

Three facts follow quickly. First, $E \subseteq F$ implies $\lambda^*(E) \le \lambda^*(F)$, since a cover of $F$ also covers $E$. Second, $\lambda^*(E + t) = \lambda^*(E)$ for every shift $t$, since shifting a cover does not change lengths. Third, outer measure is **countably subadditive**:

$$
\lambda^* \Bigl( \bigcup_k E_k \Bigr) \le \sum_k \lambda^*(E_k).
$$

To prove the third, assume the right side is finite, fix $\varepsilon > 0$ and cover each $E_k$ by intervals of total length at most $\lambda^*(E_k) + \varepsilon / 2^k$. All these intervals together form a countable cover of the union, with total length at most $\sum_k \lambda^*(E_k) + \varepsilon$. Now let $\varepsilon \to 0$.

**Theorem.** $\lambda^*([a, b]) = b - a$.

*Proof.* The interval covers itself, so $\lambda^*([a,b]) \le b - a$. For the other inequality take any cover by intervals $I_n$, fix $\varepsilon > 0$, and enlarge each $I_n$ to an open interval $J_n$ of length $\ell(I_n) + \varepsilon/2^n$. Since $[a, b]$ is [compact](../../topology/general-topology/compactness.md), finitely many $J_n$ still cover it. Among these choose $(a_1, b_1)$ containing $a$. If $b_1 \le b$, then $b_1 \in [a, b]$ lies in another of them, $(a_2, b_2)$, with $a_2 < b_1 < b_2$. Continue in this way. The right endpoints increase strictly and there are finitely many intervals, so the process stops at some $b_k > b$. Then

$$
\sum_n \ell(J_n) \ge \sum_{i=1}^{k} (b_i - a_i) = b_k - a_1 + \sum_{i=1}^{k-1} (b_i - a_{i+1}) > b_k - a_1 > b - a
$$

if $k \ge 2$, because every $b_i - a_{i+1}$ is positive; if $k = 1$ the sum is $b_1 - a_1 > b - a$ directly. So $\sum_n \ell(I_n) + \varepsilon > b - a$ for every $\varepsilon > 0$, and $\sum_n \ell(I_n) \ge b - a$. $\blacksquare$

## Measurable sets

Outer measure is defined for all sets, but it is only subadditive. We keep the sets that split every other set cleanly. A set $A$ is **Lebesgue measurable** if

$$
\lambda^*(E) = \lambda^*(E \cap A) + \lambda^*(E \setminus A) \qquad \text{for every } E \subseteq \mathbb{R}.
$$

The main theorem, due to Carathéodory, says that the measurable sets form a sigma-algebra $\mathcal{L}$, that $\lambda = \lambda^*$ restricted to $\mathcal{L}$ is a [measure](measures-and-sigma-algebras.md), and that $\mathcal{L}$ contains the intervals. We do not prove it here. Two consequences are worth stating:

- since $\mathcal{L}$ is a sigma-algebra containing the open intervals, and every open set of $\mathbb{R}$ is a countable union of these, all Borel sets are measurable;
- every set with $\lambda^*(N) = 0$ is measurable. Indeed $\lambda^*(E \cap N) = 0$ and $\lambda^*(E \setminus N) \le \lambda^*(E)$, so the right side of the condition is at most $\lambda^*(E)$, and subadditivity gives the opposite inequality.

There is also a more visual description, again quoted without proof: $A$ is measurable exactly when for every $\varepsilon > 0$ some open set $U \supseteq A$ has $\lambda^*(U \setminus A) < \varepsilon$.

The measure is translation invariant: since $\lambda^*$ is, a shifted copy of a measurable set is again measurable, with the same measure. It also scales: $\lambda(cA) = |c| \, \lambda(A)$ on the line for $c \ne 0$, and $|c|^d$ appears in $\mathbb{R}^d$.

## Two instructive computations

**The rationals have measure zero.** List the rationals as $q_1, q_2, \dots$ and cover $q_n$ by an open interval of length $\varepsilon / 2^n$. The total length is $\varepsilon$, which is arbitrary, so $\lambda(\mathbb{Q}) = 0$. With $\varepsilon = 0.1$ we get an open set containing every rational number and yet of measure at most $0.1$. A set can be dense and tiny.

**Two Cantor-type sets.** Start from $[0, 1]$. At stage $n$, remove from the middle of each of the $2^{n-1}$ remaining intervals an open interval of length $r_n$.

- With $r_n = 3^{-n}$ we get the usual [Cantor set](../metric-spaces/cantor-set.md). The removed length is

$$
\sum_{n=1}^{\infty} \frac{2^{n-1}}{3^n} = \frac{1/3}{1 - 2/3} = 1,
$$

so the set has measure $0$, although it is uncountable.

- With $r_n = 4^{-n}$ the removed length is

$$
\sum_{n=1}^{\infty} \frac{2^{n-1}}{4^n} = \frac{1/4}{1 - 1/2} = \frac12 ,
$$

so the remaining set has measure $1/2$. After three stages the length left is $1 - \frac14 - \frac18 - \frac1{16} = \frac{9}{16} = 0.5625$, already near the limit. Still, this set contains no interval: at stage $n$ there are $2^n$ equal intervals inside $[0, 1]$, each shorter than $2^{-n}$, so no segment of positive length survives all stages.

![Five stages of the two constructions. Left: removing middle pieces of length $3^{-n}$ leaves total length $(2/3)^n$, which tends to 0. Right: removing pieces of length $4^{-n}$ leaves a set of measure $1/2$. The numbers are the lengths left.](../../../figures/real-analysis/measure-theory/thin-and-fat-cantor-sets.svg)

These examples separate three notions that intuition confuses: number of points, density, and length.

## A set with no length

**Theorem (Vitali).** Assuming the [axiom of choice](../../mathematical-logic/set-theory/axiom-of-choice.md), there is a subset of $[0, 1)$ that is not Lebesgue measurable.

*Proof.* Call $x, y \in [0, 1)$ equivalent if $x - y$ is rational. This is an equivalence relation. By the axiom of choice there is a set $V$ containing exactly one element of each class. For $q \in Q = \mathbb{Q} \cap [-1, 1]$ consider the shifted copies $V + q$.

They are disjoint: if $v + q = v' + q'$ with $v, v' \in V$, then $v - v'$ is rational, so $v$ and $v'$ are equivalent, hence $v = v'$ and $q = q'$. They cover $[0, 1)$: a point $x$ is equivalent to some $v \in V$, and $q = x - v$ is rational with $|q| < 1$. Finally, each copy lies in $[-1, 2)$. So

$$
[0, 1) \subseteq \bigcup_{q \in Q} (V + q) \subseteq [-1, 2).
$$

Suppose $V$ were measurable, with $\lambda(V) = m$. Every copy has measure $m$ by translation invariance, and countable additivity gives

$$
1 \le \sum_{q \in Q} m \le 3 .
$$

If $m = 0$ the sum is $0$; if $m > 0$ it is $+\infty$. Neither lies between $1$ and $3$, a contradiction. $\blacksquare$

Besides the axiom of choice, the proof used just translation invariance, countable additivity and the measure of intervals. So, granting that axiom, no measure defined on *all* subsets of the line can have these three properties: the fault does not lie with the particular construction.

## Common mistakes

- **Using finite covers.** If only finitely many intervals were allowed, the rationals in $[0, 1]$ would get size $1$: a finite union of closed intervals containing them is closed, and therefore contains all of $[0, 1]$.
- **"Measure zero means countable."** Countable sets are null, but the Cantor set is null and uncountable.
- **"Positive measure means containing an interval."** The second Cantor-type set above is a counterexample.
- **Confusing Borel and Lebesgue sets.** Every Borel set is Lebesgue measurable, but not conversely. A Lebesgue measurable set differs from a Borel set by a null set.

## Where it leads

With lengths of general sets available, one can define which functions are [measurable](measurable-functions.md) and then the [Lebesgue integral](lebesgue-integral.md), where a set such as $\{x : f(x) > a\}$ needs a length even when it is not a union of a few intervals. Covering with sets of small diameter, and raising the diameter to a power, leads to *Hausdorff measure and dimension*.
