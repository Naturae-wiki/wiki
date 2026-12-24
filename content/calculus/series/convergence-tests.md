---
id: calculus/series/convergence-tests
title: "Convergence tests"
summary: "Comparison, ratio, root, integral and alternating tests for deciding whether a series converges."
prerequisites: [calculus/series/infinite-series, calculus/integrals/improper-integrals]
tags: [calculus, series, convergence]
aliases: [criteri di convergenza, criterio del rapporto e della radice, criterio di Leibniz]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Basic Analysis: Introduction to Real Analysis"
    author: "Jiří Lebl"
    url: "https://github.com/jirilebl/ra"
    license: "CC-BY-SA-4.0"
    note: "ch-seq-ser.tex: comparison, p-series, ratio, root and alternating tests. ch-riemann.tex: integral test with its two-sided estimate."
---

Most series have no closed formula for their partial sums, so we cannot find the sum by computing a limit directly. A more modest question often has an easy answer: does the sum exist at all? Convergence tests answer it by looking at the size and sign of the terms. Nearly all of them rest on one idea: measure the unknown series against something already understood, such as a geometric series or an area under a curve. Once convergence is known, a computer can approximate the sum, and some tests even say how large the error is.

Throughout, $\sum a_n$ is a [series](infinite-series.md) of real numbers and $s_N = a_1 + \dots + a_N$ is its partial sum. Two facts are used repeatedly. First, if $a_n$ does not tend to $0$, the series diverges. Second, changing finitely many terms does not affect convergence, so every hypothesis below needs to hold just from some index on. (The value of the sum does change, of course, so error estimates require the hypotheses from the point where we stop.)

## Comparison

**Comparison test.** Let $0 \le a_n \le b_n$ for all $n$. If $\sum b_n$ converges, so does $\sum a_n$; if $\sum a_n$ diverges, so does $\sum b_n$.

*Proof.* Since the terms are nonnegative, the partial sums $s_N$ of $\sum a_n$ increase. If $\sum b_n = B$, then $s_N \le b_1 + \dots + b_N \le B$, and an increasing sequence that is bounded above has a [limit](../limits-and-continuity/limits-of-sequences.md). The second statement is the contrapositive of the first. $\square$

It is often easier to compare growth rates. If $a_n, b_n > 0$ and $a_n/b_n \to c$ with $0 < c < \infty$, then from some index on $\tfrac{c}{2} b_n \le a_n \le 2c\, b_n$, and applying the test twice shows that the two series converge or diverge together. This is the **limit comparison test**. For example, $a_n = \dfrac{n+3}{2n^3-1}$ behaves like $b_n = 1/n^2$: the quotient is $\dfrac{n^3+3n^2}{2n^3-1} \to \tfrac12$. The next section shows that $\sum 1/n^2$ converges, so $\sum a_n$ does too.

## The integral test

**Integral test.** Let $f\colon [1,\infty) \to [0,\infty)$ be decreasing. Then $\sum_{n=1}^\infty f(n)$ converges if and only if the [improper integral](../integrals/improper-integrals.md) $\int_1^\infty f(x)\,\dd x$ converges.

*Proof.* A decreasing function is integrable on bounded intervals. For $n \le x \le n+1$ we have $f(n+1) \le f(x) \le f(n)$, and integrating over this interval of length one gives

$$
f(n+1) \le \int_n^{n+1} f(x)\,\dd x \le f(n).
$$

Adding these inequalities for $n = 1, \dots, N$ yields

$$
\sum_{n=2}^{N+1} f(n) \;\le\; \int_1^{N+1} f(x)\,\dd x \;\le\; \sum_{n=1}^{N} f(n).
$$

All three quantities increase with $N$. If the integral is bounded, the left inequality bounds the partial sums; if the partial sums are bounded, the right inequality bounds the integral. $\square$

![The integral test for $f(x)=1/x$. The tall rectangles have heights $f(1),f(2),\dots$ and cover the area under the curve; the short shaded ones have heights $f(2),f(3),\dots$ and fit below it.](../../../figures/calculus/series/integral-test-rectangles.svg)

With $f(x) = x^{-p}$ and $p > 0$, $p \neq 1$, we get $\int_1^N x^{-p}\,\dd x = \dfrac{N^{1-p}-1}{1-p}$, while for $p=1$ the integral is $\ln N$. It stays bounded exactly when $p > 1$. For $p \le 0$ the terms do not tend to zero. Hence $\sum 1/n^p$ **converges if and only if** $p > 1$.

The same inequalities, started at $N$ or at $N+1$ and continued to infinity, bound the error made by stopping after $N$ terms:

$$
\int_{N+1}^\infty f(x)\,\dd x \;\le\; \sum_{n=N+1}^\infty f(n) \;\le\; \int_N^\infty f(x)\,\dd x .
$$

For $\sum 1/n^2$, the first ten terms add up to $1.549768$. The missing tail lies between $1/11$ and $1/10$, so the sum is between $1.6406$ and $1.6498$. The exact value, $\pi^2/6 \approx 1.644934$, is indeed inside.

## Ratio and root tests

These tests compare $|a_n|$ with a geometric series.

**Ratio test.** Let $a_n \ne 0$ and suppose $L = \lim |a_{n+1}/a_n|$ exists, possibly infinite. If $L < 1$, then $\sum |a_n|$ and $\sum a_n$ converge; if $L > 1$, then $\sum a_n$ diverges.

**Root test.** The same conclusions hold with $L = \lim |a_n|^{1/n}$.

*Proof.* Let $L < 1$ and choose $q$ with $L < q < 1$. In the ratio test there is an $M$ with $|a_{n+1}| \le q|a_n|$ for $n \ge M$; by induction $|a_n| \le |a_M|\,q^{\,n-M}$. In the root test there is an $M$ with $|a_n| \le q^n$ for $n \ge M$. Either way $\sum|a_n|$ is dominated by a convergent geometric series. To pass from $\sum |a_n|$ to $\sum a_n$, note that $0 \le a_n + |a_n| \le 2|a_n|$, so $\sum (a_n + |a_n|)$ converges by comparison, and subtracting $\sum |a_n|$ leaves $\sum a_n$.

If $L > 1$, then from some index on the ratio test gives $|a_{n+1}| > |a_n|$, and the root test gives $|a_n| > 1$. In both cases $a_n$ does not tend to $0$. $\square$

*Example.* For $a_n = n^3/2^n$ the ratio is $\tfrac12\left(1+\tfrac1n\right)^3 \to \tfrac12$, so the series converges. The first terms, $0.5,\ 2,\ 3.375,\ 4,\ 3.906, \dots$, increase up to $n=4$ before the geometric decay wins: the test sees the tail, not the beginning. The sum happens to be exactly $26$.

When $L = 1$ neither test decides. Both $\sum 1/n$ and $\sum 1/n^2$ have $L = 1$, yet the first diverges and the second converges.

## Alternating series

**Alternating series test (Leibniz).** Let $b_1 \ge b_2 \ge \dots \ge 0$ and $b_n \to 0$. Then $\sum_{n=1}^\infty (-1)^{n+1} b_n$ converges to some $s$, and $|s - s_N| \le b_{N+1}$.

*Proof.* We have $s_{2k+2} - s_{2k} = b_{2k+1} - b_{2k+2} \ge 0$ and $s_{2k+1} - s_{2k-1} = -b_{2k} + b_{2k+1} \le 0$. So the even partial sums increase and the odd ones decrease. Also $s_{2k} = s_{2k-1} - b_{2k} \le s_{2k-1}$, hence $s_2 \le s_{2k} \le s_{2k-1} \le s_1$. Both subsequences are monotone and bounded, so they converge, and their limits agree because $s_{2k-1} - s_{2k} = b_{2k} \to 0$. The common limit $s$ lies between any two consecutive partial sums, therefore $|s - s_N| \le |s_{N+1} - s_N| = b_{N+1}$. $\square$

For $1 - \tfrac12 + \tfrac13 - \cdots$ the tenth partial sum is $0.645635$ and the sum is $\ln 2 \approx 0.693147$. The error, $0.0475$, is below the promised $1/11 \approx 0.0909$.

Monotonicity cannot simply be dropped. Take $b_{2k-1} = 2/k$ and $b_{2k} = 1/k$. These tend to zero, but each pair contributes $2/k - 1/k = 1/k$, so the alternating series has partial sums $s_{2K} = 1 + \tfrac12 + \dots + \tfrac1K$ and diverges.

## Choosing a test and avoiding traps

1. Check first whether $a_n \to 0$. If not, the series diverges and you are done.
2. Factorials and powers such as $c^n$ suggest the ratio test; an expression raised to the power $n$ suggests the root test.
3. For quotients of powers of $n$, use limit comparison with $1/n^p$. The ratio test gives $L=1$ there and is wasted effort.
4. Logarithms often call for the integral test. For instance $\int_2^N \frac{\dd x}{x \ln x} = \ln\ln N - \ln\ln 2$ is unbounded, so $\sum_{n \ge 2} \frac{1}{n \ln n}$ diverges, although its first million terms add up to less than $3.5$.

Common mistakes:

- Concluding convergence from $a_n \to 0$. The harmonic series is the standard counterexample.
- Reading $|a_{n+1}/a_n| < 1$ for every $n$ as "ratio less than one". The *limit* must be below one: for $1/n$ every ratio is below one.
- Using comparison on terms of mixed sign. The inequality $-1/n \le 0$ says nothing about convergence of $\sum(-1/n)$.
- Believing that the integral equals the sum. They share convergence, but usually have different values: $\int_1^\infty x^{-2}\,\dd x = 1$, whereas $\sum 1/n^2 \approx 1.645$.

## Where it leads

The alternating harmonic series converges although the series of its absolute values does not. [Absolute and conditional convergence](absolute-and-conditional-convergence.md) explains why this difference matters. Applied to terms $a_n x^n$, the ratio and root tests yield the radius of convergence of a [power series](power-series.md).
