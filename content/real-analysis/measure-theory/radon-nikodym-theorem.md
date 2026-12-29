---
id: real-analysis/measure-theory/radon-nikodym-theorem
title: "Radon-Nikodym theorem"
summary: "When one measure has a density with respect to another, and splitting a measure into continuous and singular parts."
prerequisites: [real-analysis/measure-theory/convergence-theorems-for-integrals]
tags: [measure-theory, densities]
aliases: [Teorema di Radon-Nikodym, Derivata di Radon-Nikodym, Decomposizione di Lebesgue]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "An Infinitely Large Napkin, chapter on martingales"
    author: "Evan Chen"
    url: "https://github.com/vEnhance/napkin/blob/main/tex/measure/martingale.tex"
    license: "CC-BY-SA-4.0"
    note: "Checked the definition of conditional expectation and that its existence rests on the Radon-Nikodym derivative. The theorem itself is not proved there."
  - title: "Radon–Nikodym theorem"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Radon%E2%80%93Nikodym_theorem"
    license: "CC-BY-SA-4.0"
    note: "Checked in words: sigma-finite hypotheses, existence of the density, uniqueness up to null sets, counterexample with the counting measure."
  - title: "Lebesgue's decomposition theorem"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Lebesgue's_decomposition_theorem"
    license: "CC-BY-SA-4.0"
    note: "Checked in words: existence and uniqueness of the absolutely continuous and singular parts for sigma-finite measures."
---

A metal bar has a volume and a mass. If the mass is spread through the metal, each piece has a mass equal to the integral of a density over its volume. If instead some mass sits at a single point, no density can describe it, because a point has no volume. The Radon-Nikodym theorem says that this is the one obstruction, for a wide class of measures: a measure has a density with respect to another exactly when it gives nothing to the sets that the other one ignores.

## Absolutely continuous and singular

Let $\mu$ and $\nu$ be measures on the same [σ-algebra](measures-and-sigma-algebras.md) $\mathcal{A}$ of subsets of $X$.

- $\nu$ is **absolutely continuous** with respect to $\mu$, written $\nu \ll \mu$, if $\mu(E) = 0$ implies $\nu(E) = 0$.
- $\nu$ and $\mu$ are **mutually singular**, written $\nu \perp \mu$, if there is a set $N \in \mathcal{A}$ with $\mu(N) = 0$ and $\nu(X \setminus N) = 0$. The two measures live on disjoint sets.

If $h \ge 0$ is measurable, then $\nu(E) = \int_E h \, \dd\mu$ defines a measure, by [monotone convergence](convergence-theorems-for-integrals.md), and $\nu \ll \mu$, since an integral over a set of measure zero is zero. We say that $h$ is a **density** of $\nu$ and write $h = \dfrac{\dd\nu}{\dd\mu}$. The theorem is the converse.

A point mass is the simplest singular measure. If $\delta_a(E)$ is $1$ when $a \in E$ and $0$ otherwise, then $\delta_a$ is singular with respect to [Lebesgue measure](lebesgue-measure.md): take $N = \{a\}$.

## The theorem

**Theorem.** Let $\mu$ and $\nu$ be $\sigma$-finite measures on $(X, \mathcal{A})$.

1. *(Lebesgue decomposition)* There are measures $\nu_a$ and $\nu_s$ with $\nu = \nu_a + \nu_s$, $\nu_a \ll \mu$ and $\nu_s \perp \mu$.
2. *(Radon-Nikodym)* There is a measurable $h : X \to [0, \infty)$ with $\nu_a(E) = \int_E h \, \dd\mu$ for every $E \in \mathcal{A}$. In particular, if $\nu \ll \mu$, then $\nu$ has the density $h$.
3. The decomposition is unique, and $h$ is unique up to a set of $\mu$-measure zero.

## Proof for finite measures

We prove existence for finite measures by an argument in a space of square-integrable functions, which gives both parts at once. It uses one fact from outside this page, the [Riesz representation theorem](../../functional-analysis/operators/riesz-representation-theorem.md): on the space $L^2(\lambda)$ of square-integrable functions, every continuous linear functional has the form $f \mapsto \int f g \, \dd\lambda$ for some $g \in L^2(\lambda)$.

**Step 1: a function $g$.** Let $\lambda = \mu + \nu$, a finite measure. For $f \in L^2(\lambda)$, the Cauchy-Schwarz inequality gives

$$
\left| \int f \, \dd\nu \right| \le \int |f| \, \dd\lambda \le \lambda(X)^{1/2} \left( \int f^2 \, \dd\lambda \right)^{1/2} .
$$

So $f \mapsto \int f \, \dd\nu$ is a continuous linear functional on $L^2(\lambda)$, and there is $g$ with $\int f \, \dd\nu = \int f g \, \dd\lambda$ for all $f \in L^2(\lambda)$.

**Step 2: $0 \le g \le 1$.** Take $f = \mathbf{1}_E$: then $0 \le \nu(E) = \int_E g \, \dd\lambda \le \lambda(E)$. With $E = \{g < 0\}$ the integral would be negative unless $\lambda(E) = 0$; with $E = \{g > 1\}$ it would exceed $\lambda(E)$ unless $\lambda(E) = 0$. After changing $g$ on a set of $\lambda$-measure zero we may assume $0 \le g \le 1$ everywhere.

**Step 3: the basic identity.** Since $\lambda = \mu + \nu$, moving one term to the left gives, for bounded measurable $f$,

$$
\int f (1 - g) \, \dd\nu = \int f g \, \dd\mu .
$$

**Step 4: the singular part.** Let $N = \{g = 1\}$. With $f = \mathbf{1}_N$ the left side is $0$ and the right side is $\mu(N)$. So $\mu(N) = 0$. Define $\nu_s(E) = \nu(E \cap N)$ and $\nu_a(E) = \nu(E \setminus N)$. Then $\nu = \nu_a + \nu_s$, and $\nu_s$ is singular with respect to $\mu$, because it lives on $N$.

**Step 5: the density.** Put $f = (1 + g + \cdots + g^n) \mathbf{1}_E$ in the identity. Since $(1 + g + \cdots + g^n)(1-g) = 1 - g^{n+1}$,

$$
\int_E (1 - g^{n+1}) \, \dd\nu = \int_E g (1 + g + \cdots + g^n) \, \dd\mu .
$$

Let $n \to \infty$. On $N$ the integrand on the left is $0$, and off $N$ it increases to $1$, so the left side tends to $\nu(E \setminus N) = \nu_a(E)$. On the right the integrand increases to $h = g/(1-g)$ off $N$, and $N$ does not count because $\mu(N) = 0$; set $h = 0$ there. Monotone convergence gives $\nu_a(E) = \int_E h \, \dd\mu$. This is part 2, and it shows $\nu_a \ll \mu$. $\blacksquare$

**Uniqueness of the density.** Suppose $h$ and $k$ are both densities of the same finite measure. On $E = \{h > k\}$ we get $\int_E (h - k) \, \dd\mu = 0$ with a positive integrand, so $\mu(E) = 0$; the same holds for $\{h < k\}$.

**Uniqueness of the decomposition.** Suppose $\nu_a + \nu_s = \nu_a' + \nu_s'$. Both singular parts live on a set $M$ with $\mu(M) = 0$, the union of the two null sets. Both continuous parts vanish on subsets of $M$, so $\nu_s(E) = \nu(E \cap M) = \nu_s'(E)$. Off $M$ both singular parts vanish, so $\nu_a(E) = \nu(E \setminus M) = \nu_a'(E)$.

The $\sigma$-finite case follows by cutting $X$ into countably many disjoint pieces on which both measures are finite and adding the results.

## A worked example

Let $\mu$ be Lebesgue measure on $[0,1]$. Choose $x$ uniformly in $[0,1]$ and look at $t = x^2$. The law $\rho$ of $t$ satisfies $\rho([0,t]) = \sqrt{t}$, and it has the density $h(t) = \dfrac{1}{2\sqrt{t}}$, because $\int_0^t \dfrac{\dd u}{2\sqrt{u}} = \sqrt{t}$. The density is unbounded near $0$, although $\rho$ has total mass $1$. As a check, the mean of $t$ is the same computed either way:

$$
\int_0^1 x^2 \, \dd x = \frac13, \qquad \int_0^1 t \cdot \frac{1}{2\sqrt{t}} \, \dd t = \frac12 \cdot \frac23 = \frac13 .
$$

Now toss a fair coin: on heads record $t$ as above, on tails record the number $\frac12$. The resulting law is $\nu = \frac12 \rho + \frac12 \delta_{1/2}$. Its Lebesgue decomposition is

$$
\nu_a(E) = \int_E \frac{\dd t}{4 \sqrt{t}}, \qquad \nu_s = \tfrac12 \delta_{1/2} .
$$

For instance $\nu([0, \frac14]) = \frac12 \cdot \frac12 = \frac14$, while $\nu([0,\frac12]) = \frac12 \sqrt{\frac12} + \frac12 \approx 0.854$. The jump in the graph below is the singular part.

![The function $F(t)$ of the example, the mass that $\nu$ gives to the points from $0$ to $t$. The curved pieces come from the density $1/(4\sqrt{t})$; the jump of height $1/2$ at $t = 1/2$ is the singular part.](../../../figures/real-analysis/measure-theory/density-plus-point-mass.svg)

## Working with densities

**Changing the measure in an integral.** If $\nu$ has density $h$ with respect to $\mu$, then $\int f \, \dd\nu = \int f h \, \dd\mu$ for every measurable $f \ge 0$. For an indicator this is the definition of density; it extends to simple functions by linearity and to all nonnegative functions by monotone convergence. We used it above to compute the mean of $t$. The notation $\dd\nu = \frac{\dd\nu}{\dd\mu} \, \dd\mu$ is a way to remember this rule, not a quotient of numbers.

**Chain rule.** If $\nu$ has density $h$ with respect to $\mu$, and $\mu$ has density $k$ with respect to $\lambda$, then $\nu$ has density $hk$ with respect to $\lambda$: apply the previous rule to $f = h \mathbf{1}_E$.

**The discrete case.** On a finite set where $\mu$ gives positive mass to each point, every $\nu$ is absolutely continuous and $h(x) = \nu(\{x\})/\mu(\{x\})$. If $\mu$ is the law of a fair die and $\nu$ that of a loaded one that shows six with probability $\frac12$ and each other face with probability $\frac1{10}$, then $h(6) = 3$ and $h = \frac35$ on the other faces. The mean of $h$ under the fair die is $\frac16 (3 + 5 \cdot \frac35) = 1$, as it must be, since it equals the total mass of $\nu$.

## Common mistakes

- **Dropping $\sigma$-finiteness.** On $[0,1]$ with the Borel sets let $\nu$ be Lebesgue measure and $\mu$ the counting measure. The empty set is the one set with $\mu(E) = 0$, so $\nu \ll \mu$. A density $h$ would satisfy $h(x) = \int_{\{x\}} h \, \dd\mu = \nu(\{x\}) = 0$ for every $x$, hence $\nu = 0$, which is false.
- **Thinking that singular means made of point masses.** The measure whose distribution function is the staircase of the [Cantor set](../metric-spaces/cantor-set.md) gives zero to every point and is still singular: it lives on the Cantor set, which has length zero.
- **Treating the density as defined at every point.** It can be changed on any set of $\mu$-measure zero.

## Where it leads

In probability, a random variable "with a density" is one whose law is absolutely continuous with respect to Lebesgue measure. Conditional expectation is a Radon-Nikodym derivative as well: given an integrable $X \ge 0$ and a smaller $\sigma$-algebra $\mathcal{F}$, the measure $E \mapsto \int_E X \, \dd P$ on $\mathcal{F}$ is absolutely continuous with respect to $P$, and its density on $\mathcal{F}$ is the conditional expectation of $X$. On the line, the [Lebesgue differentiation theorem](lebesgue-differentiation-theorem.md) shows how to recover a density as a limit of averages. The theorem is also the key to describing the dual of an [$L^p$ space](lp-spaces.md).
