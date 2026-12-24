---
id: calculus/limits-and-continuity/limits-of-sequences
title: "Limits of sequences"
summary: "What it means for a list of numbers to approach a value, monotone and Cauchy sequences, and Bolzano-Weierstrass."
prerequisites: [calculus/functions-and-numbers/real-numbers]
tags: [sequences, limits]
aliases: ["Limiti di successioni", "Successioni numeriche"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Basic Analysis: Introduction to Real Analysis"
    author: "Jiří Lebl"
    url: "https://github.com/jirilebl/ra"
    license: "CC-BY-SA-4.0"
    note: "Chapter on sequences and series (ch-seq-ser.tex): monotone convergence, Bolzano-Weierstrass, Cauchy sequences, iteration for the square root of 2."
---

A sequence is an endless list of numbers, one for each positive integer. It has a limit when its terms settle down near one value: whatever tolerance somebody demands, from some point of the list onwards every term lies within that tolerance. The first million terms do not matter, and the limit itself need not appear in the list. What matters is that the promise can be kept for each tolerance, however small, and kept forever after.

## The definition

A sequence of real numbers $x_1, x_2, x_3, \dots$ **converges** to the real number $L$ if for every $\varepsilon > 0$ there is a positive integer $N$ such that

$$
|x_n - L| < \varepsilon \qquad \text{for all } n \ge N.
$$

We then write $\lim_{n\to\infty} x_n = L$, or $x_n \to L$. The integer $N$ usually depends on $\varepsilon$: a tighter tolerance needs a longer wait. A sequence with no real limit **diverges**. In particular, a sequence that grows beyond every bound, such as $x_n = n$, diverges; one also writes $x_n \to \infty$, but this only describes how it diverges, since $\infty$ is not a real number.

The order of the quantifiers is essential. First comes $\varepsilon$, then an $N$ that may depend on it. Asking for a single $N$ good for every $\varepsilon$ would force all terms from $N$ on to be equal to $L$.

**The limit is unique.** Suppose $x_n \to L$ and $x_n \to M$ with $L \ne M$. Take $\varepsilon = |L-M|/2 > 0$. For $n$ large enough both $|x_n - L| < \varepsilon$ and $|x_n - M| < \varepsilon$ hold, so by the triangle inequality

$$
|L - M| \le |L - x_n| + |x_n - M| < 2\varepsilon = |L-M|,
$$

which is impossible.

**A convergent sequence is bounded.** With $\varepsilon = 1$ there is an $N$ such that $|x_n| < |L| + 1$ for $n \ge N$. The finitely many earlier terms have a largest absolute value, so the larger of that value and $|L|+1$ bounds the whole sequence. The converse fails: $x_n = (-1)^n$ is bounded and divergent, because consecutive terms are $2$ apart and cannot both lie within $1$ of the same number.

## A worked example

Let $x_n = \dfrac{3n+1}{n+2}$. Dividing above and below by $n$ suggests the limit $3$. To prove it, compute the distance exactly:

$$
|x_n - 3| = \left| \frac{3n + 1 - 3n - 6}{n+2} \right| = \frac{5}{n+2}.
$$

This is less than $\varepsilon$ exactly when $n > 5/\varepsilon - 2$, so any positive integer $N$ larger than $5/\varepsilon - 2$ works. For $\varepsilon = 0.5$ the condition is $n > 8$, so $N = 9$; for $\varepsilon = 0.01$ it is $n > 498$, so $N = 499$. As a check, $x_{498} = 1495/500 = 2.99$ misses the tolerance $0.01$ by a hair, since its distance equals $0.01$, while $x_{499} \approx 2.99002$ is inside.

![The terms of the worked example. For tolerance $\varepsilon = 0.5$ the terms from $n = 9$ on (blue) lie strictly inside the band around the limit $3$; the first eight (red) do not.](../../../figures/calculus/limits-and-continuity/sequence-limit-band.svg)

In practice one combines known limits. If $x_n \to L$ and $y_n \to M$, then $x_n + y_n \to L + M$ and $x_n y_n \to LM$, and $x_n / y_n \to L/M$ provided $M \ne 0$ (then $y_n \ne 0$ for all large $n$, and the quotient is considered for those $n$). The quotient rule is quoted here without proof. The sum shows the pattern: given $\varepsilon$, make each error less than $\varepsilon/2$ and use the triangle inequality. For the product, write

$$
x_n y_n - LM = x_n (y_n - M) + M (x_n - L).
$$

Since $|x_n| \le B$ for some $B > 0$, the right side is at most $B|y_n - M| + |M|\,|x_n - L|$ in absolute value, and both terms become as small as we like.

## Monotone sequences

The definition needs a candidate $L$. The next theorem produces a limit without knowing it in advance, using the least upper bound property of the [real numbers](../functions-and-numbers/real-numbers.md).

**Theorem (monotone convergence).** If $x_n \le x_{n+1}$ for all $n$ and the sequence is bounded above, then it converges to $s = \sup\{x_n\}$.

*Proof.* Let $\varepsilon > 0$. Since $s$ is the least upper bound, $s - \varepsilon$ is not an upper bound, so some term satisfies $x_N > s - \varepsilon$. For $n \ge N$ the sequence has not decreased, hence

$$
s - \varepsilon < x_N \le x_n \le s,
$$

and $|x_n - s| < \varepsilon$. $\blacksquare$

Changing signs gives the version for decreasing sequences bounded below.

**Example: computing the square root of two.** Let $x_1 = 2$ and $x_{n+1} = \tfrac12\left(x_n + \tfrac{2}{x_n}\right)$. All terms are positive, and

$$
x_{n+1}^2 - 2 = \frac{1}{4}\left(x_n - \frac{2}{x_n}\right)^2 \ge 0, \qquad
x_n - x_{n+1} = \frac{x_n^2 - 2}{2x_n} \ge 0.
$$

As $x_1^2 = 4 \ge 2$ too, the sequence decreases and stays above $\sqrt2$, so it converges to some $L \ge \sqrt 2$. Taking limits on both sides of the recursion gives $L = \tfrac12(L + 2/L)$, that is $L^2 = 2$ and $L = \sqrt2$. The terms are $2,\ 1.5,\ 1.41667,\ 1.414216,\dots$, with errors about $0.59$, $0.086$, $0.0025$ and $0.0000021$. This is Newton's method, treated in [root finding](../../numerical-analysis/core-algorithms/root-finding.md).

## Bolzano-Weierstrass

A bounded sequence may diverge, but part of it always settles. A **subsequence** keeps infinitely many terms in their original order: $x_{n_1}, x_{n_2}, \dots$ with $n_1 < n_2 < \dots$.

**Theorem (Bolzano-Weierstrass).** Every bounded sequence of real numbers has a convergent subsequence.

*Proof.* Call the index $n$ a *peak* if $x_m \le x_n$ for every $m \ge n$. There are two cases.

- There are infinitely many peaks $n_1 < n_2 < \dots$. Then $x_{n_1} \ge x_{n_2} \ge \dots$, a decreasing subsequence.
- There are finitely many peaks. Choose $n_1$ beyond the last one (any $n_1$ if there are none). It is not a peak, so there is $n_2 > n_1$ with $x_{n_2} > x_{n_1}$. Again $n_2$ is not a peak, and continuing in this way gives an increasing subsequence.

In both cases we have a monotone bounded subsequence, which converges by the previous theorem. $\blacksquare$

For $(-1)^n$ the even-numbered terms converge to $1$ and the odd-numbered ones to $-1$. Boundedness cannot be dropped: no subsequence of $x_n = n$ converges, since each is unbounded.

## Cauchy sequences

A sequence is **Cauchy** if for every $\varepsilon > 0$ there is an $N$ with $|x_n - x_m| < \varepsilon$ for all $n, m \ge N$. The terms get close to each other, and no limit is mentioned.

**Theorem.** A sequence of real numbers converges if and only if it is Cauchy.

*Proof.* If $x_n \to L$, choose $N$ so that $|x_n - L| < \varepsilon/2$ for $n \ge N$; then $|x_n - x_m| \le |x_n - L| + |L - x_m| < \varepsilon$ for $n, m \ge N$.

Conversely, let the sequence be Cauchy. Taking $\varepsilon = 1$ shows that all terms from some index $N_1$ on lie within $1$ of $x_{N_1}$, so the sequence is bounded. By Bolzano-Weierstrass a subsequence $x_{n_k}$ converges to some $L$. Given $\varepsilon$, choose $N$ such that $|x_n - x_m| < \varepsilon/2$ for $n, m \ge N$, then choose $k$ with $n_k \ge N$ and $|x_{n_k} - L| < \varepsilon/2$. For every $n \ge N$,

$$
|x_n - L| \le |x_n - x_{n_k}| + |x_{n_k} - L| < \varepsilon. \qquad \blacksquare
$$

The theorem depends on having all the reals. The iterates for $\sqrt 2$ above are all rational and form a Cauchy sequence, but within the rational numbers they have no limit.

## Common mistakes

- **Comparing neighbours only.** Having $x_{n+1} - x_n \to 0$ is weaker than being Cauchy. The sums $1 + \tfrac12 + \dots + \tfrac1n$ have steps tending to zero and yet grow without bound, as shown in [infinite series](../series/infinite-series.md).
- **Keeping strict inequalities.** If $x_n > 0$ for all $n$, the limit satisfies $L \ge 0$, not $L > 0$: consider $1/n$.
- **Taking the limit of a recursion before proving it exists.** With $x_1 = 1$ and $x_{n+1} = 2x_n + 1$, the equation $L = 2L + 1$ gives $L = -1$, but the sequence $1, 3, 7, 15, \dots$ diverges.

Sequences are the tool with which [limits of functions](limits-of-functions.md) are handled, and Bolzano-Weierstrass is the engine behind the [extreme value theorem](intermediate-and-extreme-value-theorems.md). The Cauchy condition makes sense wherever there is a distance, which leads to [complete metric spaces](../../real-analysis/metric-spaces/complete-metric-spaces.md).
