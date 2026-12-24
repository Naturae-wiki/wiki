---
id: real-analysis/measure-theory/measurable-functions
title: "Measurable functions"
summary: "Functions compatible with a measure, their limits, and approximation by functions with finitely many values."
prerequisites: [real-analysis/measure-theory/measures-and-sigma-algebras]
tags: [measure-theory, real-analysis, functions]
aliases: [funzioni misurabili, funzioni semplici]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "An Infinitely Large Napkin, chapter Measure spaces"
    author: "Evan Chen"
    url: "https://github.com/vEnhance/napkin/blob/main/tex/measure/measure-space.tex"
    license: "CC-BY-SA-4.0"
    note: "Checked the definition by preimages, that continuous functions are Borel measurable, the failure for Lebesgue sets, and almost everywhere."
  - title: "An Infinitely Large Napkin, chapters Lebesgue integration and Swapping order with Lebesgue integrals"
    author: "Evan Chen"
    url: "https://github.com/vEnhance/napkin/blob/main/tex/measure/swapsum.tex"
    license: "CC-BY-SA-4.0"
    note: "Checked simple functions (lebesgue-int.tex) and the measurability of the lower and upper limits of a sequence."
---

To average a quantity over a space, we need to answer questions such as "how large is the region where the quantity exceeds 5?" A function is measurable when every question of this kind has an answer, that is, when the region in question is one of the sets whose size is defined. The condition is mild. It survives the operations of algebra and, unlike continuity, it survives limits. That robustness is the main reason for working with it.

## Definition and a practical test

Let $X$ be a set with a sigma-algebra $\mathcal{A}$, as in [measures and sigma-algebras](measures-and-sigma-algebras.md). A function $f : X \to \mathbb{R}$ is **measurable** if $f^{-1}(B) \in \mathcal{A}$ for every Borel set $B \subseteq \mathbb{R}$. Checking all Borel sets would be hopeless, but half-lines are enough.

**Theorem.** $f : X \to \mathbb{R}$ is measurable if and only if $\{f > a\} = \{x \in X : f(x) > a\}$ is in $\mathcal{A}$ for every real $a$.

*Proof.* The set $\{f > a\}$ is the preimage of the Borel set $(a, \infty)$, so the condition is necessary. For the converse let

$$
\mathcal{C} = \{ B \subseteq \mathbb{R} : f^{-1}(B) \in \mathcal{A} \}.
$$

Preimages respect set operations: $f^{-1}(B^c) = f^{-1}(B)^c$ and $f^{-1}(\bigcup_n B_n) = \bigcup_n f^{-1}(B_n)$. Since $\mathcal{A}$ is a sigma-algebra and $f^{-1}(\varnothing) = \varnothing$, it follows that $\mathcal{C}$ is a sigma-algebra on $\mathbb{R}$. By hypothesis it contains each half-line $(a, \infty)$. Hence it contains $[b, \infty) = \bigcap_n (b - \frac1n, \infty)$, the complement $(-\infty, b)$, and the open interval $(a, b) = (a, \infty) \cap (-\infty, b)$. Every open subset of $\mathbb{R}$ is a countable union of open intervals, for instance of those with rational endpoints that it contains. So $\mathcal{C}$ contains the open sets, and therefore the sigma-algebra they generate, which is the Borel one. $\blacksquare$

The same argument works with $\ge$, $<$ or $\le$ in place of $>$. For functions with values in $[-\infty, +\infty]$, which are useful when taking limits, we take the condition on $\{f > a\}$ as the definition.

## First examples

- An **indicator function** $\mathbf{1}_A$, equal to $1$ on $A$ and $0$ elsewhere, is measurable exactly when $A \in \mathcal{A}$. The set $\{\mathbf{1}_A > a\}$ is $X$ for $a < 0$, $A$ for $0 \le a < 1$, and $\varnothing$ for $a \ge 1$.
- A [continuous](../../calculus/limits-and-continuity/continuity.md) function $f : \mathbb{R} \to \mathbb{R}$ is Borel measurable, because $\{f > a\}$ is open.
- A monotone function on $\mathbb{R}$ is Borel measurable, since $\{f > a\}$ is empty, a half-line, or all of $\mathbb{R}$. It may have infinitely many jumps.
- If $\mathcal{A}$ is the family of all subsets, every function is measurable. If $\mathcal{A} = \{\varnothing, X\}$ with $X$ nonempty, just the constants are.

In probability a measurable function on the space of outcomes is called a [random variable](../../probability-and-statistics/probability/random-variables.md), and $\{f > a\}$ is an event.

## Algebra and limits

**Sums and products.** Let $f, g : X \to \mathbb{R}$ be measurable. Then $f + g$ is measurable, because

$$
\{f + g > a\} = \bigcup_{q \in \mathbb{Q}} \{f > q\} \cap \{g > a - q\}.
$$

Indeed, if $f(x) + g(x) > a$, there is a rational $q$ with $a - g(x) < q < f(x)$; conversely, $f(x) > q$ and $g(x) > a - q$ add up to $f(x) + g(x) > a$. The union is countable, which is why rationals were used. Multiples $cf$ are immediate from the definition. The square $f^2$ is measurable, since $\{f^2 > a\}$ is $X$ for $a < 0$ and $\{f > \sqrt{a}\} \cup \{f < -\sqrt{a}\}$ for $a \ge 0$. The product then follows from $fg = \frac12 \bigl( (f + g)^2 - f^2 - g^2 \bigr)$.

**Suprema and limits.** Let $f_1, f_2, \dots$ be measurable functions with values in $[-\infty, +\infty]$. Then $\sup_n f_n$ is measurable, because a supremum exceeds $a$ exactly when some term does:

$$
\{ \sup_n f_n > a \} = \bigcup_{n=1}^{\infty} \{ f_n > a \}.
$$

Also $\inf_n f_n = -\sup_n (-f_n)$ is measurable, and so are

$$
\limsup_{n \to \infty} f_n = \inf_{n} \, \sup_{k \ge n} f_k , \qquad
\liminf_{n \to \infty} f_n = \sup_{n} \, \inf_{k \ge n} f_k .
$$

If $f_n(x)$ converges for every $x$, the limit equals both, so **a pointwise limit of measurable functions is measurable**. Continuity has no such property: on $[0, 1]$ the functions $x^n$ are continuous, but their limit is $0$ for $x < 1$ and $1$ at $x = 1$. To keep continuity one asks for [uniform convergence](../metric-spaces/uniform-convergence.md).

## Approximation by simple functions

A **simple function** is a measurable function with finitely many real values. If its distinct values are $c_1, \dots, c_m$, then $s = \sum_i c_i \mathbf{1}_{A_i}$ with $A_i = \{s = c_i\}$. These sets are measurable, but they need not be intervals.

**Theorem.** Let $f : X \to [0, +\infty]$ be measurable. There are simple functions $0 \le s_1 \le s_2 \le \cdots$ with $s_n(x) \to f(x)$ for every $x$. If $f$ is bounded, the convergence is uniform.

*Proof.* Divide the axis of values, not the domain, into steps of height $2^{-n}$, cut off at height $n$. Define

$$
s_n(x) = \min \Bigl( n, \; \frac{ \lfloor 2^n f(x) \rfloor }{2^n} \Bigr) ,
$$

where $\lfloor t \rfloor$ is the largest integer not exceeding $t$, and $s_n(x) = n$ if $f(x) = +\infty$. The values of $s_n$ are among $0, 2^{-n}, 2 \cdot 2^{-n}, \dots, n$, so there are finitely many. The value $k 2^{-n} < n$ is taken on $\{ k 2^{-n} \le f < (k+1) 2^{-n} \}$ and the value $n$ on $\{f \ge n\}$, which are measurable sets.

*The sequence increases.* For real $t \ge 0$ the integer $2 \lfloor t \rfloor$ does not exceed $2t$, so $2 \lfloor t \rfloor \le \lfloor 2t \rfloor$. With $t = 2^n f(x)$ and division by $2^{n+1}$ this says that the rounded value does not decrease from $n$ to $n + 1$. The cap $n$ increases as well.

*It converges.* If $f(x) = +\infty$, then $s_n(x) = n \to \infty$. If $f(x)$ is finite, then for every $n \ge f(x)$ the cap has no effect and $0 \le f(x) - s_n(x) < 2^{-n}$. If $f \le M$ everywhere, this holds for all $x$ as soon as $n \ge M$, so the convergence is uniform. $\blacksquare$

**Worked example.** Let $f(x) = x^2$ on $[0, 1)$ and $n = 2$, so the steps have height $1/4$. The function $s_2$ takes the values below.

| value of $s_2$ | set | length |
|---|---|---|
| $0$ | $0 \le x < 0.5$ | $0.5$ |
| $1/4$ | $0.5 \le x < \sqrt{1/2} \approx 0.7071$ | $0.2071$ |
| $1/2$ | $0.7071 \le x < \sqrt{3/4} \approx 0.8660$ | $0.1589$ |
| $3/4$ | $0.8660 \le x < 1$ | $0.1340$ |

The lengths add up to $1$, as they must. At $x = 0.6$ we have $f = 0.36$, $s_2 = 0.25$ and $s_3 = \lfloor 2.88 \rfloor / 8 = 0.25$, then $s_4 = \lfloor 5.76 \rfloor / 16 = 0.3125$. The sequence increases, though not strictly, and each error is below $2^{-n}$.

![The function $x^2$ and its simple approximations $s_2$ (steps of height $1/4$) and $s_3$ (steps of height $1/8$). The steps have equal heights and unequal widths.](../../../figures/real-analysis/measure-theory/simple-approximation-of-square.svg)

For a function of any sign, apply the theorem to $f^+ = \max(f, 0)$ and $f^- = \max(-f, 0)$, since $f = f^+ - f^-$.

## Almost everywhere

If a measure $\mu$ is given, a property holds **almost everywhere** when the points where it fails lie in a null set. Suppose the measure is complete, meaning that all subsets of null sets are measurable, as for [Lebesgue measure](lebesgue-measure.md). If $f$ is measurable and $g = f$ almost everywhere, then $g$ is measurable: the sets $\{g > a\}$ and $\{f > a\}$ differ by a subset of a null set.

## Common mistakes

- **Uncountable suprema.** Let $V \subset \mathbb{R}$ be a set that is not Lebesgue measurable. Each $\mathbf{1}_{\{v\}}$ with $v \in V$ is measurable, but their supremum over $v \in V$ is $\mathbf{1}_V$, which is not.
- **Concluding from $|f|$.** With the same $V$, the function equal to $1$ on $V$ and $-1$ elsewhere is not measurable, while its absolute value is the constant $1$.
- **Composing freely.** If $g$ is Borel measurable and $f$ measurable, $g \circ f$ is measurable. If $g$ is only Lebesgue measurable this can fail, even with $f$ continuous.

## Where it leads

Simple functions have an obvious integral: value times size of the set, summed. The approximation theorem carries that integral over to all nonnegative measurable functions, which is how the [Lebesgue integral](lebesgue-integral.md) is built, and the stability under limits is what makes the [convergence theorems](convergence-theorems-for-integrals.md) possible.
