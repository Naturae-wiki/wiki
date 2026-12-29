---
id: number-theory/analytic-number-theory/riemann-zeta-function
title: "Riemann zeta function"
summary: "The sum of inverse powers, its Euler product over primes, its continuation and the Riemann hypothesis."
prerequisites: [discrete-mathematics/number-theory/divisibility-and-prime-numbers, analysis/complex-analysis/analytic-continuation, calculus/series/convergence-tests]
tags: [number-theory, primes, complex-analysis]
aliases: [funzione zeta di Riemann, prodotto di Eulero, ipotesi di Riemann]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Riemann zeta function"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Riemann_zeta_function"
    license: "CC-BY-SA-4.0"
    note: "Checked the half-plane of the Euler product, the pole at 1 with residue 1, the trivial zeros, the critical strip, the first zero and the statement of the hypothesis."
---

Add up the inverse squares of all the positive integers, or the inverse cubes, or any other inverse power that makes the sum finite. The result depends on the power, so it is a function. Two facts make this function remarkable. Because every integer factors into primes in one way, the sum over all integers can be rewritten as a product in which only primes appear. And the function extends to complex powers for which the sum makes no sense, where the places at which it vanishes carry precise information about how the primes are spread.

## The series

For complex $s = \sigma + it$, with $\sigma, t$ real, put $n^{-s} = e^{-s\ln n}$ and define

$$
\zeta(s) = \sum_{n=1}^\infty \frac1{n^s}, \qquad \sigma > 1 .
$$

Since $|n^{-s}| = n^{-\sigma}$, the series converges absolutely for $\sigma > 1$ by the [integral test](../../calculus/series/convergence-tests.md). On each half-plane $\sigma \ge 1 + \delta$ with $\delta > 0$ the terms are bounded by $n^{-1-\delta}$, so convergence is [uniform](../../real-analysis/metric-spaces/uniform-convergence.md) there. A locally uniform limit of holomorphic functions is holomorphic, so $\zeta$ is holomorphic for $\sigma > 1$. At $s = 1$ the series is the harmonic series, which diverges. The convergence for $\sigma > 1$ can be slow: at $s = 2$ the first thousand terms give $1.64393$, still about $0.001$ short of the full sum, because the tail after $N$ terms is close to $1/N$.

## The Euler product

**Theorem.** For $\sigma > 1$, with the product running over all primes $p$,

$$
\zeta(s) = \prod_p \frac1{1 - p^{-s}} .
$$

*Proof.* Each factor is a geometric series, $\sum_{k\ge0} p^{-ks}$, because $|p^{-s}| < 1$. Fix $N$ and multiply the finitely many series with $p \le N$. They converge absolutely, so the product may be expanded and rearranged freely:

$$
\prod_{p\le N}\frac1{1-p^{-s}} = \sum_{n \in S_N} \frac1{n^s} ,
$$

where $S_N$ is the set of positive integers whose prime factors are all at most $N$. Here [unique factorisation](../../discrete-mathematics/number-theory/divisibility-and-prime-numbers.md) is used: each $n \in S_N$ arises from exactly one choice of exponents. Every $n \le N$ belongs to $S_N$, so

$$
\Bigl| \zeta(s) - \prod_{p\le N}\frac1{1-p^{-s}} \Bigr| \le \sum_{n > N} \frac1{n^\sigma} ,
$$

and the right side tends to $0$ as $N\to\infty$. $\square$

The product also shows that $\zeta(s) \ne 0$ for $\sigma > 1$. Indeed, multiplying $\zeta(s)$ by $\prod_{p\le N}(1 - p^{-s})$ leaves the sum of $n^{-s}$ over the integers with no prime factor up to $N$. That sum is $1$ plus terms with $n > N$, so for large $N$ it is close to $1$ and is not zero.

**A numerical check.** At $s = 2$ the primes $2, 3, 5, 7$ give

$$
\frac43\cdot\frac98\cdot\frac{25}{24}\cdot\frac{49}{48} = 1.59505\ldots
$$

The primes up to 100 give $1.64195$ and those up to 1000 give $1.64473$. The known value is $\zeta(2) = \pi^2/6 = 1.64493\ldots$, so the products approach it from below, as they must when every factor exceeds 1.

**Infinitely many primes.** If there were finitely many primes, the product would stay bounded as $s \to 1$ from the right. But $\zeta(s) \ge \sum_{n\le M} n^{-s}$ for every $M$, and the right side tends to a partial sum of the harmonic series, which can be made as large as we like. So the primes cannot be finite in number.

## Continuation beyond the series

For $\sigma > 1$ write $n^{-s} = s\int_n^\infty x^{-s-1}\,\dd x$ and sum over $n$. A given $x$ is counted once for each $n \le x$, that is, $\lfloor x\rfloor$ times. With $\{x\} = x - \lfloor x \rfloor$,

$$
\zeta(s) = s\int_1^\infty \frac{\lfloor x\rfloor}{x^{s+1}}\,\dd x = \frac{s}{s-1} - s\int_1^\infty \frac{\{x\}}{x^{s+1}}\,\dd x .
$$

The last integral converges for $\sigma > 0$, because $0 \le \{x\} < 1$, and it is holomorphic there. So the formula provides the [analytic continuation](../../analysis/complex-analysis/analytic-continuation.md) of $\zeta$ to $\sigma > 0$, apart from a simple pole at $s = 1$ with residue $1$.

Going further needs integration by parts. Put $B(x) = \{x\} - \tfrac12$, whose mean over each period is zero. Replacing $\{x\}$ by $B(x) + \tfrac12$ gives

$$
\zeta(s) = \frac1{s-1} + \frac12 - s\int_1^\infty \frac{B(x)}{x^{s+1}}\,\dd x .
$$

The function $P(x) = \tfrac12\bigl(\{x\}^2 - \{x\} + \tfrac16\bigr)$ is continuous, has period 1, has derivative $B$ away from the integers, and $P(1) = \tfrac1{12}$. Integrating by parts,

$$
\zeta(s) = \frac1{s-1} + \frac12 + \frac{s}{12} - s(s+1)\int_1^\infty \frac{P(x)}{x^{s+2}}\,\dd x ,
$$

and this integral converges for $\sigma > -1$. The constant $\tfrac16$ was chosen so that $P$ has mean zero. Its primitives are therefore periodic and bounded too; take the one with mean zero, and the step can be repeated. Each repetition moves the boundary one unit to the left, so $\zeta$ is holomorphic on the whole plane except at $s = 1$.

**Values.** At $s = 0$ the integral term vanishes and $\zeta(0) = -1 + \tfrac12 = -\tfrac12$. One more integration by parts keeps the factor $s(s+1)$ in front of the remaining terms and is valid at $s = -1$, so $\zeta(-1) = -\tfrac12 + \tfrac12 - \tfrac1{12} = -\tfrac1{12}$. At $s = \tfrac12$ the terms before the integral give $-2 + \tfrac12 + \tfrac1{24} = -1.4583$, already near the true value $\zeta(\tfrac12) = -1.46035\ldots$

## Zeros and the Riemann hypothesis

The continued function satisfies a symmetry, the **functional equation**, which we state without proof:

$$
\zeta(s) = 2^s\pi^{s-1}\sin\Bigl(\frac{\pi s}2\Bigr)\,\Gamma(1-s)\,\zeta(1-s),
$$

where $\Gamma$ is the [Gamma function](../../differential-equations/special-functions/gamma-and-beta-functions.md). It agrees with the value just found: at $s = -1$ it reads $\tfrac12\cdot\pi^{-2}\cdot(-1)\cdot 1\cdot\tfrac{\pi^2}6 = -\tfrac1{12}$.

If $\sigma < 0$, then $1 - s$ has real part above 1, so $\zeta(1-s)$ and $\Gamma(1-s)$ are finite and non-zero. The zeros with $\sigma < 0$ are therefore those of the sine, $s = -2, -4, -6, \dots$, called the **trivial zeros**. There are none with $\sigma > 1$, and none on the line $\sigma = 1$, as the page on the [prime number theorem](prime-number-theorem.md) proves. By the functional equation there are none on $\sigma = 0$ either, apart from the point $s = 0$, which needs the direct value $\zeta(0) = -\tfrac12 \ne 0$. All other zeros lie in the **critical strip** $0 < \sigma < 1$, placed symmetrically about the line $\sigma = \tfrac12$.

![The modulus of the zeta function along the critical line, at the points one half plus i t. It touches zero at the marked heights, the first being t = 14.13, 21.02 and 25.01.](../../../figures/number-theory/analytic-number-theory/zeta-on-critical-line.svg)

The **Riemann hypothesis** is the statement that every zero in the critical strip has $\sigma = \tfrac12$. The curve in the figure shows zeros on that line, but a plot of the line cannot exclude zeros elsewhere in the strip. On this page the hypothesis is a statement and is not used to prove anything. In November 2026 Levent Alpöge announced a proof, produced with an AI system and formalised in the Lean proof assistant. As of December 2026 the computer check is widely regarded as credible, while mathematicians are still working to understand the argument itself. This page does not reproduce or verify that proof.

## Common mistakes

- Reading $\zeta(-1) = -\tfrac1{12}$ as the sum $1 + 2 + 3 + \cdots$. That series diverges. The value belongs to the continued function, which the series represents for $\sigma > 1$.
- Using the Euler product inside the critical strip. The proof needs absolute convergence, and the absence of zeros it gives holds for $\sigma > 1$.
- Forgetting the factor $\sin(\pi s/2)$ at positive even $s$: it vanishes there, but $\Gamma(1-s)$ has a pole, and the product is finite and non-zero.

## Where this leads

The absence of zeros on the line $\sigma = 1$ yields the [prime number theorem](prime-number-theorem.md). Twisting the series by periodic coefficients gives the L-functions behind [Dirichlet's theorem on arithmetic progressions](dirichlets-theorem-on-arithmetic-progressions.md). In physics $\zeta(4)$ appears in the energy of thermal radiation, through a [Mellin transform](../../analysis/fourier-analysis-and-transforms/hankel-and-mellin-transforms.md).
