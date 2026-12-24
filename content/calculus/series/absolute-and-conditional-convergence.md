---
id: calculus/series/absolute-and-conditional-convergence
title: "Absolute and conditional convergence"
summary: "Why some convergent series can be rearranged freely and others can be rearranged to give any sum."
prerequisites: [calculus/series/convergence-tests]
tags: [calculus, series, convergence]
aliases: [convergenza assoluta e condizionata, convergenza semplice, teorema di riordinamento di Riemann]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Basic Analysis: Introduction to Real Analysis"
    author: "Jiří Lebl"
    url: "https://github.com/jirilebl/ra"
    license: "CC-BY-SA-4.0"
    note: "ch-seq-ser.tex: absolute convergence implies convergence; subsection Rearrangements, with the alternating harmonic series rearranged to any sum."
---

Adding a finite list of numbers gives the same total in any order. For infinitely many numbers this can fail. A series may converge for two quite different reasons: its terms may be so small that their sizes alone have a finite total, or positive and negative terms may cancel each other just well enough. In the first case the order is irrelevant. In the second, the sum is a product of the order as much as of the terms, and by reshuffling the same numbers we can reach any total we like.

## Definitions and the basic implication

A [series](infinite-series.md) $\sum_{n=1}^\infty a_n$ of real numbers **converges absolutely** if $\sum_{n=1}^\infty |a_n|$ converges. It **converges conditionally** if it converges but $\sum |a_n|$ diverges.

**Theorem.** An absolutely convergent series converges, and $\left|\sum a_n\right| \le \sum |a_n|$.

*Proof.* Split each term into its positive and negative part,

$$
a_n^+ = \frac{|a_n| + a_n}{2}, \qquad a_n^- = \frac{|a_n| - a_n}{2}.
$$

Then $a_n^+ = a_n$ when $a_n \ge 0$ and is zero otherwise, while $a_n^- = -a_n$ when $a_n \le 0$ and is zero otherwise. So $0 \le a_n^\pm \le |a_n|$, and both $\sum a_n^+$ and $\sum a_n^-$ converge by the comparison test. Since $a_n = a_n^+ - a_n^-$, the series $\sum a_n$ converges as a difference of two convergent series. The inequality follows from $|a_1 + \dots + a_N| \le |a_1| + \dots + |a_N|$ by letting $N \to \infty$. $\square$

The converse is false. The alternating harmonic series $1 - \tfrac12 + \tfrac13 - \tfrac14 + \cdots$ converges by the alternating series test, one of the usual [convergence tests](convergence-tests.md), and its sum is $\ln 2$. The series of absolute values is the harmonic series, which diverges. So its convergence is conditional.

The same split describes conditional convergence precisely.

**Lemma.** If $\sum a_n$ converges conditionally, then $\sum a_n^+ = \infty$ and $\sum a_n^- = \infty$.

*Proof.* We have $|a_n| = a_n + 2a_n^-$ and $|a_n| = 2a_n^+ - a_n$. If $\sum a_n^-$ converged, the first identity would make $\sum |a_n|$ converge, and if $\sum a_n^+$ converged, the second would. Both contradict the hypothesis. As the terms are nonnegative, divergence means that the partial sums grow beyond every bound. $\square$

A conditionally convergent series thus hides an infinite supply of positive terms and an infinite supply of negative ones, kept in balance by their order.

## Rearranging an absolutely convergent series

A **rearrangement** of $\sum a_n$ is a series $\sum_{k} a_{\sigma(k)}$, where $\sigma$ is a bijection of the positive integers onto themselves: each term is used exactly once, in a new order.

**Theorem.** If $\sum a_n$ converges absolutely with sum $s$, every rearrangement converges absolutely with the same sum $s$.

*Proof.* Let $\varepsilon > 0$. Choose $M$ so that $\sum_{n > M} |a_n| < \varepsilon/2$. Since $\sigma$ is a bijection, there is a $K$ such that $\sigma(1), \dots, \sigma(K)$ include all of $1, \dots, M$. For $N \ge K$ the difference

$$
\sum_{k=1}^N a_{\sigma(k)} - \sum_{n=1}^M a_n
$$

is a finite sum of terms $a_n$ with distinct indices $n > M$, so its absolute value is less than $\varepsilon/2$. Also $\left|\sum_{n=1}^M a_n - s\right| = \left|\sum_{n>M} a_n\right| < \varepsilon/2$. By the triangle inequality the rearranged partial sum differs from $s$ by less than $\varepsilon$ for all $N \ge K$. Applying the result to $\sum |a_n|$ shows that the rearranged series is absolutely convergent as well. $\square$

*Check.* The series $\sum_{n=0}^\infty (-\tfrac12)^n$ converges absolutely with sum $\frac{1}{1+1/2} = \tfrac23$. Take two positive terms, then one negative term, repeatedly: $1 + \tfrac14 - \tfrac12 + \tfrac1{16} + \tfrac1{64} - \tfrac18 + \cdots$. All positive terms together give $\frac{1}{1-1/4} = \tfrac43$, all negative ones $-\tfrac12\cdot\tfrac43 = -\tfrac23$, and the total is again $\tfrac23$.

## A rearrangement that changes the sum

Now play the same game with the alternating harmonic series: two positive terms, then one negative.

$$
1 + \frac13 - \frac12 + \frac15 + \frac17 - \frac14 + \frac19 + \frac1{11} - \frac16 + \cdots
$$

Let $H_m = 1 + \tfrac12 + \dots + \tfrac1m$. The sum of the first $m$ reciprocals of odd numbers is $O_m = H_{2m} - \tfrac12 H_m$. After $k$ blocks we have used $2k$ odd and $k$ even denominators, so the partial sum is

$$
O_{2k} - \tfrac12 H_k = H_{4k} - \tfrac12 H_{2k} - \tfrac12 H_k .
$$

Use $H_m = \ln m + \gamma + \varepsilon_m$ with $\varepsilon_m \to 0$, where $\gamma$ is Euler's constant. The constants cancel, since $\gamma - \tfrac12\gamma - \tfrac12\gamma = 0$, and so do the terms in $\ln k$. What remains tends to

$$
\ln 4 - \tfrac12 \ln 2 = \tfrac32 \ln 2 \approx 1.039721 .
$$

Partial sums inside a block differ from these by at most two terms that tend to zero, so the whole rearranged series converges to $\tfrac32\ln 2$. In its original order the same series gives $\ln 2 \approx 0.693147$. Numerically, $100\,000$ blocks give $1.039718$.

## Riemann's rearrangement theorem

**Theorem (Riemann).** Let $\sum a_n$ converge conditionally and let $L$ be any real number. Then some rearrangement of $\sum a_n$ converges to $L$.

*Proof.* List the terms $a_n \ge 0$ in their original order as $p_1, p_2, \dots$ and the terms $a_n < 0$ as $-q_1, -q_2, \dots$. By the lemma, $\sum p_i = \sum q_j = \infty$; in particular both lists are infinite. Build the new series greedily: if the current partial sum is at most $L$, append the next unused $p_i$; if it exceeds $L$, append the next unused $-q_j$.

*Every term is used.* If from some point on we only appended positive terms, the partial sums would grow without bound and eventually exceed $L$, forcing a switch. The same argument applies to negative terms. So we switch infinitely often and exhaust both lists.

*The sums converge to* $L$. After the first switch, a partial sum above $L$ either was reached by a step up across $L$ or lies on the descent following such a step. Its distance from $L$ is therefore at most the size of the last term that crossed $L$ upwards. Likewise, below $L$ the distance is at most the size of the last term that crossed downwards. The crossing terms have indices tending to infinity, and $a_n \to 0$ because $\sum a_n$ converges. So the distances tend to zero. $\square$

![Partial sums of the alternating harmonic series in its usual order, which tend to $\ln 2$, and of two greedy rearrangements of the same terms, aimed at $1.5$ and $0.3$.](../../../figures/calculus/series/rearranged-alternating-harmonic.svg)

For $L = 0.3$ the recipe starts $1 - \tfrac12 - \tfrac14 + \tfrac13 - \tfrac16 - \tfrac18 + \tfrac15 - \cdots$, with partial sums $1,\ 0.5,\ 0.25,\ 0.5833,\ 0.4167,\ 0.2917,\ 0.4917, \dots$. After $10\,000$ terms the partial sum is $0.30005$.

Similar recipes make the rearranged series diverge to $+\infty$: for each $j$, append positive terms until the sum exceeds $j$, then a single negative term.

## Common mistakes and where it leads

- Testing $\sum |a_n|$, finding divergence, and declaring $\sum a_n$ divergent. The alternating harmonic series shows that this does not follow. (The ratio and root tests are special: when their limit exceeds one, the terms do not tend to zero, so $\sum a_n$ itself diverges.)
- Thinking that every reordering of a conditionally convergent series changes its sum. Swapping terms in neighbouring pairs, for example, leaves it unchanged; the theorem says that *some* rearrangement reaches $L$.
- Confusing rearranging with grouping. Inserting brackets in a convergent series, without changing the order, is always harmless. Removing brackets is not: $(1-1)+(1-1)+\cdots = 0$, but $1-1+1-1+\cdots$ diverges.

Inside its interval of convergence a [power series](power-series.md) converges absolutely, which is what lets us manipulate it almost like a polynomial. Sums over a set with no natural order, such as all pairs of integers, are safely defined when they converge absolutely. Many [Fourier series](../../analysis/fourier-analysis-and-transforms/fourier-series.md) of functions with jumps converge only conditionally, so there the order of summation is part of the definition.
