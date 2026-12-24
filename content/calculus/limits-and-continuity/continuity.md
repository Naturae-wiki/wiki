---
id: calculus/limits-and-continuity/continuity
title: "Continuity"
summary: "Functions without jumps, kinds of discontinuity, and uniform continuity on closed intervals."
prerequisites: [calculus/limits-and-continuity/limits-of-functions]
tags: [continuity, functions]
aliases: ["Continuità", "Funzioni continue", "Teorema di Heine-Cantor"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Basic Analysis: Introduction to Real Analysis"
    author: "Jiří Lebl"
    url: "https://github.com/jirilebl/ra"
    license: "CC-BY-SA-4.0"
    note: "Sections on continuous functions and uniform continuity (ch-contfunc.tex): definitions, sequential criterion, uniform continuity on a closed bounded interval."
---

A function is continuous at a point if small changes of the input there produce small changes of the output. Measuring the input slightly wrong then does little harm: any required accuracy of the result can be guaranteed by measuring well enough. On an interval this matches the picture of a graph with no breaks, but the precise notion is local. It is tested one point at a time, and that raises a second question: does the same accuracy of the input suffice everywhere?

## The definition

Let $f$ be a real function with domain $S \subseteq \mathbb R$ and let $c \in S$. Then $f$ is **continuous at** $c$ if for every $\varepsilon > 0$ there is a $\delta > 0$ such that

$$
x \in S \ \text{ and } \ |x - c| < \delta \quad \Longrightarrow \quad |f(x) - f(c)| < \varepsilon.
$$

It is **continuous** if this holds at every point of its domain. Compared with the definition of a [limit of a function](limits-of-functions.md), the number $L$ has been replaced by the actual value $f(c)$. So when points of $S$ accumulate at $c$, continuity at $c$ says three things together: $f(c)$ is defined, the limit exists, and

$$
\lim_{x\to c} f(x) = f(c).
$$

At an isolated point of the domain the condition holds automatically, since for small $\delta$ the point $c$ is the only $x$ to test.

In terms of [sequences](limits-of-sequences.md), $f$ is continuous at $c$ exactly when $f(x_n) \to f(c)$ for every sequence $x_n$ in $S$ with $x_n \to c$. In short, a continuous function can be interchanged with a limit.

## Building continuous functions

Constants and the function $x$ are continuous: take any $\delta$ for the former and $\delta = \varepsilon$ for the latter. The rules for limits show that sums and products of continuous functions are continuous, and so are quotients wherever the denominator is not zero. Hence every polynomial is continuous on $\mathbb R$, and every rational function is continuous on its domain.

**Composition.** If $f$ is continuous at $c$ and $g$ is continuous at $f(c)$, with the values of $f$ in the domain of $g$, then $g \circ f$ is continuous at $c$.

*Proof.* Let $x_n \to c$ in the domain of $f$. Then $f(x_n) \to f(c)$ by continuity of $f$, and therefore $g(f(x_n)) \to g(f(c))$ by continuity of $g$. $\blacksquare$

The sine is continuous as well. From $|\sin t| \le |t|$ and the sum-to-product formula,

$$
|\sin x - \sin c| = 2\left|\sin\frac{x-c}{2}\right| \left|\cos\frac{x+c}{2}\right| \le |x-c|,
$$

so $\delta = \varepsilon$ works at every $c$. Then $\cos x = \sin(x + \pi/2)$ is continuous by composition.

## Kinds of discontinuity

Suppose $f$ is defined on an open interval containing $c$ and is not continuous at $c$. The one-sided limits tell us how it fails.

- **Removable.** The limit $L$ exists but $f(c) \ne L$. Changing one value repairs the function. Example: $f(x) = \frac{x^2-1}{x-1}$ for $x \ne 1$ and $f(1) = 3$. The limit at $1$ is $2$, so the repair is $f(1) = 2$.
- **Jump.** Both one-sided limits exist and are different real numbers. Example: the floor function, the largest integer not exceeding $x$, has left limit $1$ and right limit $2$ at $x = 2$.
- **Essential**, or of the second kind. At least one one-sided limit does not exist as a real number. The values may be unbounded, like $1/x$ near $0$ with any value assigned at $0$, or they may oscillate, like $\sin(1/x)$. No choice of $f(0)$ helps in either case.

![Three ways to be discontinuous: a removable point, a jump, and an oscillation $\sin(1/x)$ with no one-sided limits at $0$ (drawn for $|x| \ge 0.03$). Filled dots are values, open dots are missing ones.](../../../figures/calculus/limits-and-continuity/kinds-of-discontinuity.svg)

An increasing function on an open interval can have only jumps. Indeed, the values to the left of $c$ are bounded above by $f(c)$, and by monotonicity they approach their supremum, so the left limit exists and is at most $f(c)$. Likewise the right limit exists and is at least $f(c)$. If the two agree, both equal $f(c)$ and $f$ is continuous at $c$.

## Uniform continuity

In the definition above, $\delta$ may depend on the point $c$ as well as on $\varepsilon$. If one $\delta$ serves all points at once, the function is **uniformly continuous** on $S$: for every $\varepsilon>0$ there is a $\delta>0$ such that

$$
x, y \in S \ \text{ and } \ |x-y| < \delta \quad \Longrightarrow \quad |f(x) - f(y)| < \varepsilon.
$$

**Worked example.** On $[0,3]$ the function $f(x) = x^2$ satisfies

$$
|x^2 - y^2| = |x+y|\,|x-y| \le 6|x-y|,
$$

so $\delta = \varepsilon/6$ works everywhere on the interval; for $\varepsilon = 0.06$ we may take $\delta = 0.01$. The worst case is at the right end: $3^2 - 2.99^2 = 0.0599$, just inside the tolerance.

On the whole line the same function is not uniformly continuous. Take $x = n$ and $y = n + \frac1n$. Their distance $\frac1n$ is as small as we like, but

$$
y^2 - x^2 = 2 + \frac{1}{n^2} > 2,
$$

so no $\delta$ works for $\varepsilon = 2$. The graph gets steeper without limit.

**Theorem (Heine-Cantor).** A continuous function on a closed bounded interval $[a,b]$ is uniformly continuous.

*Proof.* Suppose not. Then some $\varepsilon > 0$ defeats every $\delta$. Taking $\delta = 1/n$ gives points $x_n, y_n \in [a,b]$ with

$$
|x_n - y_n| < \frac1n \qquad \text{and} \qquad |f(x_n) - f(y_n)| \ge \varepsilon .
$$

The sequence $x_n$ is bounded, so by the Bolzano-Weierstrass theorem a subsequence $x_{n_k}$ converges to some $c$. Since $a \le x_{n_k} \le b$, also $a \le c \le b$, so $f$ is defined and continuous at $c$. Moreover

$$
|y_{n_k} - c| \le |y_{n_k} - x_{n_k}| + |x_{n_k} - c| < \frac{1}{n_k} + |x_{n_k} - c| \to 0 ,
$$

so $y_{n_k} \to c$ too. By continuity $f(x_{n_k}) - f(y_{n_k}) \to f(c) - f(c) = 0$, which contradicts the fact that these differences are at least $\varepsilon$ in absolute value. $\blacksquare$

**Both hypotheses on the interval matter.** Without boundedness, $x^2$ on $[0,\infty)$ fails, as we saw. Without closedness, $1/x$ on $(0,1]$ fails: the points $\frac1n$ and $\frac{1}{n+1}$ get arbitrarily close, but their images $n$ and $n+1$ always differ by $1$. In the proof, the limit $c$ would be $0$, outside the domain.

## Common mistakes

- **Calling $1/x$ a discontinuous function.** With domain $x \neq 0$ it is continuous at every point of its domain. What is true is that no value at $0$ extends it continuously to the whole line.
- **Reading uniform continuity as "bounded slope".** A bounded slope on an interval is sufficient, not necessary. On $[0,1]$ the function $\sqrt x$ becomes vertical at $0$, yet $|\sqrt x - \sqrt y| \le \sqrt{|x-y|}$, so $\delta = \varepsilon^2$ works for all points.
- **Expecting continuity to give a tangent.** The function $|x|$ is continuous at $0$ and has a corner there, so it has no [derivative](../derivatives/derivative.md) at that point.

On closed bounded intervals continuity has two more global consequences, the [intermediate and extreme value theorems](intermediate-and-extreme-value-theorems.md). Uniform continuity is what makes continuous functions integrable in the theory of the [Riemann integral](../integrals/riemann-integral.md). The definition carries over word for word to [metric spaces](../../real-analysis/metric-spaces/metric-spaces.md), with distances in place of absolute values.
