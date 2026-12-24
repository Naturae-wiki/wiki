---
id: real-analysis/measure-theory/convergence-theorems-for-integrals
title: "Convergence theorems for integrals"
summary: "Monotone convergence, Fatou's lemma and dominated convergence: when the limit goes under the integral sign."
prerequisites: [real-analysis/measure-theory/lebesgue-integral]
tags: [measure-theory, real-analysis, integration, limits]
aliases: [teorema della convergenza monotona, lemma di Fatou, teorema della convergenza dominata]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "An Infinitely Large Napkin, chapter Swapping order with Lebesgue integrals"
    author: "Evan Chen"
    url: "https://github.com/vEnhance/napkin/blob/main/tex/measure/swapsum.tex"
    license: "CC-BY-SA-4.0"
    note: "Checked the three statements, the use of Fatou on g plus and minus f_n, and the examples where the exchange fails."
---

Suppose a sequence of functions settles down, point by point, to a limit function. Do the areas under the graphs settle down to the area under the limit? Often they do, but not always: some area can escape, either by concentrating in an ever thinner spike or by spreading out towards infinity. The three theorems on this page say what can be guaranteed. One asks the functions to increase, one accepts a possible loss and tells its direction, and one asks for a fixed integrable ceiling.

## How area can escape

Work with Lebesgue measure on the line. Both sequences below tend to $0$ at every point, and all their integrals equal $1$.

- **Spike.** $f_n = n \, \mathbf{1}_{(0, 1/n)}$. For a fixed $x > 0$, as soon as $n \ge 1/x$ we have $f_n(x) = 0$. But $\int f_n \, \dd x = n \cdot \frac1n = 1$.
- **Spreading.** $f_n = \frac1n \mathbf{1}_{(0, n)}$. The values are at most $\frac1n$, so the convergence is even [uniform](../metric-spaces/uniform-convergence.md). Still $\int f_n \, \dd x = 1$.

In both cases

$$
\int \lim_{n \to \infty} f_n \, \dd x = 0 \ne 1 = \lim_{n \to \infty} \int f_n \, \dd x .
$$

## Monotone convergence

Let $(X, \mathcal{A}, \mu)$ be a measure space. All functions are measurable, and integrals are meant as on the page about the [Lebesgue integral](lebesgue-integral.md).

**Theorem (monotone convergence).** Let $0 \le f_1 \le f_2 \le \cdots$ be [measurable functions](measurable-functions.md) on $X$ with values in $[0, +\infty]$, and let $f(x) = \lim_n f_n(x)$. Then $\int f \, \dd\mu = \lim_n \int f_n \, \dd\mu$, where both sides may be $+\infty$.

*Proof.* The limit $f$ is measurable. The numbers $\int f_n \, \dd\mu$ increase, so they have a limit $I$, and $f_n \le f$ gives $I \le \int f \, \dd\mu$.

For the reverse inequality take a simple function $s = \sum_i c_i \mathbf{1}_{A_i}$ with $0 \le s \le f$ and a number $\alpha$ with $0 < \alpha < 1$. Let

$$
E_n = \{ x : f_n(x) \ge \alpha s(x) \}.
$$

These sets increase with $n$. Their union is $X$: if $s(x) = 0$, then $x \in E_1$; if $s(x) > 0$, then $\alpha s(x) < s(x) \le f(x)$, so $f_n(x) \ge \alpha s(x)$ for large $n$. Now

$$
\int_X f_n \, \dd\mu \ge \int_{E_n} f_n \, \dd\mu \ge \alpha \int_{E_n} s \, \dd\mu = \alpha \sum_i c_i \, \mu(A_i \cap E_n).
$$

For each $i$ the sets $A_i \cap E_n$ increase to $A_i$, so $\mu(A_i \cap E_n) \to \mu(A_i)$ by the continuity from below of [measures](measures-and-sigma-algebras.md). Letting $n \to \infty$ we get $I \ge \alpha \int s \, \dd\mu$. Then let $\alpha \to 1$, and take the supremum over all simple $s \le f$: this gives $I \ge \int f \, \dd\mu$. $\blacksquare$

**Two consequences.** First, the integral is additive on nonnegative functions. Choose simple functions $s_n$ increasing to $f$ and $t_n$ increasing to $g$. Then $s_n + t_n$ increases to $f + g$, additivity holds for simple functions, and the theorem lets us pass to the limit. Second, applying the theorem to partial sums, for $g_k \ge 0$ we can always integrate term by term:

$$
\int \sum_{k=1}^{\infty} g_k \, \dd\mu = \sum_{k=1}^{\infty} \int g_k \, \dd\mu .
$$

## Fatou's lemma

**Lemma (Fatou).** Let $f_1, f_2, \dots$ be measurable functions with values in $[0, +\infty]$. Then

$$
\int \liminf_{n \to \infty} f_n \, \dd\mu \le \liminf_{n \to \infty} \int f_n \, \dd\mu .
$$

*Proof.* Let $g_n = \inf_{k \ge n} f_k$. These functions are nonnegative, increase with $n$, and tend to $\liminf_n f_n$. By monotone convergence $\int \liminf_n f_n \, \dd\mu = \lim_n \int g_n \, \dd\mu$. Since $g_n \le f_n$, we have $\int g_n \, \dd\mu \le \int f_n \, \dd\mu$, and taking the lower limit of both sides gives the claim. $\blacksquare$

No convergence is assumed. In words, for nonnegative functions area can be lost in the limit but not created. The spike shows that the inequality may be strict, $0 < 1$. The lemma is useful precisely when little is known: if all the integrals $\int f_n \, \dd\mu$ are at most $C$ and $f_n \to f$ at every point, then $\int f \, \dd\mu \le C$, with no further check.

## Dominated convergence

**Theorem (dominated convergence).** Let $f_n$ be measurable real functions with $f_n(x) \to f(x)$ for every $x$. Suppose there is an integrable function $g \ge 0$ with $|f_n(x)| \le g(x) < \infty$ for all $n$ and all $x$. Then $f$ is integrable and

$$
\lim_{n \to \infty} \int |f_n - f| \, \dd\mu = 0, \qquad \text{so} \qquad \lim_{n \to \infty} \int f_n \, \dd\mu = \int f \, \dd\mu .
$$

*Proof.* In the limit $|f| \le g$, so $f$ is integrable, and $|f_n - f| \le 2g$. The functions $h_n = 2g - |f_n - f|$ are nonnegative and tend to $2g$. Fatou's lemma gives

$$
\int 2g \, \dd\mu \le \liminf_{n \to \infty} \int \bigl( 2g - |f_n - f| \bigr) \, \dd\mu = \int 2g \, \dd\mu - \limsup_{n \to \infty} \int |f_n - f| \, \dd\mu .
$$

Since $\int 2g \, \dd\mu$ is finite, it can be subtracted from both sides, leaving $\limsup_n \int |f_n - f| \, \dd\mu \le 0$. The quantity is nonnegative, so it tends to $0$. The second statement follows from $\left| \int f_n \, \dd\mu - \int f \, \dd\mu \right| \le \int |f_n - f| \, \dd\mu$. $\blacksquare$

If the hypotheses hold only almost everywhere and $f$ is measurable, the conclusion is the same: redefine all the functions as $0$ on the exceptional null set, which changes no integral.

## Two worked examples

**A limit that gives the exponential.** Compute $\lim_{n \to \infty} \int_0^n \left( 1 - \frac{x}{n} \right)^n \dd x$. Let $f_n(x) = \left( 1 - \frac{x}{n} \right)^n$ for $0 \le x \le n$ and $f_n(x) = 0$ for $x > n$. For each fixed $x$, $f_n(x) \to e^{-x}$. From $1 - t \le e^{-t}$ with $t = x/n$ we get $0 \le f_n(x) \le e^{-x}$, and $e^{-x}$ is integrable on $[0, \infty)$. So the limit is $\int_0^{\infty} e^{-x} \, \dd x = 1$. This can be checked directly: the substitution $u = 1 - x/n$ gives

$$
\int_0^n \Bigl( 1 - \frac{x}{n} \Bigr)^n \dd x = n \int_0^1 u^n \, \dd u = \frac{n}{n+1} ,
$$

which is $0.909$ for $n = 10$ and tends to $1$.

**Convergence that is not uniform.** On $[0, 1]$ let $f_n(x) = \dfrac{nx}{1 + n^2 x^2}$. For every $x$ the limit is $0$, but $f_n(1/n) = \frac12$ for all $n$, so the convergence is not uniform. Since $2nx \le 1 + n^2 x^2$, we have $0 \le f_n \le \frac12$, and the constant $\frac12$ is integrable on $[0, 1]$. So the integrals tend to $0$. Indeed

$$
\int_0^1 \frac{nx}{1 + n^2 x^2} \, \dd x = \frac{\ln(1 + n^2)}{2n} ,
$$

which is about $0.231$ for $n = 10$ and $0.046$ for $n = 100$.

![(a) The spikes $n$ on $(0, 1/n)$ for $n = 1, 2, 4$ all have area 1, with corners on the dashed curve $1/x$; a ceiling for the spikes of all $n$ has infinite area. (b) The functions $nx/(1 + n^2x^2)$ keep a peak of height $1/2$, but stay under a constant, and their area tends to 0.](../../../figures/real-analysis/measure-theory/escaping-and-dominated-area.svg)

## What each hypothesis is for

**The ceiling must be integrable.** Any $g$ above all the spikes satisfies $g(x) \ge \sup_n n \, \mathbf{1}_{(0,1/n)}(x)$. For $0 < x < 1$ this supremum is the largest integer below $1/x$, so it is at least $\frac1x - 1$, whose integral over $(0, 1)$ is infinite. The theorem does not apply, as it should not.

**Increasing, not decreasing.** For $f_n = \mathbf{1}_{(n, \infty)}$ the sequence decreases to $0$, but each integral is $+\infty$. Decreasing sequences of nonnegative functions are safe if $\int f_1 \, \dd\mu < \infty$, by dominated convergence with $g = f_1$.

**Nonnegative functions in Fatou's lemma.** For $f_n = -n \, \mathbf{1}_{(0, 1/n)}$ the left side is $0$ and the right side is $-1$, so the inequality fails.

A further common mistake is to look for a ceiling that depends on $n$. The function $g$ has to work for the whole sequence at once. On the other hand, domination is sufficient and not necessary: integrals can converge correctly with no integrable ceiling. Take $f_n = \frac1n \mathbf{1}_{(n, n+1)}$, a low block that moves to the right. The integrals are $\frac1n$ and tend to $0$, the integral of the limit. Yet a common ceiling must be at least $\frac1n$ on each interval $(n, n+1)$, so its integral is at least $\sum \frac1n = +\infty$. When the test fails, then, nothing is decided, and the sequence has to be examined directly.

## Where it leads

Dominated convergence justifies differentiating under the integral sign: one applies it to difference quotients, bounded with the [mean value theorem](../../calculus/derivatives/mean-value-theorem.md). The same tools are used in *Fubini's theorem* to exchange two integrals, and in the proof that the *Lp spaces* are complete.
