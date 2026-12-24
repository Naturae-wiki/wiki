---
id: calculus/series/infinite-series
title: "Infinite series"
summary: "Sums of infinitely many terms as limits of partial sums, with the geometric and harmonic series."
prerequisites: [calculus/limits-and-continuity/limits-of-sequences]
tags: [series, limits, convergence]
aliases: [Serie numeriche, Serie geometrica, Serie armonica]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Basic Analysis: Introduction to Real Analysis, section 2.5: Series"
    author: "Jiří Lebl"
    url: "https://github.com/jirilebl/ra"
    license: "CC-BY-SA-4.0"
    note: "File ch-seq-ser.tex: partial sums, geometric series, tails, terms of a convergent series, harmonic series, linearity, nonnegative terms."
---

Walk half the way to a wall, then half of what is left, then half again. The steps are infinitely many, but the total distance is clearly the distance to the wall. An infinite sum can therefore make sense. We cannot perform infinitely many additions, though, so its meaning must be fixed by a definition: add the terms one at a time, write down the running totals, and see whether the totals approach a number.

## Partial sums and convergence

Let $a_1,a_2,a_3,\dots$ be real numbers. The **partial sums** of the series $\sum_{n=1}^\infty a_n$ are

$$
s_N=\sum_{n=1}^Na_n=a_1+a_2+\dots+a_N .
$$

The series **converges** if the [sequence](../limits-and-continuity/limits-of-sequences.md) $s_N$ has a finite limit $s$, and then $s$ is called its **sum**, written $\sum_{n=1}^\infty a_n=s$. Otherwise the series **diverges**, and it has no sum in this sense.

Two sequences are in play and must be kept apart: the terms $a_n$ and the partial sums $s_N$. Convergence of the series is a statement about the second.

Three properties follow at once from the limits of sequences.

- **Linearity.** If $\sum a_n=s$ and $\sum b_n=t$, then $\sum(\alpha a_n+\beta b_n)=\alpha s+\beta t$ for all real $\alpha,\beta$, because the same identity holds for the partial sums.
- **Tails.** Changing, adding or removing finitely many terms does not affect convergence, since from some point on it shifts the partial sums by a constant. It may well change the sum.
- **Nonnegative terms.** If $a_n\ge0$ for all $n$, the partial sums increase, so the series converges exactly when they are bounded above.

## The geometric series

In a geometric series each term is a fixed multiple $r$ of the one before. Let $s_N=1+r+r^2+\dots+r^N$. Multiplying by $r$ shifts every term one place, so the difference $s_N-rs_N$ keeps only the first and the last:

$$
(1-r)s_N=1-r^{N+1},\qquad\text{so}\qquad s_N=\frac{1-r^{N+1}}{1-r}\quad(r\ne1).
$$

If $|r|<1$, then $r^{N+1}\to0$ and

$$
\sum_{n=0}^\infty r^n=\frac1{1-r}\qquad(|r|<1).
$$

If $|r|\ge1$ the terms satisfy $|r^n|\ge1$, and the test in the next section shows that the series diverges.

**A repeating decimal.** The number $0.363636\ldots$ means $\sum_{n=1}^\infty36/100^n$. Its first term is $36/100$ and its ratio is $1/100$, so it equals

$$
\frac{36/100}{1-1/100}=\frac{36}{99}=\frac4{11}.
$$

Dividing $4$ by $11$ gives back $0.3636\ldots$, as it should.

**An alternating example.** With first term $3$ and ratio $-2/5$ the sum is $3/(1+2/5)=15/7\approx2.1429$. The first five terms, $3-1.2+0.48-0.192+0.0768$, add up to $2.1648$. The error is about $0.0219$, equal to $\tfrac{15}7\left(\tfrac25\right)^5$, as the exact formula for $s_N$ predicts.

## A necessary condition

**Theorem.** If $\sum a_n$ converges, then $a_n\to0$.

**Proof.** For $n\ge2$ we have $a_n=s_n-s_{n-1}$. If $s_n\to s$, then also $s_{n-1}\to s$, and $a_n\to s-s=0$. $\blacksquare$

The useful form is the contrapositive: if the terms do not tend to $0$, the series diverges. This settles the geometric series with $|r|\ge1$, and $\sum\frac{n}{2n+1}$, whose terms tend to $\tfrac12$.

The theorem does not say that terms tending to $0$ guarantee convergence. The next series is the standard warning.

## The harmonic series

The series $\sum_{n=1}^\infty\frac1n$ has terms that tend to $0$, and it diverges. Group the terms after the first in blocks that end at powers of two:

$$
1+\frac12+\left(\frac13+\frac14\right)+\left(\frac15+\frac16+\frac17+\frac18\right)+\cdots
$$

The $k$-th block runs from $n=2^{k-1}+1$ to $n=2^k$. It has $2^{k-1}$ terms, each at least $1/2^k$, so its sum is at least $\tfrac12$. Writing $H_N$ for the partial sums, $H_{2^k}\ge1+\tfrac k2$. This is unbounded, so $H_N$ has no finite limit.

![Partial sums of three series. The sums of $1/2^n$ quickly approach $1$ and those of $1/n^2$ approach $\pi^2/6\approx1.645$ (dashed); those of $1/n$ keep growing, more and more slowly.](../../../figures/calculus/series/partial-sums-of-three-series.svg)

How slowly does it grow? For $x$ in $[n,n+1]$ we have $\frac1{n+1}\le\frac1x\le\frac1n$, and integrating over that interval gives $\frac1{n+1}\le\ln\frac{n+1}n\le\frac1n$. Adding the right-hand inequalities for $n=1,\dots,N$, and the left-hand ones for $n=1,\dots,N-1$,

$$
\ln(N+1)\le H_N\le1+\ln N .
$$

A million terms give $H_N\approx14.39$, between the bounds $13.82$ and $14.82$. The sum first exceeds $10$ at $N=12367$. A computer that adds terms and watches for the total to settle could easily be fooled: numerical evidence alone does not prove convergence.

## Telescoping series

Sometimes each term is a difference $a_n=b_n-b_{n+1}$. Then neighbouring terms cancel and $s_N=b_1-b_{N+1}$, so the series converges exactly when $b_n$ does. For instance

$$
\sum_{n=1}^\infty\frac1{n(n+1)}=\sum_{n=1}^\infty\left(\frac1n-\frac1{n+1}\right)=\lim_{N\to\infty}\left(1-\frac1{N+1}\right)=1 .
$$

This also controls a series that does not telescope. For $n\ge2$ we have $\frac1{n^2}\le\frac1{(n-1)n}$, so the partial sums of $\sum\frac1{n^2}$ are at most $1+1=2$. They increase and are bounded, hence the series converges, to a number not greater than $2$. Its exact value, $\pi^2/6$, needs other tools, such as [Fourier series](../../analysis/fourier-analysis-and-transforms/fourier-series.md).

## Common mistakes and where this leads

- **Confusing terms and sums.** For $\sum1/2^n$, starting at $n=1$, the terms tend to $0$ and the partial sums tend to $1$.
- **Using a formula outside its range.** At $r=2$ the expression $1/(1-r)$ equals $-1$, but $1+2+4+\cdots$ diverges. The algebra that produces $-1$ assumes that a sum exists.
- **Inserting or removing brackets freely.** In a convergent series brackets may be inserted, because the new partial sums are a subsequence of the old ones. Removing them can fail: $(1-1)+(1-1)+\cdots$ is $0$, whereas $1-1+1-1+\cdots$ has partial sums $1,0,1,0,\dots$ and diverges.
- **Splitting a sum into divergent parts.** In the telescoping example, $\sum\frac1n-\sum\frac1{n+1}$ has no meaning, although the series of differences converges. Linearity needs both series to converge.
- **Reordering.** The order of the terms can matter when the signs vary; see [absolute and conditional convergence](absolute-and-conditional-convergence.md).

There is one more criterion that needs no candidate for the sum. A sequence of real numbers converges exactly when it is a Cauchy sequence. For partial sums this says: $\sum a_n$ converges if and only if for every $\varepsilon>0$ there is an $M$ such that $|a_{n+1}+\dots+a_k|<\varepsilon$ whenever $k>n\ge M$. In words, every block of terms far enough along has a small sum, however long the block. The harmonic series violates it, since the blocks from $2^{k-1}+1$ to $2^k$ never drop below $\tfrac12$. The necessary condition $a_n\to0$ is the special case of blocks with a single term.

Exact sums are the exception. Usually we first ask whether a series converges, using the [convergence tests](convergence-tests.md), and then estimate the sum numerically. Replacing the fixed ratio $r$ by a variable $x$ and allowing coefficients leads to [power series](power-series.md), and through them to the representation of functions by their [Taylor series](taylor-series.md).
