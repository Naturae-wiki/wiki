---
id: calculus/series/power-series
title: "Power series"
summary: "Series in powers of a variable, their radius of convergence, and differentiating them term by term."
prerequisites: [calculus/series/convergence-tests, calculus/derivatives/differentiation-rules]
tags: [calculus, series, functions]
aliases: [serie di potenze, raggio di convergenza]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Basic Analysis: Introduction to Real Analysis"
    author: "Jiří Lebl"
    url: "https://github.com/jirilebl/ra"
    license: "CC-BY-SA-4.0"
    note: "ch-seq-ser.tex, Power series: radius of convergence, examples. ch-seq-funcs.tex: term-by-term derivative with the same radius."
---

A power series is a polynomial that never stops. For each value of the variable it becomes an ordinary series of numbers, which may or may not converge, so it defines a function wherever it does. Two facts make these functions pleasant to work with. The set where the series converges is always an interval centred at a fixed point, give or take its endpoints (it may shrink to that point or fill the whole line), and in its interior we may differentiate term by term, exactly as if the sum were finite.

## Definition and three behaviours

A **power series** centred at $x_0$ is an expression

$$
\sum_{n=0}^\infty a_n (x - x_0)^n = a_0 + a_1 (x-x_0) + a_2 (x-x_0)^2 + \cdots ,
$$

where the **coefficients** $a_n$ and the **centre** $x_0$ are fixed real numbers and $x$ is a real variable. By convention $(x-x_0)^0 = 1$, also at $x = x_0$. At $x = x_0$ the series converges, with sum $a_0$. Replacing $x - x_0$ by $x$, we can take the centre to be $0$ in proofs.

The ratio test, one of the [convergence tests](convergence-tests.md), reveals three typical cases:

- $\sum x^n/n!$: the ratio of consecutive terms has size $|x|/(n+1) \to 0$, so the series converges for every $x$.
- $\sum x^n$: the ratio has size $|x|$, so the series converges for $|x| < 1$, with sum $\frac{1}{1-x}$. It diverges for $|x| \ge 1$, because its terms do not tend to zero.
- $\sum n!\,x^n$: for $x \ne 0$ the ratio has size $(n+1)|x| \to \infty$, so the series converges at $x = 0$ alone.

## The radius of convergence

**Theorem.** For every power series $\sum a_n x^n$ there is an $R$ with $0 \le R \le \infty$, the **radius of convergence**, such that the series converges absolutely when $|x| < R$ and diverges when $|x| > R$.

*Proof.* Let $R$ be the supremum of all $r \ge 0$ for which the sequence $|a_n| r^n$ is bounded. The number $r = 0$ qualifies, so $R \ge 0$ is defined, possibly as $\infty$.

Let $|x| < R$. By definition of supremum there is an $r$ with $|x| < r$ and a constant $M$ with $|a_n| r^n \le M$ for all $n$. Then

$$
|a_n x^n| = |a_n| r^n \left(\frac{|x|}{r}\right)^n \le M \left(\frac{|x|}{r}\right)^n ,
$$

and the right side is the general term of a convergent geometric series. By comparison $\sum |a_n x^n|$ converges.

Let $|x| > R$. Then $|a_n||x|^n$ is unbounded, so the terms $a_n x^n$ do not tend to $0$ and the series diverges. $\square$

If $a_n \neq 0$ from some index on and $\lim |a_n/a_{n+1}|$ exists (possibly infinite), the ratio test shows that this limit is $R$. The formula fails to apply when infinitely many coefficients vanish, as in $\sum (-1)^n x^{2n}$. There we apply the ratio test to the terms themselves: the ratio is $x^2$ in size, hence $R = 1$.

The theorem is silent about $x = \pm R$, and rightly so. The series $\sum x^n$, $\sum x^n/n$ and $\sum x^n/n^2$ all have $R = 1$. The first diverges at both endpoints; the second diverges at $1$ but converges at $-1$; the third converges at both.

![The function $1/(1+x^2)$ and partial sums of $\sum (-1)^n x^{2n}$ up to degrees 4, 8 and 16. Inside the shaded interval $|x|<1$ the polynomials approach the function; outside they run away from it.](../../../figures/calculus/series/power-series-radius.svg)

*Example with a shifted centre.* For $\sum_{n=1}^\infty \frac{(x-2)^n}{n\,3^n}$ the ratio of consecutive terms has size $\frac{n}{n+1}\cdot\frac{|x-2|}{3} \to \frac{|x-2|}{3}$, so $R = 3$ and the open interval of convergence is $(-1, 5)$. At $x = 5$ the series becomes the harmonic series and diverges. At $x = -1$ it becomes $\sum (-1)^n/n$, which converges by the alternating series test. The full set of convergence is therefore $[-1, 5)$. The three steps are always the same: find $R$, mark the interval around the centre, then examine the two endpoints separately with a test other than the ratio test, which gives limit one there.

## Differentiating term by term

**Theorem.** Let $f(x) = \sum_{n=0}^\infty a_n x^n$ for $|x| < R$, with $R > 0$. Then $f$ is differentiable on $(-R, R)$ and

$$
f'(x) = \sum_{n=1}^\infty n a_n x^{n-1}, \qquad |x| < R .
$$

The new series has the same radius of convergence $R$.

This needs a proof. The [rule for the derivative of a sum](../derivatives/differentiation-rules.md) covers finitely many terms, and for general series of functions the infinite version can fail.

*Proof.* **Step 1: radius.** Let $|x| < r < R$ with $|a_n| r^n \le M$. Then for $n \ge 1$

$$
|n a_n x^{n-1}| \le \frac{M}{r}\, n \left(\frac{|x|}{r}\right)^{n-1},
$$

and $\sum n q^{n-1}$ converges for $0 \le q < 1$ by the ratio test (the case $q = 0$ is trivial). So the derived series converges absolutely for $|x| < R$. For $|x| > R$ the terms $a_n x^n$ are unbounded, hence so are $n a_n x^{n-1}$, and the derived series diverges. Its radius is therefore $R$. Applying this result once more, $\sum n(n-1) a_n x^{n-2}$ has radius $R$ too.

**Step 2: a bound for one power.** For $n \ge 2$ the binomial formula gives

$$
(x+h)^n - x^n - n h x^{n-1} = \sum_{k=2}^n \binom{n}{k} h^k x^{n-k} .
$$

Since $\binom{n}{k} = \frac{n(n-1)}{k(k-1)}\binom{n-2}{k-2} \le \frac{n(n-1)}{2}\binom{n-2}{k-2}$ for $k \ge 2$, the absolute value of the right side is at most

$$
\frac{n(n-1)}{2} |h|^2 \sum_{k=2}^n \binom{n-2}{k-2} |h|^{k-2} |x|^{n-k} = \frac{n(n-1)}{2} |h|^2 \big(|x|+|h|\big)^{n-2} .
$$

**Step 3: conclusion.** Fix $x$ with $|x| < R$, choose $r$ with $|x| < r < R$, and let $0 < |h| \le r - |x|$. Put $g(x) = \sum n a_n x^{n-1}$. The terms with $n = 0, 1$ cancel, and

$$
\left| \frac{f(x+h)-f(x)}{h} - g(x) \right| \le |h| \sum_{n=2}^\infty \frac{n(n-1)}{2} |a_n| r^{n-2} .
$$

By Step 1 the last sum is a finite number independent of $h$. As $h \to 0$ the right side tends to $0$, so $f'(x) = g(x)$. $\square$

Since $f'$ is again a power series, the theorem applies repeatedly: $f$ has derivatives of every order on $(-R,R)$. Putting $x = 0$ in the $k$-th derivative leaves $f^{(k)}(0) = k!\,a_k$. So the function determines the coefficients: two power series with the same centre that agree on an open interval around it have identical coefficients. This justifies the method of comparing coefficients.

Reading the theorem backwards lets us integrate as well. The series $\sum \frac{a_n}{n+1} x^{n+1}$ converges for $|x| < R$, since its terms are at most $|x|\,|a_n x^n|$ in size. So the theorem applies to it: its derived series is the original one, hence its radius is also $R$ and its derivative is $f$. It is therefore the antiderivative of $f$ that vanishes at $0$.

## Worked examples

**A numerical sum.** Differentiate $\frac{1}{1-x} = \sum x^n$ and multiply by $x$:

$$
\sum_{n=1}^\infty n x^n = \frac{x}{(1-x)^2}, \qquad |x| < 1 .
$$

At $x = \tfrac12$ this gives $\sum n/2^n = 2$. Ten terms already add up to $1.98828$.

**A series for the arctangent.** Consider $F(x) = \sum_{n=0}^\infty \frac{(-1)^n x^{2n+1}}{2n+1}$, whose radius is $1$. Term by term, $F'(x) = \sum (-1)^n x^{2n} = \frac{1}{1+x^2}$, a geometric series of ratio $-x^2$. So $F - \arctan$ has zero derivative on $(-1,1)$ and vanishes at $0$; therefore $F(x) = \arctan x$ for $|x| < 1$. Since $\arctan\frac{1}{\sqrt3} = \frac{\pi}{6}$,

$$
\pi = 2\sqrt3 \sum_{n=0}^\infty \frac{(-1)^n}{(2n+1)\,3^n} .
$$

Six terms give $3.141309$ and ten give $3.1415905$, against the true $3.1415927$.

## Common mistakes and where it leads

- Assuming that the function and its series have the same domain. The fraction $\frac{1}{1+x^2}$ is smooth on the whole line, yet its series at $0$ stops converging at $|x| = 1$. The reason is visible in the complex plane, where the denominator vanishes at $\pm i$, at distance $1$ from the centre; see [analytic continuation](../../analysis/complex-analysis/analytic-continuation.md).
- Forgetting the endpoints, or assuming that differentiation preserves convergence there. The series $\sum x^n/n^2$ converges at $x=1$, but its derivative $\sum x^{n-1}/n$ does not.
- Expecting the same freedom from other series of functions. The terms $\frac{\sin(n^2x)}{n^2}$ have a convergent sum for every $x$, but the differentiated terms $\cos(n^2 x)$ do not even tend to zero at $x = 0$.

Starting from a function and asking which power series could represent it leads to [Taylor series](taylor-series.md). Substituting an unknown power series into a differential equation and solving for its coefficients is the starting point of the [Frobenius method](../../differential-equations/ordinary-differential-equations/frobenius-method.md).
