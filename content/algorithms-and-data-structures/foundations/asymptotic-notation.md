---
id: algorithms-and-data-structures/foundations/asymptotic-notation
title: Asymptotic notation
summary: Comparing growth rates with big O, big Omega and big Theta, which ignore constants and small inputs.
prerequisites: [algorithms-and-data-structures/foundations/algorithms]
tags: [algorithms, complexity, growth-rates]
aliases: [notazione asintotica, O grande, big O notation]
references:
  - title: "Big O notation"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Big_O_notation
    license: CC-BY-SA-4.0
    note: Checked the definitions of O, Omega, Theta and little o, the use of the equals sign, and the dates of Bachmann and Knuth.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Suppose one [algorithm](algorithms.md) takes $100n$ steps on an input of size $n$ and another takes $n^2$. For $n = 10$ the second is ten times faster. For $n = 1000$ it is ten times slower, and beyond that its disadvantage keeps growing. If the first ran on a machine three times slower, the crossing point would move from 100 to 300, but there would still be one. Asymptotic notation is a language for the part of this comparison that survives such changes: how a function grows when $n$ becomes large, with constant factors and small inputs left out.

## Definitions

Let $f$ and $g$ be functions of a natural number $n$ that are positive for all large enough $n$.

**Big O** is an upper bound up to a constant. We write $f(n) = O(g(n))$ if there are constants $c > 0$ and $n_0$ such that

$$
f(n) \le c\, g(n) \quad\text{for all } n \ge n_0 .
$$

**Big Omega** is the corresponding lower bound. We write $f(n) = \Omega(g(n))$ if there are constants $c > 0$ and $n_0$ such that $f(n) \ge c\, g(n)$ for all $n \ge n_0$.

**Big Theta** means both. We write $f(n) = \Theta(g(n))$ if $f(n) = O(g(n))$ and $f(n) = \Omega(g(n))$, so that $f$ stays between two constant multiples of $g$ from some point on.

The two constants play different roles. The factor $c$ absorbs the speed of the machine and the unit in which steps are counted. The threshold $n_0$ allows a finite number of exceptions at the start. Both must be chosen once, before $n$: a "constant" that depends on $n$ would make the definition empty.

Two relations follow by rearranging the inequalities. First, $f = O(g)$ exactly when $g = \Omega(f)$, with $1/c$ in place of $c$. Second, the bounds chain: if $f \le c_1 g$ from $n_1$ on and $g \le c_2 h$ from $n_2$ on, then $f \le c_1c_2 h$ from $\max(n_1, n_2)$ on, so $f = O(g)$ and $g = O(h)$ give $f = O(h)$.

The equals sign is a convention and not an equality. $O(g)$ is really the set of all functions with such a bound, and "$f = O(g)$" says that $f$ belongs to it. It is read from left to right only: $n = O(n^2)$ is true and $O(n^2) = n$ is not written.

## A worked example

Take $f(n) = 3n^2 + 10n + 5$. We show that $f(n) = \Theta(n^2)$ by exhibiting the constants.

*Lower bound.* Since $10n + 5 > 0$, we have $f(n) \ge 3n^2$ for every $n \ge 0$. So $c = 3$ works from $n_0 = 1$.

*Upper bound.* We try $c = 4$. The inequality $3n^2 + 10n + 5 \le 4n^2$ is equivalent to $n^2 - 10 n \ge 5$, that is, $n(n - 10) \ge 5$. At $n = 10$ the left side is 0 and the inequality fails. At $n = 11$ it is 11, and from there it increases. So $c = 4$ works with $n_0 = 11$, and the values agree: $f(10) = 405 > 400$ but $f(11) = 478 \le 484$.

The constants are not unique. With $c = 18$ the bound holds from $n_0 = 1$, because $10n \le 10n^2$ and $5 \le 5n^2$ for $n \ge 1$. What matters is that some pair exists.

![The ratio of f(n) = 3n² + 10n + 5 to n², for n from 1 to 1000 on a logarithmic axis. It starts at 18, enters the shaded band between the constants 3 and 4 at n = 11 and stays there, approaching 3. Staying inside such a band from some point on is what f(n) = Θ(n²) means.](../../../figures/algorithms-and-data-structures/foundations/theta-ratio-band.svg)

The same reasoning covers every polynomial. If $f(n) = a_k n^k + \dots + a_1 n + a_0$ with $a_k > 0$, then

$$
\frac{f(n)}{n^k} = a_k + \frac{a_{k-1}}{n} + \dots + \frac{a_0}{n^k} \to a_k ,
$$

so the ratio eventually lies between $a_k/2$ and $2a_k$, and $f(n) = \Theta(n^k)$. Only the degree is left.

## Comparing functions by a limit

The ratio $f(n)/g(n)$ often has a limit $L$, and then the limit decides the matter. If $0 < L < \infty$, the ratio is eventually between $L/2$ and $2L$, so $f = \Theta(g)$. If $L = 0$, then $f = O(g)$ but $f$ is not $\Omega(g)$, since no positive lower bound on the ratio can hold. This case, "strictly smaller growth", is written $f = o(g)$, little o. If $L = \infty$, the roles are exchanged.

The most important use is the ordering of the common growth rates. For constants $k > 0$ and $b > 1$,

$$
\log n = o(n^k), \qquad n^k = o(b^n) .
$$

*Exponentials beat powers.* Let $r_n = n^k/b^n$. Then

$$
\frac{r_{n+1}}{r_n} = \frac1b\left(1 + \frac1n\right)^k \to \frac1b < 1 .
$$

Choose a number $q$ between $1/b$ and 1. From some $N$ on, each term is at most $q$ times the previous one, so $r_n \le r_N\, q^{n-N} \to 0$.

*Powers beat logarithms.* Put $x = \log_2 n$, so that $n^k = (2^k)^x$. Then $\log_2 n/n^k = x/(2^k)^x$, which tends to 0 as $x \to \infty$ by the previous result with base $b = 2^k > 1$. (For $x$ between two integers $m$ and $m+1$, the ratio is at most $(m+1)/b^m$, which also tends to 0.)

"Eventually" can be late. The function $n^{10}$ is larger than $2^n$ for every $n$ from 2 to 58, and from $n = 59$ on the exponential stays ahead.

| $n$ | $\log_2 n$ | $n\log_2 n$ | $n^2$ | $n^3$ | $2^n$ |
|---|---|---|---|---|---|
| 10 | 3.3 | 33 | 100 | 1000 | 1024 |
| 100 | 6.6 | 664 | $10^4$ | $10^6$ | $1.3\times10^{30}$ |
| 1000 | 10.0 | 9966 | $10^6$ | $10^9$ | $1.1\times10^{301}$ |

## Rules for calculating

**Sums keep the largest term.** $f + g = \Theta(\max(f, g))$, because $\max(f, g) \le f + g \le 2\max(f, g)$ wherever both are positive. So $n^2 + n\log n = \Theta(n^2)$.

**Products multiply.** If $f_1 = O(g_1)$ and $f_2 = O(g_2)$, then $f_1 f_2 = O(g_1 g_2)$, with the product of the two constants.

**The base of a logarithm does not matter**, as long as it is a constant greater than 1. Since $\log_a n = \log_b n/\log_b a$, two logarithms differ by a constant factor, and we simply write $O(\log n)$.

**Constant functions** are $\Theta(1)$. An operation "takes $O(1)$ time" if its time is bounded by a number that does not depend on $n$.

As an application, $\log_2(n!) = \Theta(n\log n)$. The sum $\log_2 1 + \log_2 2 + \dots + \log_2 n$ has $n$ terms, each at most $\log_2 n$, so it is at most $n\log_2 n$. At least $n/2$ of its terms are at least $\log_2(n/2)$, so it is at least $\frac n2(\log_2 n - 1)$, which is at least $\frac14 n\log_2 n$ once $\log_2 n \ge 2$, that is, for $n \ge 4$.

## Common mistakes

**Reading O as "exactly".** The statement $n = O(n^2)$ is true. An algorithm described as $O(n^2)$ may be much faster than that. To say that a bound is tight, use $\Theta$.

**Saying "at least $O(n^2)$".** O is an upper bound, so this says nothing. The intended symbol is $\Omega$.

**Tying O to the worst case.** The notation compares functions. Worst-case time is one function of $n$ and best-case time is another, and each has its own upper and lower bounds.

**Dropping constants in an exponent.** $2^{2n}$ is not $O(2^n)$, because the ratio $2^{2n}/2^n = 2^n$ is unbounded. Similarly $n^2$ and $n^3$ differ by more than a constant factor, although $\log n^2 = 2\log n$ and $\log n^3 = 3\log n$ do not.

**Adding a growing number of terms.** Each of the terms $1, 2, \dots, n$ is $O(n)$, but their sum $n(n+1)/2$ is $\Theta(n^2)$. The sum rule applies to a fixed number of terms.

**Expecting every pair to be comparable.** Let $f(n) = n$ for even $n$ and $f(n) = n^3$ for odd $n$. Then $f$ is neither $O(n^2)$ nor $\Omega(n^2)$.

Finally, the notation deliberately hides what sometimes matters in practice. For inputs known to be small, $100n$ against $n^2$ is decided by the constant.

## Where this leads

The letter O was introduced in number theory by Paul Bachmann in 1894, and Donald Knuth proposed the present computer science meanings of $\Omega$ and $\Theta$ in 1976. Analytic number theorists still use $\Omega$ in a different, weaker sense, in which the lower bound need hold only for infinitely many $n$.

The next page, on the [analysis of algorithms](analysis-of-algorithms.md), produces the functions to which this notation is applied, by counting the steps and the memory that an algorithm uses.
