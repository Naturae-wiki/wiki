---
id: calculus/limits-and-continuity/limits-of-functions
title: "Limits of functions"
summary: "The value a function approaches near a point, the epsilon-delta definition, one-sided limits and the squeeze theorem."
prerequisites: [calculus/limits-and-continuity/limits-of-sequences, calculus/functions-and-numbers/functions-and-graphs]
tags: [limits, functions]
aliases: ["Limiti di funzioni", "Teorema dei carabinieri"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Basic Analysis: Introduction to Real Analysis"
    author: "Jiří Lebl"
    url: "https://github.com/jirilebl/ra"
    license: "CC-BY-SA-4.0"
    note: "Section on limits of functions (ch-contfunc.tex): cluster points, definition, sequential criterion, one-sided limits, oscillating examples."
---

The limit of a function at a point describes what the values do nearby, and deliberately ignores what happens at the point itself. The function may be undefined there, or have an unrelated value. This is what makes limits useful: a slope, for example, is a quotient that becomes zero over zero at the point of interest, yet its values next to that point may crowd around a definite number.

## The definition

Let $f$ be a real [function](../functions-and-numbers/functions-and-graphs.md) with domain $S \subseteq \mathbb R$. Let $c$ be a **cluster point** of $S$, meaning that every interval $(c-\delta, c+\delta)$ with $\delta>0$ contains points of $S$ different from $c$. The point $c$ itself may or may not belong to $S$. We say that $f$ has **limit** $L$ at $c$, and write

$$
\lim_{x \to c} f(x) = L,
$$

if for every $\varepsilon > 0$ there is a $\delta > 0$ such that

$$
x \in S \ \text{ and } \ 0 < |x - c| < \delta \quad \Longrightarrow \quad |f(x) - L| < \varepsilon.
$$

Read it as a challenge and a reply. The challenge is a tolerance $\varepsilon$ on the output; the reply is a tolerance $\delta$ on the input that guarantees it. The condition $0 < |x-c|$ is what excludes the point $c$. The requirement that $c$ be a cluster point ensures that there is something to test: near an isolated point no $x$ would satisfy the premise, and every number $L$ would qualify as a limit.

**A limit proved from the definition.** Take $f(x) = x^2$, $c = 2$, $L = 4$. We have $|x^2 - 4| = |x-2|\,|x+2|$. If $|x - 2| < 1$ then $1 < x < 3$, so $|x + 2| < 5$. Hence with $\delta = \min(1, \varepsilon/5)$,

$$
0 < |x-2| < \delta \quad \Longrightarrow \quad |x^2 - 4| < 5 \cdot \frac{\varepsilon}{5} = \varepsilon.
$$

For $\varepsilon = 0.1$ this gives $\delta = 0.02$. Check the ends of the interval: $2.02^2 = 4.0804$ and $1.98^2 = 3.9204$, both within $0.1$ of $4$. A larger $\delta$ would also do; the definition asks for one that works, not for the best one.

## Translating to sequences

Everything known about [limits of sequences](limits-of-sequences.md) can be reused thanks to the following bridge.

**Theorem (sequential criterion).** Let $c$ be a cluster point of the domain $S$ of $f$. Then $\lim_{x\to c} f(x) = L$ if and only if $f(x_n) \to L$ for every sequence $x_n$ in $S$ with $x_n \ne c$ and $x_n \to c$.

*Proof.* Suppose the limit is $L$, and let $x_n \to c$ with $x_n \in S$, $x_n \neq c$. Given $\varepsilon$, take the $\delta$ of the definition. There is an $N$ with $0 < |x_n - c| < \delta$ for $n \ge N$, so $|f(x_n) - L| < \varepsilon$ for those $n$. Thus $f(x_n) \to L$.

Conversely, suppose that $L$ is not the limit. Then some $\varepsilon > 0$ defeats every $\delta$. Using $\delta = 1/n$ for each positive integer $n$, we find $x_n \in S$ with $0 < |x_n - c| < 1/n$ and $|f(x_n) - L| \ge \varepsilon$. So $x_n \to c$, while $f(x_n)$ does not converge to $L$. $\blacksquare$

Two consequences follow at once. The limit is unique, because limits of sequences are. And limits respect sums, products and quotients (when the denominator's limit is not zero), because the same rules hold along each sequence.

The criterion is also the standard way to show that a limit does not exist. Consider $\sin(1/x)$ at $c=0$. Along $x_n = \frac{1}{2\pi n}$ its values are all $0$; along $x_n = \frac{1}{2\pi n + \pi/2}$ they are all $1$. Both sequences tend to $0$, so no $L$ can serve for both.

## One-sided limits

If only the points $x > c$ of the domain are used, we get the **right limit** $\lim_{x\to c^+} f(x)$; with $x < c$ we get the **left limit** $\lim_{x \to c^-} f(x)$.

When $c$ can be approached from both sides within the domain, the limit equals $L$ if and only if both one-sided limits exist and equal $L$. One direction is immediate, since the $\delta$ of the full limit works on each side. For the other, let $\delta_1$ and $\delta_2$ work for $\varepsilon$ on the right and on the left: then $\delta = \min(\delta_1, \delta_2)$ works on both.

For $f(x) = |x|/x$, defined for $x \ne 0$, the right limit at $0$ is $1$ and the left limit is $-1$. They differ, so there is no limit at $0$.

Similar definitions cover other cases. We write $\lim_{x\to\infty} f(x) = L$ if for every $\varepsilon > 0$ there is an $M$ such that $|f(x) - L| < \varepsilon$ for all $x > M$ in the domain, which must be unbounded above. We write $\lim_{x \to c} f(x) = \infty$ if for every $K$ there is a $\delta > 0$ such that $f(x) > K$ whenever $x$ is in the domain and $0 < |x - c| < \delta$. In this second case the symbol $\infty$ describes a behaviour; it is not a number $L$.

## The squeeze theorem

**Theorem.** Suppose $g(x) \le f(x) \le h(x)$ for all $x \neq c$ in the common domain $S$ within some distance $\delta_0 > 0$ of $c$. If $g$ and $h$ both have limit $L$ at $c$, so does $f$.

*Proof.* Given $\varepsilon$, choose $\delta \le \delta_0$ such that $0<|x-c|<\delta$ forces both $g(x) > L - \varepsilon$ and $h(x) < L + \varepsilon$. Then $L - \varepsilon < g(x) \le f(x) \le h(x) < L + \varepsilon$. $\blacksquare$

Because $|\sin(1/x)| \le 1$, we have $-|x| \le x \sin(1/x) \le |x|$ for $x \neq 0$, so $x\sin(1/x) \to 0$ at $0$, although the factor $\sin(1/x)$ has no limit there. The product rule could not have been used here, because it needs both factors to have a limit.

![The function $x \sin(1/x)$ (blue) is trapped between $-|x|$ and $|x|$ (red), so it tends to $0$ at the origin although it oscillates ever faster. The curve is drawn for $|x| \ge 0.02$.](../../../figures/calculus/limits-and-continuity/squeezed-oscillation.svg)

**A fundamental limit.** Let $0 < x < \pi/2$ be an angle in radians. In the unit circle compare three nested regions: the triangle with two sides of length $1$ enclosing the angle $x$, of area $\frac12 \sin x$; the circular sector, of area $\frac12 x$; and the right triangle with legs $1$ and $\tan x$, of area $\frac12\tan x$. So $\sin x < x < \tan x$. Dividing $\sin x$ by these three positive quantities reverses the order:

$$
\cos x < \frac{\sin x}{x} < 1.
$$

All three expressions are even, so this holds for $-\pi/2 < x < 0$ too. Moreover $0 \le 1 - \cos x = 2\sin^2(x/2) \le x^2/2$, so $\cos x \to 1$ by squeezing. A second squeeze yields

$$
\lim_{x\to 0} \frac{\sin x}{x} = 1.
$$

Numerically, at $x = 0.1$ the quotient is $0.99833$, which lies between $\cos 0.1 = 0.99500$ and $1$. In degrees the limit would be $\pi/180$, not $1$.

## Common mistakes

- **Substituting without thought.** Plugging in $x = c$ gives the limit exactly when the function is continuous at $c$. For $\frac{x^2-1}{x-1}$ at $1$ it gives nothing, but for $x \ne 1$ the quotient equals $x + 1$, so the limit is $2$.
- **Concluding from a table of values.** At $x = 0.1, 0.01, 0.001, \dots$ the function $\sin(\pi/x)$ is always $0$, and yet it has no limit at $0$. One sequence can refute a proposed limit but cannot establish one.
- **Composing limits carelessly.** From $f(x) \to b$ at $c$ and $g(y) \to L$ at $b$ it does not follow that $g(f(x)) \to L$. Take $f(x) = 0$ for all $x$, and $g(y) = 0$ for $y \neq 0$ with $g(0) = 1$: here $L = 0$, but $g(f(x)) = 1$ always. Continuity of $g$ at $b$ repairs the statement.

When the limit agrees with the value, the function is called continuous, the subject of [continuity](continuity.md). Applied to a quotient of differences, the limit becomes the [derivative](../derivatives/derivative.md). Indeterminate quotients are often handled by [L'Hôpital's rule](../derivatives/lhopitals-rule.md).
