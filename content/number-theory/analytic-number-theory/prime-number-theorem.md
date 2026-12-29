---
id: number-theory/analytic-number-theory/prime-number-theorem
title: "Prime number theorem"
summary: "The number of primes up to x grows like x over log x, and how this follows from the zeros of the zeta function."
prerequisites: [number-theory/analytic-number-theory/riemann-zeta-function]
tags: [number-theory, primes, asymptotics]
aliases: [teorema dei numeri primi, distribuzione dei numeri primi]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Prime number theorem"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Prime_number_theorem"
    license: "CC-BY-SA-4.0"
    note: "Checked the statement, the role of the line Re s = 1, Newman's Tauberian route, the 1896 proofs, Littlewood's sign changes and the counts at a million."
---

Primes thin out as numbers grow: there are 25 among the first hundred integers, but 78498 among the first million, about one in thirteen. The prime number theorem says how fast they thin out. Near a large number $x$, roughly one integer in $\log x$ is prime, where $\log$ is the natural logarithm. The surprise is the method. The proof reads this average off a function of a complex variable, and the decisive fact is that the zeta function has no zeros on one vertical line.

## Statement

Let $\pi(x)$ be the number of primes $p \le x$.

**Theorem.** As $x \to \infty$,

$$
\frac{\pi(x)\log x}{x} \longrightarrow 1 .
$$

We write this $\pi(x) \sim x/\log x$. It is easier to count each prime with weight $\log p$, which cancels the thinning. Define

$$
\theta(x) = \sum_{p\le x}\log p .
$$

**Lemma 1.** If $\theta(x) \sim x$, then $\pi(x) \sim x/\log x$.

*Proof.* Each of the $\pi(x)$ terms is at most $\log x$, so $\theta(x) \le \pi(x)\log x$. For the other direction take $0 < \varepsilon < 1$ and keep the primes above $x^{1-\varepsilon}$, whose logarithms exceed $(1-\varepsilon)\log x$. There are at least $\pi(x) - x^{1-\varepsilon}$ of them, so $\theta(x) \ge (1-\varepsilon)\log x\,(\pi(x) - x^{1-\varepsilon})$. Together,

$$
\frac{\theta(x)}x \le \frac{\pi(x)\log x}x \le \frac1{1-\varepsilon}\,\frac{\theta(x)}x + \frac{\log x}{x^\varepsilon} .
$$

As $x\to\infty$ the last term vanishes, so the limit points of the middle quantity lie between $1$ and $1/(1-\varepsilon)$. Since $\varepsilon$ is arbitrary, the limit is $1$. $\square$

**Lemma 2 (Chebyshev).** $\theta(x) \le 4x\log 2$ for $x \ge 1$.

*Proof.* Every prime $p$ with $n < p \le 2n$ divides $\binom{2n}n$, since it divides $(2n)!$ and not $(n!)^2$. The binomial coefficient is at most $2^{2n}$, so $\theta(2n) - \theta(n) \le 2n\log 2$. Adding these for $n = 1, 2, 4, \dots, 2^{k-1}$ gives $\theta(2^k) \le 2^{k+1}\log 2$. For $x > 1$ choose $k$ with $2^{k-1} < x \le 2^k$. Then $\theta(x) \le 2^{k+1}\log 2 < 4x\log 2$. At $x = 1$, $\theta$ is zero. $\square$

The plan is now to prove $\theta(x)\sim x$ in three moves. First we show that the zeta function does not vanish on the line $\mathrm{Re}\,s = 1$. Then we translate this into the convergence of an integral that contains $\theta(x) - x$. Finally we show that the integral could not converge if $\theta(x)$ strayed from $x$ by a fixed proportion again and again.

## No zeros on the line

The [Riemann zeta function](riemann-zeta-function.md) $\zeta(s)$ extends to $\mathrm{Re}\,s > 0$ with a simple pole at $s = 1$, and its Euler product holds for $\mathrm{Re}\,s > 1$.

**Theorem.** $\zeta(1 + it) \ne 0$ for every real $t \ne 0$.

*Proof.* For $\sigma > 1$, take logarithms of the Euler product and expand each $-\log(1 - p^{-s})$:

$$
\log|\zeta(\sigma + it)| = \sum_p\sum_{k\ge1}\frac{\cos(kt\log p)}{k\,p^{k\sigma}} .
$$

For every real $\alpha$ we have $3 + 4\cos\alpha + \cos2\alpha = 2(1+\cos\alpha)^2 \ge 0$. Use it with $\alpha = kt\log p$ in each term to get

$$
\zeta(\sigma)^3\,|\zeta(\sigma+it)|^4\,|\zeta(\sigma+2it)| \ge 1 .
$$

Suppose $\zeta(1+it) = 0$ and let $\sigma \to 1$ from the right. The first factor grows like $(\sigma-1)^{-3}$. The second is at most a constant times $(\sigma-1)^4$, because $\zeta$ is differentiable at the zero. The third stays bounded, since $1 + 2it$ is not the pole. The product is then at most a constant times $\sigma - 1$ and tends to $0$, a contradiction. $\square$

The numbers 3, 4, 1 matter: the zero has to enter with a higher power than the pole. With equal powers the product could tend to a positive constant, and no contradiction would follow. The hypothesis $t \ne 0$ is used as well, because at $t = 0$ all three factors blow up.

## From zeros to primes

For $\mathrm{Re}\,s > 1$ let $\Phi(s) = \sum_p p^{-s}\log p$. Differentiating the logarithm of the Euler product,

$$
-\frac{\zeta'(s)}{\zeta(s)} = \sum_p\frac{\log p}{p^s - 1} = \Phi(s) + \sum_p\frac{\log p}{p^s(p^s-1)} .
$$

The last sum converges and is holomorphic for $\mathrm{Re}\,s > \tfrac12$. The left side has a simple pole of residue $1$ at $s = 1$, and elsewhere on the line $\mathrm{Re}\,s = 1$ it is holomorphic, precisely because $\zeta$ has no zeros there. So $\Phi(s) - \frac1{s-1}$ extends holomorphically to a neighbourhood of every point with $\mathrm{Re}\,s \ge 1$.

Next, write $p^{-s} = s\int_p^\infty x^{-s-1}\,\dd x$, sum over $p$, and substitute $x = e^u$:

$$
\Phi(s) = s\int_1^\infty\frac{\theta(x)}{x^{s+1}}\,\dd x = s\int_0^\infty e^{-su}\,\theta(e^u)\,\dd u .
$$

Put $f(u) = \theta(e^u)e^{-u} - 1$, which is bounded by Lemma 2. Its [Laplace transform](../../analysis/fourier-analysis-and-transforms/laplace-transform.md) is, for $\mathrm{Re}\,z > 0$,

$$
g(z) = \int_0^\infty f(u)e^{-zu}\,\dd u = \frac{\Phi(z+1)}{z+1} - \frac1z ,
$$

and by the previous paragraph $g$ extends holomorphically to $\mathrm{Re}\,z \ge 0$: the two poles at $z = 0$ cancel.

**Analytic theorem (Newman), not proved here.** Let $f$ be bounded and locally integrable on $[0,\infty)$. If its Laplace transform extends holomorphically to a neighbourhood of every point of $\mathrm{Re}\,z\ge0$, then $\int_0^\infty f(u)\,\dd u$ converges.

Its proof is a contour estimate with the Cauchy integral formula, and it is the step we take on trust. Applied to our $f$, and returning to $x = e^u$, it says that

$$
\int_1^\infty\frac{\theta(x) - x}{x^2}\,\dd x \quad\text{converges.}
$$

## The end of the proof

Convergence forces $\theta(x) \sim x$. Suppose first that for some $\lambda > 1$ there are arbitrarily large $x$ with $\theta(x) \ge \lambda x$. Since $\theta$ does not decrease, for each such $x$

$$
\int_x^{\lambda x}\frac{\theta(t) - t}{t^2}\,\dd t \ge \int_x^{\lambda x}\frac{\lambda x - t}{t^2}\,\dd t = \lambda - 1 - \log\lambda > 0 .
$$

The bound does not depend on $x$, but in a convergent integral such pieces must tend to $0$. Suppose instead that for some $0 < \lambda < 1$ there are arbitrarily large $x$ with $\theta(x) \le \lambda x$. Then

$$
\int_{\lambda x}^{x}\frac{\theta(t) - t}{t^2}\,\dd t \le \int_{\lambda x}^{x}\frac{\lambda x - t}{t^2}\,\dd t = 1 - \lambda + \log\lambda < 0 ,
$$

again impossible. So $\theta(x)/x \to 1$, and Lemma 1 gives the theorem. $\square$

## Numbers

A better approximation than $x/\log x$ is the logarithmic integral $\mathrm{li}(x) = \int_0^x \dd t/\log t$ (principal value at $t = 1$), which adds up the local density $1/\log t$. Integration by parts shows $\mathrm{li}(x) \sim x/\log x$, so the theorem can be stated with either.

| $x$ | $\pi(x)$ | $x/\log x$ | $\mathrm{li}(x)$ | $\theta(x)/x$ |
|---|---|---|---|---|
| $10^3$ | 168 | 144.8 | 177.6 | 0.9562 |
| $10^4$ | 1229 | 1085.7 | 1246.1 | 0.9896 |
| $10^5$ | 9592 | 8685.9 | 9629.8 | 0.9969 |
| $10^6$ | 78498 | 72382.4 | 78627.5 | 0.9985 |

At a million the first approximation misses by 6116, the second by 130.

**The $n$-th prime.** Let $p_n$ be the $n$-th prime. Since $\pi(p_n) = n$, the theorem gives $n\log p_n/p_n\to1$. Taking logarithms, $\log n + \log\log p_n - \log p_n\to0$, and dividing by $\log p_n$ shows that $\log n/\log p_n\to1$. Hence $p_n\sim n\log n$. For $n = 78498$ the estimate is about $884737$, while the prime itself is $999983$. The estimate is about 12% too low, so convergence is slow here as well.

![The number of primes up to x divided by each of its two approximations, against x on a logarithmic scale. Both ratios tend to 1, the one with the logarithmic integral much sooner.](../../../figures/number-theory/analytic-number-theory/prime-count-ratios.svg)

## Common mistakes

- **Reading $\sim$ as a small difference.** The ratio tends to 1, yet $\pi(x) - x/\log x$ grows without bound.
- **Expecting regular spacing.** The theorem is about averages and does not control individual gaps between primes.
- **Trusting the table for ever.** In it $\mathrm{li}(x) > \pi(x)$ throughout, but Littlewood proved in 1914 that the difference changes sign infinitely often.
- **Thinking the Riemann hypothesis is needed.** The line $\mathrm{Re}\,s = 1$ suffices for the limit. The hypothesis concerns the size of the error.

## Where it leads

Hadamard and de la Vallée Poussin proved the theorem independently in 1896. Zeros further to the left govern the error: a zero $\rho$ contributes an oscillation of size about $x^{\mathrm{Re}\,\rho}$ to weighted prime counts, so the closer the zeros come to the line $\mathrm{Re}\,s = 1$, the larger the possible error. Replacing $\zeta$ by L-functions leads to primes in progressions, whose existence is [Dirichlet's theorem](dirichlets-theorem-on-arithmetic-progressions.md). In practice the density $1/\log x$ tells programs for [primality testing](../../discrete-mathematics/number-theory/primality-testing.md) how many random candidates to expect before a prime turns up.
