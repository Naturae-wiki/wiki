---
id: real-analysis/measure-theory/lebesgue-integral
title: "Lebesgue integral"
summary: "Integration by slicing the values instead of the domain, and how it extends the Riemann integral."
prerequisites: [real-analysis/measure-theory/measurable-functions, real-analysis/measure-theory/lebesgue-measure, calculus/integrals/riemann-integral]
tags: [measure-theory, real-analysis, integration]
aliases: [integrale di Lebesgue, funzioni sommabili]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "An Infinitely Large Napkin, chapter Lebesgue integration"
    author: "Evan Chen"
    url: "https://github.com/vEnhance/napkin/blob/main/tex/measure/lebesgue-int.tex"
    license: "CC-BY-SA-4.0"
    note: "Checked the definition in steps, the basic properties, the comparison with Riemann and improper integrals, and sin(x)/x."
---

There are two ways to count a pile of coins. You can take them one at a time in the order in which they lie and keep a running total. Or you can sort them by value, count how many there are of each kind, and add up value times number. The Riemann integral works in the first way: it goes along the domain, piece by piece. The Lebesgue integral works in the second: it groups together the points where the function has nearly the same value, and measures how large each group is.

The second way does not care how the points are arranged. That is why it can handle very irregular functions, and spaces where there is no left-to-right order at all.

## Definition

Let $(X, \mathcal{A}, \mu)$ be a measure space. The integral is built in three steps.

**Simple functions.** Let $s : X \to [0, \infty)$ be a [measurable function](measurable-functions.md) with finitely many distinct values $c_1, \dots, c_m$, and let $A_i = \{s = c_i\}$. Put

$$
\int_X s \, \dd\mu = \sum_{i=1}^{m} c_i \, \mu(A_i),
$$

with the convention $0 \cdot \infty = 0$. Using a common refinement of the sets $A_i$ for two functions, one finds that this integral is additive, and monotone: $s \le t$ gives $\int s \, \dd\mu \le \int t \, \dd\mu$.

**Nonnegative functions.** For measurable $f : X \to [0, +\infty]$,

$$
\int_X f \, \dd\mu = \sup \Bigl\{ \int_X s \, \dd\mu \; : \; s \text{ simple}, \ 0 \le s \le f \Bigr\}.
$$

The value may be $+\infty$. Every nonnegative measurable function has an integral in this sense.

**Functions of any sign.** Let $f$ be measurable with real values, and write $f = f^+ - f^-$, with $f^+ = \max(f, 0)$ and $f^- = \max(-f, 0)$. The function $f$ is **integrable** if $\int |f| \, \dd\mu < \infty$, which is the same as asking that $f^+$ and $f^-$ both have finite integral. Then

$$
\int_X f \, \dd\mu = \int_X f^+ \, \dd\mu - \int_X f^- \, \dd\mu .
$$

For a measurable set $E$, $\int_E f \, \dd\mu$ means $\int_X f \, \mathbf{1}_E \, \dd\mu$. When $\mu$ is [Lebesgue measure](lebesgue-measure.md) on the line we write $\dd x$ as usual.

## Properties

If $f, g$ are integrable and $c$ is real, then $f + g$ and $cf$ are integrable, with

$$
\int (f + g) \, \dd\mu = \int f \, \dd\mu + \int g \, \dd\mu, \qquad \int cf \, \dd\mu = c \int f \, \dd\mu .
$$

If $f \le g$, then $\int f \, \dd\mu \le \int g \, \dd\mu$, and $\left| \int f \, \dd\mu \right| \le \int |f| \, \dd\mu$. Monotonicity for nonnegative functions is visible from the definition, since a larger function has more simple functions below it. Additivity is less obvious, because the supremum of a sum is not the sum of the suprema in general. For nonnegative functions it is proved on the page about [convergence theorems](convergence-theorems-for-integrals.md). The case of any sign follows: with $h = f + g$ we have $h^+ + f^- + g^- = h^- + f^+ + g^+$, and we integrate both sides and rearrange finite numbers. Below we use additivity only for simple functions.

**Null sets do not count.** For measurable $f \ge 0$, we have $\int f \, \dd\mu = 0$ if and only if $f = 0$ almost everywhere.

*Proof.* Suppose the integral is $0$. For each positive integer $n$ let $E_n = \{f \ge 1/n\}$. The simple function $\frac1n \mathbf{1}_{E_n}$ lies below $f$, so $\frac1n \mu(E_n) \le \int f \, \dd\mu = 0$ and $\mu(E_n) = 0$. The set $\{f > 0\}$ is the union of the $E_n$, a countable union of null sets, so it is null. Conversely, let $f = 0$ outside a null set $N$. If $s$ is simple with $0 \le s \le f$, every nonzero value of $s$ is taken inside $N$, on a set of measure zero. So $\int s \, \dd\mu = 0$, and the supremum is $0$. $\blacksquare$

## A computation by slices

Let $f(x) = x^2$ on $[0, 1]$. Cut the axis of values into $n$ equal steps, and round $f$ down to the nearest multiple of $1/n$. The resulting simple function $s_n$ is a pile of $n$ horizontal slabs: the slab number $k$ has height $1/n$ and lies over the set where $x^2 \ge k/n$, which has length $1 - \sqrt{k/n}$. Therefore

$$
\int_0^1 s_n \, \dd x = \frac1n \sum_{k=1}^{n} \Bigl( 1 - \sqrt{\tfrac{k}{n}} \Bigr).
$$

For $n = 4$ this is $\frac14 (0.5 + 0.2929 + 0.1340 + 0) = 0.2317$. For $n = 100$ it is $0.3285$. Since $s_n \le f \le s_n + \frac1n$ and the domain has length $1$, the integral of $f$ lies between $\int s_n$ and $\int s_n + \frac1n$. So the numbers must converge to it. The sum on the right is a Riemann sum for $\int_0^1 (1 - \sqrt{y}) \, \dd y = 1 - \frac23 = \frac13$, which is the value expected from $\int_0^1 x^2 \, \dd x$.

![Two ways to approximate the area under $x^2$ on the unit interval from below. (a) Four vertical strips of equal width: lower sum $0.2188$. (b) Slabs of equal height $1/4$, each over the set where $x^2$ is large enough: total $0.2317$.](../../../figures/real-analysis/measure-theory/strips-and-slabs.svg)

## Comparison with the Riemann integral

**Theorem.** If $f : [a, b] \to \mathbb{R}$ is [Riemann integrable](../../calculus/integrals/riemann-integral.md), then it is integrable with respect to Lebesgue measure and the two integrals are equal.

*Proof.* A Riemann integrable function is bounded, and for each $n$ there is a partition of $[a, b]$ whose upper and lower sums differ by less than $1/n$. Let $u_n$ and $l_n$ be the step functions equal, on each open interval of the partition, to the supremum and the infimum of $f$ over the corresponding closed interval, and equal to $f$ at the partition points. Then $l_n \le f \le u_n$. These are simple functions up to sign, and their Lebesgue integrals are exactly the lower and the upper sum, because points have measure zero.

Put $L = \sup_n l_n$ and $U = \inf_n u_n$. They are measurable, and $l_n \le L \le f \le U \le u_n$ for every $n$. Hence

$$
0 \le \int_a^b (U - L) \, \dd x \le \int_a^b (u_n - l_n) \, \dd x < \frac1n \qquad \text{for all } n,
$$

so $\int (U - L) \, \dd x = 0$. By the result on null sets, $U = L$ almost everywhere, and so $f = L$ almost everywhere. Lebesgue measure is complete, so $f$ is measurable. It is bounded on a set of finite measure, so it is integrable. Finally, by monotonicity, $\int f \, \dd x$ lies between the lower and upper sums of every partition used, and so does the Riemann integral. They differ by less than $1/n$ for every $n$, hence they are equal. $\blacksquare$

In practice this means that the usual tools, such as the [fundamental theorem of calculus](../../calculus/integrals/fundamental-theorem-of-calculus.md), still compute the integrals of ordinary functions.

**The converse fails.** Let $f = \mathbf{1}_{\mathbb{Q}}$ on $[0, 1]$. Every interval contains rationals and irrationals, so each upper sum is $1$ and each lower sum is $0$: there is no Riemann integral. The Lebesgue integral is $1 \cdot \lambda(\mathbb{Q} \cap [0,1]) + 0 = 0$, since the rationals are countable.

## Improper integrals

For a nonnegative continuous function on an open interval, the Lebesgue integral equals the [improper Riemann integral](../../calculus/integrals/improper-integrals.md), finite or not; this follows from monotone convergence, applied to closed intervals that grow to fill the open one. For example $\int_{(0,1)} x^{-1/2} \, \dd x = 2$, with no limiting procedure needed in the definition.

With changes of sign the two notions differ. The improper integral $\int_{\pi}^{\infty} \frac{\sin x}{x} \, \dd x$ converges, as an integration by parts shows, but the function is not Lebesgue integrable. On $[k\pi, (k+1)\pi]$ we have $\frac1x \ge \frac{1}{(k+1)\pi}$, and $|\sin x|$ has integral $2$ there, so

$$
\int_{\pi}^{(N+1)\pi} \frac{|\sin x|}{x} \, \dd x \ge \frac{2}{\pi} \sum_{k=1}^{N} \frac{1}{k+1} ,
$$

which grows without bound like the harmonic series. The improper integral exists thanks to cancellation taken in a particular order, and the Lebesgue integral ignores order. The situation is the same as for a series that converges but not absolutely.

## Common mistakes

- **"Integrable" versus "has an integral".** The constant $1$ on $\mathbb{R}$ is measurable and its integral is $+\infty$. It is not integrable.
- **Writing $\infty - \infty$.** If both $f^+$ and $f^-$ have infinite integral, $\int f \, \dd\mu$ is not defined.
- **Thinking of the change as just a rotated Riemann sum.** What matters is that the set under each slab may be any measurable set, not a finite union of intervals.
- **Approximating from above.** The definition uses simple functions below $f$. For $x^{-1/2}$ on $(0, 1)$ no real-valued simple function lies above $f$, because $f$ is unbounded.

## Where it leads

The gain over the Riemann integral shows most clearly when limits are involved: see the [convergence theorems for integrals](convergence-theorems-for-integrals.md). With the counting measure on the positive integers the same definition gives the sum of an absolutely convergent series, and with a probability measure it gives the mean of a [random variable](../../probability-and-statistics/probability/random-variables.md).
