---
id: real-analysis/measure-theory/lp-spaces
title: "Lp spaces"
summary: "Spaces of functions with integrable powers, with the Hölder and Minkowski inequalities and completeness."
prerequisites: [real-analysis/measure-theory/convergence-theorems-for-integrals, real-analysis/metric-spaces/complete-metric-spaces, calculus/functions-and-numbers/inequalities]
tags: [measure-theory, function-spaces]
aliases: [Spazi Lp, Disuguaglianza di Hölder, Teorema di Riesz-Fischer]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "An Infinitely Large Napkin, chapter on Fourier series"
    author: "Evan Chen"
    url: "https://github.com/vEnhance/napkin/blob/main/tex/linalg/fourier.tex"
    license: "CC-BY-SA-4.0"
    note: "Checked the definition of the space of square-integrable functions on an interval (the case p = 2). The general case is not in this source."
  - title: "Lp space"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Lp_space"
    license: "CC-BY-SA-4.0"
    note: "Identification almost everywhere, essential supremum, triangle inequality for p >= 1 and its failure for p < 1, completeness. Read as text without formulas."
  - title: "Hölder's inequality"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/H%C3%B6lder%27s_inequality"
    license: "CC-BY-SA-4.0"
    note: "Conjugate exponents, measurable functions on any measure space, use in proving Minkowski. Read as text without formulas."
---

How large is a function? One answer is the area under its absolute value; another is its highest value. Between the two there is a whole scale of answers: raise the absolute value to a power, integrate, and take the root. A small power pays attention to how widely the function is spread, a large one to how tall its peaks are. Each choice turns a set of functions into a space with a distance, and thanks to the Lebesgue integral these spaces have no holes: every sequence that ought to converge does.

## Definition

Let $(X, \mathcal{A}, \mu)$ be a measure space and $1 \le p < \infty$. For a [measurable function](measurable-functions.md) $f$ put

$$
\|f\|_p = \left( \int |f|^p \, \dd\mu \right)^{1/p} .
$$

The space $L^p(\mu)$ consists of the measurable functions with $\|f\|_p < \infty$, where two functions that are equal almost everywhere count as the same element. This identification is needed because $\|f\|_p = 0$ says that $f = 0$ almost everywhere, not everywhere. For $p = \infty$, $\|f\|_\infty$ is the least number $M$ such that $|f| \le M$ almost everywhere, or $+\infty$ if there is none, and $L^\infty(\mu)$ is defined in the same way.

**Example.** On $(0,1)$ with Lebesgue measure let $f(x) = x^{-1/3}$. Then $\int_0^1 x^{-p/3} \, \dd x$ is finite exactly when $p < 3$, and in that case it equals $\frac{1}{1 - p/3}$. So $\|f\|_1 = \frac32$ and $\|f\|_2 = \sqrt{3} \approx 1.732$, while $f$ is not in $L^3$. On $(1, \infty)$ the condition for the same function is reversed: the integral is finite when $p > 3$. In general neither of two spaces $L^p$ and $L^q$ contains the other.

## Hölder's inequality

Two exponents $p, q \in (1, \infty)$ are *conjugate* if $\frac1p + \frac1q = 1$. The pair $1, \infty$ is conjugate too.

**Lemma (Young).** If $a, b \ge 0$ and $p, q \in (1,\infty)$ are conjugate, then $ab \le \dfrac{a^p}{p} + \dfrac{b^q}{q}$, with equality exactly when $a^p = b^q$.

*Proof.* If $ab = 0$ the inequality is clear, and equality forces $a = b = 0$. Otherwise write $a = e^{s/p}$ and $b = e^{t/q}$. The exponential is strictly convex, so $e^{s/p + t/q} \le \frac1p e^s + \frac1q e^t$, with equality exactly when $s = t$. This is the claim, since $e^s = a^p$ and $e^t = b^q$. $\blacksquare$

**Theorem (Hölder).** If $p, q$ are conjugate, $f \in L^p$ and $g \in L^q$, then $fg \in L^1$ and

$$
\int |fg| \, \dd\mu \le \|f\|_p \, \|g\|_q .
$$

*Proof.* For $p = 1$, $q = \infty$, integrate $|fg| \le |f| \, \|g\|_\infty$. Now let $p, q \in (1, \infty)$. If one of the norms is $0$, then $fg = 0$ almost everywhere. Otherwise apply Young's inequality with $a = |f(x)|/\|f\|_p$ and $b = |g(x)|/\|g\|_q$ and integrate:

$$
\frac{1}{\|f\|_p \|g\|_q} \int |fg| \, \dd\mu \le \frac1p \cdot \frac{\int |f|^p \, \dd\mu}{\|f\|_p^p} + \frac1q \cdot \frac{\int |g|^q \, \dd\mu}{\|g\|_q^q} = \frac1p + \frac1q = 1 . \qquad \blacksquare
$$

**A check with numbers.** On $(0,1)$ let $f(x) = x$ and $g(x) = x^2$, so $\int fg = \frac14$. With $p = q = 2$ the bound is $\frac{1}{\sqrt3} \cdot \frac{1}{\sqrt5} \approx 0.258$. With $p = 3$ and $q = \frac32$ it is $\left(\frac14\right)^{1/3} \left(\frac14\right)^{2/3} = \frac14$: equality, as Young's lemma predicts, because $f^3 = g^{3/2} = x^3$.

**On a space of finite measure** the spaces are nested. Let $1 \le r < p < \infty$ and apply Hölder to $|f|^r \cdot 1$ with exponent $p/r$:

$$
\|f\|_r \le \mu(X)^{\frac1r - \frac1p} \, \|f\|_p .
$$

So $L^p \subseteq L^r$. In the example above, $\|f\|_1 = 1.5 \le 1.732 \approx \|f\|_2$.

The word "finite" cannot be dropped here, and the example $x^{-1/3}$ on $(1,\infty)$ shows why. A function on a set of finite measure can fail to be in $L^p$ through its peaks, and high powers make peaks worse. On a set of infinite measure it can also fail through a long tail, and there it is the low powers that are worse, because raising a small number to a higher power makes it smaller.

## Minkowski's inequality

**Theorem (Minkowski).** If $1 \le p \le \infty$ and $f, g \in L^p$, then $\|f + g\|_p \le \|f\|_p + \|g\|_p$.

*Proof.* For $p = 1$ and $p = \infty$ this follows from $|f+g| \le |f| + |g|$. Let $1 < p < \infty$ and let $q = \frac{p}{p-1}$ be the conjugate exponent. First, $|f+g|^p \le 2^p (|f|^p + |g|^p)$, so $\|f+g\|_p$ is finite. Next,

$$
\int |f+g|^p \, \dd\mu \le \int |f| \, |f+g|^{p-1} \, \dd\mu + \int |g| \, |f+g|^{p-1} \, \dd\mu .
$$

Since $(p-1)q = p$, the function $|f+g|^{p-1}$ has $L^q$ norm equal to $\left( \int |f+g|^p \right)^{1/q} = \|f+g\|_p^{p-1}$. By Hölder,

$$
\|f+g\|_p^p \le \left( \|f\|_p + \|g\|_p \right) \|f+g\|_p^{p-1} .
$$

If $\|f+g\|_p = 0$ there is nothing to prove; otherwise divide by $\|f+g\|_p^{p-1}$, which is finite. $\blacksquare$

So $\|\cdot\|_p$ is a norm. In the plane, with counting measure on two points, the unit balls show how the norm changes with $p$; the triangle inequality is the statement that the ball is convex.

![The curves $|x|^p + |y|^p = 1$ for $p = 1/2$ (dashed), $1$, $2$ and $4$. For $p$ at least $1$ they enclose a convex set; for $p = 1/2$ they do not.](../../../figures/real-analysis/measure-theory/unit-balls-in-the-plane.svg)

**Why $p \ge 1$.** Take $p = \frac12$ on $(0,1)$, with $f = \mathbf{1}_{(0,1/2)}$ and $g = \mathbf{1}_{(1/2,1)}$. The formula gives $\left(\frac12\right)^2 = \frac14$ for each of the two, and $1$ for their sum. Since $1 > \frac14 + \frac14$, the triangle inequality fails.

## Completeness

**Theorem (Riesz-Fischer).** For $1 \le p \le \infty$ the space $L^p(\mu)$ is [complete](../metric-spaces/complete-metric-spaces.md): every Cauchy sequence converges in norm.

*Proof for $p < \infty$.* Let $(f_n)$ be a Cauchy sequence. Choose indices $n_1 < n_2 < \cdots$ with $\|f_{n_{k+1}} - f_{n_k}\|_p \le 2^{-k}$, and let

$$
G_K = |f_{n_1}| + \sum_{k=1}^{K} |f_{n_{k+1}} - f_{n_k}|, \qquad G = \lim_{K \to \infty} G_K .
$$

By Minkowski $\|G_K\|_p \le \|f_{n_1}\|_p + 1$, and by [monotone convergence](convergence-theorems-for-integrals.md) $\int G^p \, \dd\mu = \lim_K \int G_K^p \, \dd\mu < \infty$. So $G$ is finite almost everywhere. At each point where it is finite, the series $f_{n_1} + \sum_k (f_{n_{k+1}} - f_{n_k})$ converges absolutely; that is, $f_{n_k}$ converges to a limit $f$. Put $f = 0$ elsewhere.

Now $|f| \le G$, so $f \in L^p$, and $|f - f_{n_k}|^p \le (2G)^p$, which is integrable. By dominated convergence $\|f - f_{n_k}\|_p \to 0$. Finally $\|f - f_n\|_p \le \|f - f_{n_k}\|_p + \|f_{n_k} - f_n\|_p$, and both terms are small when $n$ and $n_k$ are large, because the sequence is Cauchy.

*Proof for $p = \infty$.* Outside one set of measure zero, $|f_n - f_m| \le \|f_n - f_m\|_\infty$ for all $n, m$, a countable union of null sets being null. There the sequence is uniformly Cauchy, so it converges uniformly. $\blacksquare$

The Lebesgue integral is essential in this proof. With Riemann integrals the limit may leave the space. List the rationals of $(0,1)$ as $q_1, q_2, \dots$ and let $f_n$ be the indicator of the union of the open intervals centred at $q_k$, for $k \le n$, of length $4^{-k}$. The sequence is Cauchy in every $L^p$ with $p < \infty$, since $f_n$ and $f_m$ differ on a set of measure at most $\sum_{k > \min(n,m)} 4^{-k}$. Its limit is the indicator of a dense open set of length at most $\frac13$. Changing this function on a null set does not make it Riemann integrable: every small interval inside $(0,1)$ meets the open set in a set of positive length, so it still contains points where the function is $1$, so all upper sums are at least $1$, while its integral is at most $\frac13$.

## Common mistakes

- **Taking convergence in norm for convergence at points.** On $[0,1)$ list the indicators of $[0,1)$, then of the two halves, then of the four quarters, and so on. The norms $\|f_n\|_p$ tend to $0$ for $p < \infty$, but at each point the sequence takes the value $1$ infinitely often. The proof above gives pointwise convergence almost everywhere for a subsequence.
- **Using the nesting on a space of infinite measure.** On $(1,\infty)$ the function $1/x$ is in $L^2$ but not in $L^1$.
- **Asking for the value of an element of $L^p$ at a point.** For Lebesgue measure a point has measure zero, so the value depends on the representative.

## Where it leads

The spaces $L^p$ are standard examples of [Banach spaces](../../functional-analysis/banach-spaces/normed-and-banach-spaces.md). For $p = 2$ the norm comes from the inner product $\int fg \, \dd\mu$, and this is the setting of Fourier series. For $1 < p < \infty$ Hölder's inequality is the first half of the description of the [dual space](../../functional-analysis/banach-spaces/dual-spaces-and-weak-convergence.md) of $L^p$ as $L^q$; the second half uses the [Radon-Nikodym theorem](radon-nikodym-theorem.md).
