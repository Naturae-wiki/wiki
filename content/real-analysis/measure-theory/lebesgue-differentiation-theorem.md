---
id: real-analysis/measure-theory/lebesgue-differentiation-theorem
title: "Lebesgue differentiation theorem"
summary: "Almost every point is typical of its neighbourhood, absolute continuity, and the fundamental theorem for the Lebesgue integral."
prerequisites: [real-analysis/measure-theory/convergence-theorems-for-integrals, calculus/integrals/fundamental-theorem-of-calculus]
tags: [measure-theory, differentiation]
aliases: [Teorema di differenziazione di Lebesgue, Punti di Lebesgue, Funzioni assolutamente continue]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Basic Analysis: Introduction to Real Analysis"
    author: "Jiří Lebl"
    url: "https://github.com/jirilebl/ra"
    license: "CC-BY-SA-4.0"
    note: "ch-riemann.tex, second form of the fundamental theorem; ch-multivar-int.tex, exercise on the Cantor function. The Lebesgue theorem itself is not in this source."
  - title: "Lebesgue differentiation theorem"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Lebesgue_differentiation_theorem"
    license: "CC-BY-SA-4.0"
    note: "Checked in words: convergence of averages, almost every point a Lebesgue point for locally integrable f, proof by maximal function, one-dimensional case, density theorem."
---

Take the average of a function over a small interval around a point, and shrink the interval. If the function is continuous at the point, the averages tend to its value there. An integrable function may be discontinuous everywhere, and its values can be changed on a set of measure zero without affecting any integral, so nothing can be promised at a given point. The Lebesgue differentiation theorem says that the averages converge to the right value all the same, at almost every point.

## Statement

Work on the line with Lebesgue measure, written $|E|$. A function $f$ is *locally integrable* if it is integrable on every bounded interval.

**Theorem.** Let $f : \mathbb{R} \to \mathbb{R}$ be locally integrable. Then for almost every $x$

$$
\lim_{r \to 0^+} \frac{1}{2r} \int_{x-r}^{x+r} |f(y) - f(x)| \, \dd y = 0 .
$$

A point where this holds is called a **Lebesgue point** of $f$. At such a point the averages converge to $f(x)$, because

$$
\left| \frac{1}{2r} \int_{x-r}^{x+r} f(y) \, \dd y - f(x) \right| \le \frac{1}{2r} \int_{x-r}^{x+r} |f(y) - f(x)| \, \dd y .
$$

Every point where $f$ is continuous is a Lebesgue point. For the indicator of a measurable set $E$, the theorem says that almost every point of $E$ is a *density point*: the fraction of $(x-r, x+r)$ occupied by $E$ tends to $1$.

## The maximal inequality

The proof needs control over all averages at the same time. For integrable $f$ define the **maximal function**

$$
Mf(x) = \sup_{r > 0} \frac{1}{2r} \int_{x-r}^{x+r} |f(y)| \, \dd y .
$$

**Lemma.** If $f$ is integrable and $t > 0$, then $\displaystyle |\{Mf > t\}| \le \frac{3}{t} \int |f| \, \dd y$.

*Proof.* For fixed $r$ the average is a continuous function of $x$, so $\{Mf > t\}$ is a union of open sets, hence open. Let $K$ be a compact subset of it. Each $x \in K$ is the centre of an open interval $I$ with $\int_I |f| > t |I|$. By compactness finitely many of these intervals cover $K$.

Choose from this finite list as follows: take a longest interval $I_1$; then a longest one among those disjoint from $I_1$; then a longest one among those disjoint from $I_1$ and $I_2$; and so on until none is left. The chosen intervals are disjoint. An interval $I$ that was not chosen meets some chosen $I_j$ that is at least as long as $I$ (the first chosen one that it meets), so $I$ is contained in $3I_j$, the interval with the same centre and three times the length. Hence the intervals $3I_j$ cover $K$ and

$$
|K| \le 3 \sum_j |I_j| \le \frac{3}{t} \sum_j \int_{I_j} |f| \, \dd y \le \frac{3}{t} \int |f| \, \dd y .
$$

The measure of an open set is the supremum of the measures of its compact subsets, and the lemma follows. $\blacksquare$

**Check on an example.** Let $f$ be the indicator of $[0,1]$. For $x > 1$ the best interval is the one that just reaches $0$, with $r = x$, and $Mf(x) = \dfrac{1}{2x}$. By symmetry $Mf(x) = \dfrac{1}{2(1-x)}$ for $x < 0$, and $Mf = 1$ inside $(0,1)$. For $0 < t < \frac12$ the set $\{Mf > t\}$ is the interval from $1 - \frac{1}{2t}$ to $\frac{1}{2t}$, of length $\frac1t - 1$, which is indeed at most $\frac3t$. With $t = \frac14$ the length is $3$ and the bound is $12$. Notice that $Mf$ is not integrable: it decays like $\frac{1}{2x}$.

![The maximal function of the indicator of the unit interval. Above the level $t = 1/4$ it occupies the interval from $-1$ to $2$, of length $3$.](../../../figures/real-analysis/measure-theory/maximal-function-of-interval.svg)

## Proof of the theorem

The statement at $x$ depends on the values of $f$ near $x$, so we may multiply $f$ by the indicator of $(-n, n)$ and assume that $f$ is integrable. Put

$$
Tf(x) = \limsup_{r \to 0^+} \frac{1}{2r} \int_{x-r}^{x+r} |f(y) - f(x)| \, \dd y .
$$

We must show that $Tf = 0$ almost everywhere. We use a standard fact, not proved here: for every $\varepsilon > 0$ there is a continuous function $g$, zero outside a bounded interval, with $\int |f - g| \, \dd y < \varepsilon$.

Since $g$ is continuous, $Tg = 0$. From $|f(y) - f(x)| \le |(f-g)(y)| + |g(y) - g(x)| + |(g-f)(x)|$ we get

$$
Tf(x) \le M(f-g)(x) + |f(x) - g(x)| .
$$

If $Tf(x) > 2t$, then at least one of the two terms exceeds $t$. The first does so on a set of measure at most $3\varepsilon/t$, by the lemma. The second does so on a set of measure at most $\varepsilon/t$, since $t \, |\{|f-g| > t\}| \le \int |f-g| \, \dd y$. So $\{Tf > 2t\}$ is contained in a set of measure at most $4\varepsilon/t$. This is true for every $\varepsilon$, so the set has measure zero. Taking $t = 1, \frac12, \frac13, \dots$ shows that $\{Tf > 0\}$ is a countable union of null sets. $\blacksquare$

## The fundamental theorem of calculus

**Corollary.** Let $f$ be integrable on $[a,b]$ and $F(x) = \int_a^x f(y) \, \dd y$. Then $F$ is differentiable at almost every $x$, with $F'(x) = f(x)$.

*Proof.* Extend $f$ by $0$. At a Lebesgue point $x \in (a,b)$ and for small $h > 0$,

$$
\left| \frac{F(x+h) - F(x)}{h} - f(x) \right| \le \frac1h \int_x^{x+h} |f(y) - f(x)| \, \dd y \le 2 \cdot \frac{1}{2h} \int_{x-h}^{x+h} |f(y) - f(x)| \, \dd y \to 0 .
$$

For $h < 0$ the argument is the same with $[x+h, x]$. $\blacksquare$

The [version for Riemann integrals](../../calculus/integrals/fundamental-theorem-of-calculus.md) gives $F'(x) = f(x)$ at points where $f$ is continuous; here continuity is not needed.

Which functions $F$ arise in this way? A function $F$ on $[a,b]$ is **absolutely continuous** if for every $\varepsilon > 0$ there is $\delta > 0$ such that, for every finite family of disjoint intervals $(a_i, b_i)$ in $[a,b]$ with $\sum (b_i - a_i) < \delta$, we have $\sum |F(b_i) - F(a_i)| < \varepsilon$.

An integral $F(x) = \int_a^x f$ is absolutely continuous. Indeed, let $f_n = \min(|f|, n)$. By [monotone convergence](convergence-theorems-for-integrals.md) there is $n$ with $\int (|f| - f_n) < \varepsilon/2$, and then for a set $E$ with $|E| < \varepsilon/(2n)$ we have $\int_E |f| < \varepsilon/2 + n|E| < \varepsilon$. Conversely, every absolutely continuous $F$ is differentiable almost everywhere, its derivative is integrable, and $F(x) - F(a) = \int_a^x F'(y) \, \dd y$. We state this converse without proof.

## Common mistakes

- **Believing that a derivative almost everywhere is enough.** The staircase function of the [Cantor set](../metric-spaces/cantor-set.md) is continuous, increases from $0$ to $1$, and has derivative $0$ almost everywhere, so $\int_0^1 F' = 0 \ne 1$. It is not absolutely continuous: at stage $n$ of the construction there are $2^n$ intervals of total length $(2/3)^n$, which tends to $0$, and over them $F$ rises by a total of $1$.
- **Confusing a limit of averages with a Lebesgue point.** For $f = \mathbf{1}_{[0,\infty)}$ the averages at $0$ are all equal to $\frac12$. They converge, but not to $f(0) = 1$; and even if we redefine $f(0) = \frac12$, the average of $|f(y) - \frac12|$ is $\frac12$, so $0$ is still not a Lebesgue point.
- **Reading "almost every" as "every".** Changing the value of $f$ at one Lebesgue point leaves the averages of $f$ unchanged, so they no longer converge to the value of $f$ there.

## Where it leads

The same proof works in $\mathbb{R}^n$ with balls, with $3^n$ in place of $3$. If a finite measure on the line has a density with respect to Lebesgue measure, as in the [Radon-Nikodym theorem](radon-nikodym-theorem.md), the density can be computed at almost every point as the limit of the ratios between the measure of $(x-r, x+r)$ and its length $2r$. Maximal functions are a basic tool of *harmonic analysis*, and absolutely continuous functions are the one-dimensional case of [Sobolev spaces](../../functional-analysis/operators/sobolev-spaces.md).
