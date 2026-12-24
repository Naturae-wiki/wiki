---
id: calculus/integrals/improper-integrals
title: "Improper integrals"
summary: "Integrals over infinite intervals or of unbounded functions, and tests for whether they converge."
prerequisites: [calculus/integrals/fundamental-theorem-of-calculus]
tags: [integrals, convergence, limits]
aliases: [Integrali impropri, Integrali generalizzati]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Basic Analysis: Introduction to Real Analysis, section 5.5: Improper integrals"
    author: "Jiří Lebl"
    url: "https://github.com/jirilebl/ra"
    license: "CC-BY-SA-4.0"
    note: "File ch-riemann.tex: definition, p-test, tails, nonnegative functions, comparison test, and the warning about splitting 2/(x^2-1)."
---

A region can stretch to infinity and still have a finite area, provided it gets thin fast enough. The ordinary integral cannot say this directly, because it is built from finite sums over a bounded interval for a bounded function. The remedy is to stop before the trouble, compute an ordinary integral, and then let the stopping point move towards the trouble. If the values settle on a number, that number is the improper integral.

## Definition

Let $f$ be [Riemann integrable](riemann-integral.md) on $[a,c]$ for every $c>a$. Define

$$
\int_a^\infty f(x)\,\dd x=\lim_{c\to\infty}\int_a^c f(x)\,\dd x
$$

if the limit exists as a real number. The integral then **converges**; otherwise it **diverges**.

Let instead $f$ be defined on $[a,b)$, with $b$ finite, and integrable on $[a,c]$ for every $c$ in $(a,b)$, but possibly unbounded near $b$. Define

$$
\int_a^b f(x)\,\dd x=\lim_{c\to b^-}\int_a^c f(x)\,\dd x
$$

if the limit exists. Trouble at the left end is treated in the same way.

If there are several troublesome points, split the interval so that each piece has one, at one of its ends. The whole integral converges when *every* piece converges, and its value is the sum. In particular $\int_{-\infty}^\infty f=\int_{-\infty}^0f+\int_0^\infty f$, with two independent limits.

The behaviour depends on the tail alone: for $b>a$ we have $\int_a^cf=\int_a^bf+\int_b^cf$, and the first term does not depend on $c$. So $\int_a^\infty f$ and $\int_b^\infty f$ converge or diverge together.

For a bounded function on a bounded interval nothing new happens: the piece left out has width $b-c$, its integral is at most that width times a bound for $|f|$, and it disappears in the limit. The definition therefore extends the ordinary integral without changing any of its values.

## The powers of x

Powers are the yardstick for the other cases. For $p\neq1$ and $c>0$ the [fundamental theorem of calculus](fundamental-theorem-of-calculus.md) gives

$$
\int_1^c\frac{\dd x}{x^p}=\frac{c^{1-p}-1}{1-p},\qquad \int_1^c\frac{\dd x}{x}=\ln c .
$$

As $c\to\infty$, the power $c^{1-p}$ tends to $0$ if $p>1$ and to infinity if $p<1$, while $\ln c$ tends to infinity. As $c\to0^+$ the roles are exchanged: $c^{1-p}\to0$ if $p<1$, it grows without bound if $p>1$, and $\ln c\to-\infty$. Since $\int_c^1=-\int_1^c$,

$$
\int_1^\infty\frac{\dd x}{x^p}=\frac1{p-1}\ \text{ if } p>1,\qquad \int_0^1\frac{\dd x}{x^p}=\frac1{1-p}\ \text{ if } p<1,
$$

and the first integral diverges for $p\le1$, the second for $p\ge1$. The exponent $p=1$ fails at both ends, so $\int_0^\infty x^{-p}\,\dd x$ diverges for every $p$.

![The integral of $x^{-p}$ from $1$ to $c$ as a function of $c$. For $p=2$ and $p=3/2$ it approaches the dashed limits $1$ and $2$; for $p=1$ it is $\ln c$ and has no limit.](../../../figures/calculus/integrals/integral-of-powers-up-to-c.svg)

## The comparison test

Many integrands have no elementary antiderivative. We can still decide convergence by comparing with something known.

**Theorem.** Let $f,g$ be integrable on $[a,c]$ for every $c>a$, with $|f(x)|\le g(x)$ for all $x\ge a$. If $\int_a^\infty g$ converges, then $\int_a^\infty f$ converges, and $\left|\int_a^\infty f\right|\le\int_a^\infty g$.

**Proof.** Suppose first that $f\ge0$. Then $F(c)=\int_a^cf$ is increasing in $c$, and $F(c)\le\int_a^cg\le\int_a^\infty g$. Let $L$ be the supremum of the values of $F$, which is finite. Given $\varepsilon>0$ there is $c_0$ with $F(c_0)>L-\varepsilon$, and by monotonicity $L-\varepsilon<F(c)\le L$ for all $c\ge c_0$. So $F(c)\to L$.

For general $f$, write $f=(f+|f|)-|f|$. The function $|f|$ is integrable on each $[a,c]$ because $f$ is. Both $|f|$ and $f+|f|$ are nonnegative, and they are at most $g$ and $2g$. By the first part both have convergent integrals, and the difference of two convergent limits converges. Finally $\left|\int_a^cf\right|\le\int_a^cg$ for each $c$; let $c\to\infty$. $\blacksquare$

The same proof works at a finite end $b$. Read backwards, it shows divergence: if $0\le f\le g$ and $\int_a^\infty f$ diverges, so does $\int_a^\infty g$.

**Limit form.** If $f,g>0$ are integrable on $[a,c]$ for every $c>a$ and $f(x)/g(x)\to\ell$ with $0<\ell<\infty$, then the two integrals behave alike. Indeed, beyond some point $\tfrac\ell2g\le f\le2\ell g$, and the comparison test applies in both directions. Thus $\int_1^\infty\frac{x}{x^3+1}\,\dd x$ converges like $\int_1^\infty x^{-2}\,\dd x$.

## Worked examples

**Two kinds of trouble.** The integral $\int_0^\infty\frac{e^{-x}}{\sqrt x}\,\dd x$ has an unbounded integrand at $0$ and an infinite range. Split at $1$. On $(0,1]$ the integrand is at most $x^{-1/2}$, with integral $2$. On $[1,\infty)$ it is at most $e^{-x}$, with integral $e^{-1}$. So it converges, to a value below $2+e^{-1}\approx2.368$. The substitution $x=u^2$ turns it into $2\int_0^\infty e^{-u^2}\,\dd u$, whose known value is $\sqrt\pi\approx1.772$ (not proved here), consistent with the bound.

**Do not split the limit.** For $c>2$, [partial fractions](integration-of-rational-functions.md) give

$$
\int_2^c\frac{2\,\dd x}{x^2-1}=\int_2^c\left(\frac1{x-1}-\frac1{x+1}\right)\dd x=\ln\frac{c-1}{c+1}+\ln3\ \longrightarrow\ \ln3\approx1.0986 .
$$

At $c=100$ the value is already $1.0786$. Yet $\int_2^\infty\frac{\dd x}{x-1}$ and $\int_2^\infty\frac{\dd x}{x+1}$ both diverge, so writing the answer as their difference is meaningless. Combine the logarithms before taking the limit.

**How far to integrate.** The same comparison controls numerical work. To compute $\int_0^\infty e^{-x^2}\,\dd x$ on a machine, we stop at some $c\ge1$. The part left out is at most $\int_c^\infty x\,e^{-x^2}\,\dd x=\tfrac12e^{-c^2}$, because $x\ge1$ there. At $c=4$ this is about $5.6\times10^{-8}$, so integrating from $0$ to $4$ already leaves an error below $10^{-7}$. For $1/x^2$, in contrast, the part beyond $c$ is $1/c$, and the same accuracy would need $c$ of the order of $10^7$. A convergent integral can converge quickly or slowly, and the tail estimate tells which.

## Convergence by cancellation

The comparison test proves *absolute* convergence, that is, convergence of $\int|f|$. Some integrals converge without it. [Integration by parts](integration-by-parts.md) gives

$$
\int_1^c\frac{\sin x}{x}\,\dd x=\cos1-\frac{\cos c}{c}-\int_1^c\frac{\cos x}{x^2}\,\dd x .
$$

The middle term tends to $0$, and the last integral converges since $|\cos x|/x^2\le x^{-2}$. So the left side converges. On the other hand, on $[(k-1)\pi,k\pi]$ we have $1/x\ge1/(k\pi)$, and $|\sin x|$ has integral $2$ there. Hence

$$
\int_\pi^{n\pi}\frac{|\sin x|}{x}\,\dd x\ge\frac2\pi\sum_{k=2}^n\frac1k ,
$$

which is unbounded because the harmonic [series](../series/infinite-series.md) diverges. The positive and negative waves cancel; their sizes do not add up to anything finite.

## Common mistakes and where this leads

- **Missing an interior singularity.** Applying the antiderivative $-1/x$ to $\int_{-1}^1x^{-2}\,\dd x$ gives $-2$ for a positive function. The integral must be split at $0$, and it diverges.
- **Tying two limits together.** $\int_{-c}^cx\,\dd x=0$ for every $c$, but $\int_{-\infty}^\infty x\,\dd x$ diverges, since each half does. The symmetric limit is a different notion, the Cauchy principal value.
- **"The integrand tends to zero, so it converges."** The function $1/x$ shows that this is false. The converse fails too: put triangular spikes of height $1$ and base $2^{-n}$ around each integer $n\ge1$. The total area is $\sum_n2^{-n-1}=\tfrac12$, but the function does not tend to $0$.

Improper integrals supply the integral test among the [convergence tests](../series/convergence-tests.md) for series, normalize probability densities on the line, and define the [Laplace transform](../../analysis/fourier-analysis-and-transforms/laplace-transform.md). The [Lebesgue integral](../../real-analysis/measure-theory/lebesgue-integral.md) covers the absolutely convergent ones without a separate limit in the definition.
