---
id: calculus/series/taylor-series
title: "Taylor series"
summary: "Writing a function as a power series built from its derivatives, and smooth functions for which this fails."
prerequisites: [calculus/series/power-series, calculus/derivatives/taylors-theorem]
tags: [calculus, series, approximation]
aliases: [serie di Taylor, serie di Maclaurin, funzioni analitiche]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Basic Analysis: Introduction to Real Analysis"
    author: "Jiří Lebl"
    url: "https://github.com/jirilebl/ra"
    license: "CC-BY-SA-4.0"
    note: "ch-der.tex: Taylor's theorem, Lagrange remainder. ch-approximate.tex: coefficients from derivatives, a smooth non-analytic function."
---

If we know a function's value and all its derivatives at one point, do we know the function? For the exponential, the sine and many other familiar functions the answer is yes: the derivatives at a single point, divided by factorials, are the coefficients of a power series that rebuilds the function elsewhere. The recipe can also fail, and in two ways. The series may diverge, or, more surprisingly, it may converge to the wrong function. Telling these cases apart comes down to one quantity, the remainder.

## Definition

Let $f$ have derivatives of every order at $x_0$. Its **Taylor series** at $x_0$ is

$$
\sum_{n=0}^\infty \frac{f^{(n)}(x_0)}{n!}\,(x-x_0)^n ,
$$

where $f^{(n)}$ is the $n$-th derivative and $f^{(0)} = f$. For $x_0 = 0$ it is also called the **Maclaurin series**. Its partial sums are the Taylor polynomials $P_N$.

There is no other candidate. If $f(x) = \sum a_n (x-x_0)^n$ on some open interval around $x_0$, then differentiating the [power series](power-series.md) term by term $k$ times and setting $x = x_0$ gives $f^{(k)}(x_0) = k!\,a_k$. So if any power series centred at $x_0$ represents $f$ near $x_0$, it is the Taylor series. Whether one does is a separate question.

This uniqueness is useful in practice. A power series found by any legitimate route, such as substitution in a known series, multiplication or term-by-term integration, must be the Taylor series, so there is no need to compute derivatives one by one. For instance, putting $-x^2$ in place of $x$ in the geometric series gives $\frac{1}{1+x^2} = 1 - x^2 + x^4 - \cdots$ for $|x| < 1$. Reading off the coefficient of $x^4$ shows that the fourth derivative at $0$ is $4! \cdot 1 = 24$, without differentiating anything.

A function that equals its Taylor series on some open interval around $x_0$ is called **analytic** at $x_0$.

## When the series equals the function

Write $R_N(x) = f(x) - P_N(x)$. By definition of the sum of a series, the Taylor series converges to $f(x)$ exactly when $R_N(x) \to 0$ as $N \to \infty$. [Taylor's theorem](../derivatives/taylors-theorem.md) gives a formula for this remainder: if $f$ has $N+1$ derivatives on an open interval containing $x_0$ and $x \neq x_0$, then

$$
R_N(x) = \frac{f^{(N+1)}(c)}{(N+1)!}\,(x-x_0)^{N+1}
$$

for some $c$ between $x_0$ and $x$, which depends on $N$.

**Theorem.** Let $f$ have derivatives of every order on an open interval $I$ containing $x_0$, and suppose there are constants $M$ and $K$ with $|f^{(n)}(t)| \le M K^n$ for all $t \in I$ and all $n$. Then $f$ equals its Taylor series at every $x \in I$.

*Proof.* By the remainder formula

$$
|R_N(x)| \le M\,\frac{\big(K|x-x_0|\big)^{N+1}}{(N+1)!} .
$$

The series $\sum y^n/n!$ converges for every real $y$ by the ratio test, so its terms tend to $0$. With $y = K|x-x_0|$ this gives $R_N(x) \to 0$. $\square$

**Sine and cosine.** All their derivatives are $\pm\sin$ or $\pm\cos$, bounded by $1$, so $M = K = 1$ works on the whole line. The derivatives of the sine at $0$ are $0, 1, 0, -1$, repeating, hence for every real $x$

$$
\sin x = \sum_{n=0}^\infty \frac{(-1)^n x^{2n+1}}{(2n+1)!}, \qquad \cos x = \sum_{n=0}^\infty \frac{(-1)^n x^{2n}}{(2n)!} .
$$

The sine series contains odd powers alone and the cosine series even powers alone, as expected of an odd and an even function.

**Exponential.** On $(-A, A)$ each derivative of $e^x$ is $e^x \le e^A$, so $M = e^A$ and $K = 1$ work. As $A$ is arbitrary, $e^x = \sum x^n/n!$ for every real $x$.

*Numbers.* Put $x = 1$ and stop at $N = 10$: the sum is $2.7182818011$. The remainder is $e^c/11!$ with $0 < c < 1$, so it is positive and less than $3/11! \approx 7.5 \times 10^{-8}$. The true error is $2.7 \times 10^{-8}$.

## A series with a finite radius: the logarithm

Let $f(x) = \ln(1+x)$ for $x > -1$. Then $f^{(n)}(x) = (-1)^{n+1}(n-1)!\,(1+x)^{-n}$ for $n \ge 1$, so the Taylor series at $0$ is

$$
\sum_{n=1}^\infty \frac{(-1)^{n+1}}{n}\,x^n = x - \frac{x^2}{2} + \frac{x^3}{3} - \cdots
$$

with radius of convergence $1$. The derivatives grow like factorials, so the theorem above does not apply. Instead, let $g(x)$ be the sum of the series for $|x| < 1$. Differentiating term by term, $g'(x) = \sum_{n \ge 1} (-x)^{n-1} = \frac{1}{1+x} = f'(x)$. Since $g(0) = 0 = f(0)$, the two functions agree on $(-1,1)$.

At $x = 1$ the remainder formula settles the matter. There $R_N(1) = \frac{(-1)^{N}}{(N+1)(1+c)^{N+1}}$ with $0 < c < 1$, so $|R_N(1)| < \frac{1}{N+1} \to 0$, and $\ln 2 = 1 - \tfrac12 + \tfrac13 - \cdots$.

The partial sums show how much the distance from the centre matters:

| $x$ | $P_4(x)$ | $P_{10}(x)$ | $P_{20}(x)$ | $\ln(1+x)$ |
|---|---|---|---|---|
| $0.5$ | $0.401042$ | $0.405435$ | $0.405465$ | $0.405465$ |
| $1$ | $0.583333$ | $0.645635$ | $0.668771$ | $0.693147$ |
| $1.5$ | $0.234375$ | $-2.4031$ | $-96.829$ | $0.916291$ |

At $x = 1.5$ the function is perfectly well behaved, but higher degree makes the approximation worse. At $x = 1$ the series converges, but slowly: after twenty terms the error is still about $0.024$. Halving the distance to $x = 0.5$ gives six decimals with the same effort. When computing, it pays to move the problem close to the centre first: $\ln 2 = -\ln\left(1 - \tfrac12\right) = \sum_{n\ge1} \frac{1}{n\,2^n}$ yields $0.693147$ after twenty terms.

## A smooth function its Taylor series misses

Define $f(x) = e^{-1/x^2}$ for $x \ne 0$ and $f(0) = 0$.

**Claim.** $f$ has derivatives of every order on the whole line, and $f^{(n)}(0) = 0$ for all $n$.

*Proof.* For $x \neq 0$ we show by induction that $f^{(n)}(x) = p_n(1/x)\,e^{-1/x^2}$ with $p_n$ a polynomial. For $n = 0$ take $p_0 = 1$. If the formula holds for $n$, the product and chain rules give

$$
f^{(n+1)}(x) = \left[ -\frac{1}{x^2}\,p_n'\!\left(\frac1x\right) + \frac{2}{x^3}\,p_n\!\left(\frac1x\right) \right] e^{-1/x^2},
$$

so $p_{n+1}(t) = -t^2 p_n'(t) + 2t^3 p_n(t)$, again a polynomial.

Next, for every polynomial $q$ we have $q(1/x)\,e^{-1/x^2} \to 0$ as $x \to 0$. It is enough to treat $q(t) = t^m$. From the exponential series, $e^{t^2} \ge t^{2m}/m!$, so with $t = 1/x$ and $m \ge 1$ we get $|t^m e^{-t^2}| \le m!\,|t|^{-m} \to 0$ as $|t| \to \infty$; the case $m = 0$ is clear.

Finally, $f^{(0)}(0) = 0$ by definition. If $f^{(n)}(0) = 0$, then

$$
\frac{f^{(n)}(h) - f^{(n)}(0)}{h} = \frac1h\, p_n\!\left(\frac1h\right) e^{-1/h^2} \to 0 \quad (h \to 0),
$$

because $t\,p_n(t)$ is a polynomial. Hence $f^{(n+1)}(0) = 0$. $\square$

The Taylor series of $f$ at $0$ is therefore $0 + 0 + 0 + \cdots$. It converges everywhere, but it equals $f$ at $x = 0$ alone, because $f(x) > 0$ for $x \neq 0$. The function leaves zero so slowly that no power of $x$ detects it: $f(0.2) \approx 1.4 \times 10^{-11}$, while $f(1) \approx 0.368$.

![Left: Taylor polynomials of $\sin x$ at $0$ of degrees 1, 5 and 9 follow the sine over longer and longer intervals. Right: $e^{-1/x^2}$ and its Taylor series at $0$, which is identically zero.](../../../figures/calculus/series/taylor-sine-and-flat-function.svg)

## Common mistakes and where it leads

- Taking convergence of the series as proof that it equals $f$. The flat function above is the counterexample; one has to show $R_N(x) \to 0$, or argue as for the logarithm.
- Using a series outside its interval of convergence, as in the last row of the table.
- Forgetting that the coefficients belong to a centre. Expanding $\ln x$ in powers of $x$ is impossible, since the function is not defined at $0$; one expands at $1$ instead.
- Substituting carelessly. Replacing $x$ by $-x^2$ in the exponential series correctly gives a series for $e^{-x^2}$ on the whole line, but in the logarithm the condition changes too: $\ln(1+2x)$ requires $|2x| < 1$ or $2x = 1$, that is, $-\tfrac12 < x \le \tfrac12$.

For functions of a complex variable the picture is simpler: a [holomorphic function](../../analysis/complex-analysis/holomorphic-functions.md) is represented by its Taylor series near each point of its domain, and [Laurent series](../../analysis/complex-analysis/laurent-series.md) extend the idea to isolated singularities. Truncated Taylor series that are useful even without convergence lead to [asymptotic expansions](../../analysis/variational-and-asymptotic-methods/asymptotic-expansions.md).
