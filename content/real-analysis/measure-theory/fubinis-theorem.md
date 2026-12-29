---
id: real-analysis/measure-theory/fubinis-theorem
title: "Fubini's theorem"
summary: "Product measures and when a double integral can be computed in either order."
prerequisites: [real-analysis/measure-theory/convergence-theorems-for-integrals, calculus/multivariable-calculus/multiple-integrals]
tags: [measure-theory, integration]
aliases: [Teorema di Fubini, Teorema di Fubini-Tonelli, Misura prodotto]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Basic Analysis: Introduction to Real Analysis"
    author: "Jiří Lebl"
    url: "https://github.com/jirilebl/ra"
    license: "CC-BY-SA-4.0"
    note: "ch-multivar-int.tex, Iterated integrals and the Fubini theorem: the Riemann version and its counterexample. The Lebesgue version is not in this source."
  - title: "Fubini's theorem"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Fubini's_theorem"
    license: "CC-BY-SA-4.0"
    note: "Fubini and Tonelli theorems for sigma-finite measures, and both counterexamples: the diagonal with counting measure, and the integrals equal to pi/4 and -pi/4."
---

To find the area of a flat shape you can cut it into vertical strips and add up their lengths, or cut it into horizontal strips and add up those. The shape does not change, so the two totals should agree. Fubini's theorem says that they do, for areas and for integrals of functions of two variables, provided that the positive and negative parts do not both carry an infinite amount. The proviso matters: without it, the two orders of integration can give two different finite answers.

## Product measures

Let $(X, \mathcal{A}, \mu)$ and $(Y, \mathcal{B}, \nu)$ be measure spaces. Assume both are **$\sigma$-finite**: each is a countable union of sets of finite measure. The line with [Lebesgue measure](lebesgue-measure.md) is $\sigma$-finite, being the union of the intervals $[-n, n]$.

A *rectangle* is a set $A \times B$ with $A \in \mathcal{A}$ and $B \in \mathcal{B}$. The product $\sigma$-algebra $\mathcal{A} \otimes \mathcal{B}$ is the [σ-algebra generated](measures-and-sigma-algebras.md) by the rectangles. For $E \subseteq X \times Y$ the *section* of $E$ at $x$ is $E_x = \{y : (x,y) \in E\}$, and similarly $E^y = \{x : (x,y) \in E\}$. Sections of a set in $\mathcal{A} \otimes \mathcal{B}$ are measurable, because the sets with this property form a $\sigma$-algebra that contains the rectangles.

**Theorem (product measure).** For every $E \in \mathcal{A} \otimes \mathcal{B}$ the functions $x \mapsto \nu(E_x)$ and $y \mapsto \mu(E^y)$ are measurable, and

$$
\int_X \nu(E_x) \, \dd\mu(x) = \int_Y \mu(E^y) \, \dd\nu(y) .
$$

The common value, called $(\mu \times \nu)(E)$, is a measure on $\mathcal{A} \otimes \mathcal{B}$, and it gives each rectangle the value $\mu(A)\nu(B)$.

*Proof.* Suppose first that $\mu$ and $\nu$ are finite. Let $\mathcal{D}$ be the family of sets $E$ for which the statement about measurability and the equality hold.

- Rectangles are in $\mathcal{D}$: for $E = A \times B$ we have $\nu(E_x) = \nu(B)\mathbf{1}_A(x)$ and $\mu(E^y) = \mu(A)\mathbf{1}_B(y)$, and both integrals equal $\mu(A)\nu(B)$.
- $\mathcal{D}$ is closed under complements: $\nu((E^c)_x) = \nu(Y) - \nu(E_x)$, and both integrals become $\mu(X)\nu(Y)$ minus the old value. Finiteness is used here, to subtract.
- $\mathcal{D}$ is closed under countable disjoint unions: the sections are disjoint, so $\nu(E_x) = \sum_n \nu((E_n)_x)$, and [monotone convergence](convergence-theorems-for-integrals.md) lets us integrate the series term by term on both sides.

The intersection of two rectangles is a rectangle. A standard set-theoretic result, Dynkin's $\pi$-$\lambda$ theorem, which we use without proof, says that a family with these properties contains the whole generated $\sigma$-algebra. So $\mathcal{D} = \mathcal{A} \otimes \mathcal{B}$.

In the $\sigma$-finite case, choose increasing sets $X_n \uparrow X$ and $Y_n \uparrow Y$ of finite measure, apply the finite case to $E \cap (X_n \times Y_n)$, and let $n \to \infty$ by monotone convergence. Countable additivity of the common value is again the term-by-term integration of a series of nonnegative functions. $\blacksquare$

## Tonelli and Fubini

**Theorem.** Let $\mu, \nu$ be $\sigma$-finite and let $f$ be measurable with respect to $\mathcal{A} \otimes \mathcal{B}$.

1. *(Tonelli)* If $f \ge 0$, then, with values in $[0, +\infty]$,

$$
\int_{X \times Y} f \, \dd(\mu \times \nu) = \int_X \left( \int_Y f(x,y) \, \dd\nu(y) \right) \dd\mu(x) = \int_Y \left( \int_X f(x,y) \, \dd\mu(x) \right) \dd\nu(y) .
$$

2. *(Fubini)* If $f$ is real-valued and $\int |f| \, \dd(\mu \times \nu) < \infty$, then the inner integrals exist for almost every value of the outer variable, and the same equalities hold with finite values.

*Proof.* For $f = \mathbf{1}_E$, part 1 is the previous theorem. By linearity it holds for nonnegative simple functions. A nonnegative measurable $f$ is the limit of an increasing sequence of simple functions $s_n$. Monotone convergence in $Y$ gives $\int s_n(x,y) \, \dd\nu(y) \uparrow \int f(x,y) \, \dd\nu(y)$ for each $x$; in particular the limit is measurable in $x$. Monotone convergence in $X$ then gives the first equality, and exchanging the roles of $X$ and $Y$ gives the second.

For part 2 write $f = f^+ - f^-$ with $f^{\pm} \ge 0$ and $f^\pm \le |f|$. By part 1 the function $x \mapsto \int f^{\pm}(x,y) \, \dd\nu(y)$ has a finite integral, so it is finite for almost every $x$. For those $x$ the difference of the two makes sense and equals $\int f(x,y) \, \dd\nu(y)$. Subtract the two finite identities given by part 1. $\blacksquare$

In practice the two parts work as a pair: use Tonelli on $|f|$, in whichever order is easier, to check that the integral is finite; then use Fubini on $f$.

## Two worked examples

**An area in two ways.** Let $E = \{(x,y) : 0 \le x \le 1, \ 0 \le y \le x^2\}$. The vertical section at $x$ has length $x^2$. The horizontal section at $y$ is $[\sqrt{y}, 1]$, of length $1 - \sqrt{y}$. The two totals are

$$
\int_0^1 x^2 \, \dd x = \frac13, \qquad \int_0^1 (1 - \sqrt{y}) \, \dd y = 1 - \frac23 = \frac13 .
$$

![The region under $y = x^2$, cut at $x = 0.7$ into a vertical section of length $0.49$ (left) and cut at $y = 0.36$ into a horizontal section of length $0.4$ (right).](../../../figures/real-analysis/measure-theory/two-ways-to-slice.svg)

**An integral that one order cannot reach directly.** The function $(e^{-x} - e^{-2x})/x$ has no elementary antiderivative, but it is itself an integral: $\int_1^2 e^{-xy} \, \dd y = (e^{-x} - e^{-2x})/x$. The integrand $e^{-xy}$ is positive, so Tonelli applies and

$$
\int_0^\infty \frac{e^{-x} - e^{-2x}}{x} \, \dd x = \int_1^2 \left( \int_0^\infty e^{-xy} \, \dd x \right) \dd y = \int_1^2 \frac{\dd y}{y} = \ln 2 \approx 0.6931 .
$$

## What each hypothesis is for

**Integrability of $|f|$.** On the square $(0,1)^2$ take $f(x,y) = \dfrac{x^2 - y^2}{(x^2+y^2)^2}$. Since $f = \dfrac{\partial}{\partial y} \dfrac{y}{x^2+y^2}$,

$$
\int_0^1 \left( \int_0^1 f \, \dd y \right) \dd x = \int_0^1 \frac{\dd x}{1+x^2} = \frac{\pi}{4} .
$$

Exchanging $x$ and $y$ changes the sign of $f$, so the other order gives $-\frac{\pi}{4}$. Fubini is not contradicted, because $|f|$ has infinite integral: the part with $y < x$ alone contributes

$$
\int_0^1 \left( \int_0^x f \, \dd y \right) \dd x = \int_0^1 \frac{x}{2x^2} \, \dd x = \int_0^1 \frac{\dd x}{2x} = +\infty .
$$

**$\sigma$-finiteness.** On $[0,1]$ with the Borel sets let $\mu$ be Lebesgue measure and $\nu$ the counting measure, which is not $\sigma$-finite there because the interval is uncountable. Let $f$ be the indicator of the diagonal $x = y$; it is measurable, because the diagonal is the intersection over $n$ of the finite unions of squares $[\frac{k-1}{n}, \frac{k}{n}]^2$, $1 \le k \le n$. For each $x$, $\int f \, \dd\nu(y) = 1$, so the first order gives $1$. For each $y$, $\int f \, \dd\mu(x) = 0$, so the second gives $0$. Here $f \ge 0$, so even Tonelli fails.

## Common mistakes

- **Checking that both iterated integrals are finite, and stopping there.** In the example above both are finite and they differ. The iterated integral that must be finite is the one of $|f|$.
- **Expecting every section to be integrable.** The theorem promises it for almost every section. For [Riemann integrals](../../calculus/multivariable-calculus/multiple-integrals.md) the same problem appears: the function on the unit square equal to $1$ when $x = \frac12$ and $y$ is rational, and $0$ elsewhere, has double integral $0$, yet its section at $x = \frac12$ is not Riemann integrable. As a Lebesgue integral that section is harmless.
- **Forgetting to change the limits.** On a region that is not a rectangle, the inner limits depend on the outer variable, as in the example with $\sqrt{y}$.

## Where it leads

With counting measure on both factors, the theorem says when a double series can be summed by rows or by columns. In probability, a product measure is the model of two independent experiments. In analysis, the exchange of integrals is the basic step in proving that convolutions are well defined, and it is used in the theory of [$L^p$ spaces](lp-spaces.md). The formula for *changing variables in a multiple integral* is the natural companion of this one.
