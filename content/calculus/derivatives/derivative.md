---
id: calculus/derivatives/derivative
title: "Derivative"
summary: "The instantaneous rate of change as a limit of slopes, the tangent line and the best linear approximation."
prerequisites: [calculus/limits-and-continuity/limits-of-functions]
tags: [derivative, tangent-line, linear-approximation]
aliases: [derivata, rapporto incrementale, retta tangente]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Basic Analysis: Introduction to Real Analysis"
    author: "Jiří Lebl"
    url: "https://github.com/jirilebl/ra"
    license: "CC-BY-SA-4.0"
    note: "Section 4.1 (ch-der.tex): definition, endpoints allowed, square root and absolute value examples, differentiable implies continuous."
---

A car covers 150 km in two hours, so its average speed is 75 km/h. The speedometer, however, shows a speed at each moment, and a single moment contains no distance and no time to divide. The way out is to compute average speeds over shorter and shorter intervals around that moment and ask whether they settle on one number. If they do, that number is the instantaneous rate of change. On a graph, the same procedure turns the slope of a line through two points into the slope of a line at one point. This number is the derivative, and it answers a further question at no extra cost: which straight line imitates the function best near the chosen point?

## From average slopes to a limit

Let $I$ be an interval with more than one point, $f\colon I\to\mathbb{R}$ a function and $c$ a point of $I$. For $x\in I$, $x\neq c$, the **difference quotient**

$$
\frac{f(x)-f(c)}{x-c}
$$

is the slope of the secant, the line through $(c,f(c))$ and $(x,f(x))$. It is not defined at $x=c$, which is why a [limit](../limits-and-continuity/limits-of-functions.md) is needed.

**Definition.** The function $f$ is *differentiable at* $c$ if the limit

$$
f'(c)=\lim_{x\to c}\frac{f(x)-f(c)}{x-c}
$$

exists as a real number. This number is the **derivative** of $f$ at $c$. If $f$ is differentiable at every point of $I$, the function $f'\colon I\to\mathbb{R}$ is called the derivative of $f$.

Writing $x=c+h$ gives the equivalent form $f'(c)=\lim_{h\to0}\bigl(f(c+h)-f(c)\bigr)/h$. The notation $\dfrac{\dd f}{\dd x}$ means the same thing. If $c$ is an endpoint of $I$, then $x$ can approach it from one side, and the limit is understood in that sense. At an interior point the limits from the left and from the right must both exist and be equal.

The **tangent line** to the graph at $(c,f(c))$ is the line with slope $f'(c)$ through that point:

$$
y=f(c)+f'(c)(x-c).
$$

![Secants of $y=x^2$ through the point $(1,1)$. Their slopes are 4 and 3 when the second point is at $x=3$ and $x=2$; the tangent has slope 2.](../../../figures/calculus/derivatives/secants-approaching-the-tangent.svg)

## Two derivatives from the definition

**The square.** Let $f(x)=x^2$. For $x\neq c$,

$$
\frac{x^2-c^2}{x-c}=\frac{(x-c)(x+c)}{x-c}=x+c .
$$

As $x\to c$ the right-hand side tends to $2c$, so $f'(c)=2c$. The figure shows the case $c=1$: the secant slopes are $x+1$, that is 4 for $x=3$ and 3 for $x=2$, and they tend to 2.

**The square root.** Let $f(x)=\sqrt{x}$ on $[0,\infty)$ and $c>0$. For $x\ge0$, $x\ne c$, factor the denominator as $x-c=(\sqrt{x}-\sqrt{c})(\sqrt{x}+\sqrt{c})$. Then

$$
\frac{\sqrt{x}-\sqrt{c}}{x-c}=\frac{1}{\sqrt{x}+\sqrt{c}}\longrightarrow\frac{1}{2\sqrt{c}} ,
$$

because the square root is continuous at $c$. At $c=0$ the quotient is $\sqrt{x}/x=1/\sqrt{x}$, which grows without bound as $x\to0^+$. The square root is therefore continuous but not differentiable at $0$; its graph rises vertically there.

## The best linear approximation

The derivative can be described without dividing by anything, as the slope of the line whose error is negligible compared with the distance from $c$.

**Theorem.** Let $f\colon I\to\mathbb{R}$, $c\in I$ and $m\in\mathbb{R}$. Define the error $r(x)$ by

$$
f(x)=f(c)+m(x-c)+r(x).
$$

Then $f$ is differentiable at $c$ with $f'(c)=m$ if and only if $\dfrac{r(x)}{x-c}\to0$ as $x\to c$.

*Proof.* For $x\neq c$, solve for $r(x)$ and divide by $x-c$:

$$
\frac{r(x)}{x-c}=\frac{f(x)-f(c)}{x-c}-m .
$$

The left-hand side tends to $0$ exactly when the difference quotient tends to $m$, which is the definition of $f'(c)=m$. $\blacksquare$

This explains the word *best*. Suppose $f$ is differentiable at $c$ and take a line through $(c,f(c))$ with another slope $m$. Its error divided by $x-c$ tends to $f'(c)-m\neq0$. The tangent's relative error tends to zero instead, so close enough to $c$ the tangent has the smaller error of the two. How close is "enough" depends on the competing line.

**Example with numbers.** Take $f(x)=\sqrt{x}$ and $c=4$. Then $f(4)=2$, $f'(4)=\tfrac14$, and near $4$

$$
\sqrt{x}\approx2+\frac{x-4}{4}.
$$

At $x=4.1$ this gives $2.025$, while $\sqrt{4.1}=2.024846$ to six decimals. The error can be found exactly. With $s=\sqrt{x}$,

$$
r(x)=s-2-\frac{s^2-4}{4}=(s-2)\left(1-\frac{s+2}{4}\right)=-\frac{(s-2)^2}{4}.
$$

It is never positive, so the tangent lies on or above the graph, and at $x=4.1$ it equals about $-0.000154$, in agreement with the decimals. Dividing by $x-4=(s-2)(s+2)$ leaves $-(s-2)/\bigl(4(s+2)\bigr)$, which tends to $0$ as the theorem requires.

## Differentiable functions are continuous, not conversely

**Theorem.** If $f$ is differentiable at $c$, then $f$ is [continuous](../limits-and-continuity/continuity.md) at $c$.

*Proof.* For $x\neq c$,

$$
f(x)-f(c)=\frac{f(x)-f(c)}{x-c}\cdot(x-c).
$$

The first factor tends to $f'(c)$, a finite number, and the second tends to $0$. The limit of a product is the product of the limits, so $f(x)-f(c)\to0$. $\blacksquare$

The converse is false. For $f(x)=|x|$ at $c=0$ the difference quotient is $|x|/x$, equal to $1$ for $x>0$ and to $-1$ for $x<0$. The one-sided limits exist but differ, so there is no derivative, although $|x|$ is continuous. The graph has a corner. The square root at $0$ shows a second way to fail, an unbounded slope. A jump is a third: there the function is not even continuous.

A derivative that exists everywhere need not itself be differentiable. The function $g(x)=x|x|$ has $g'(x)=2|x|$: for $c\neq0$ this is the derivative of $x^2$ or of $-x^2$, and at $0$ the quotient $g(x)/x=|x|$ tends to $0$. So $g$ has a first derivative on the whole line and no second derivative at $0$.

## Common mistakes

- **Substituting $x=c$ in the quotient.** This gives $0/0$. Simplify first, for $x\neq c$, and take the limit afterwards.
- **Thinking that a tangent meets the curve once.** The tangent to $y=x^3$ at $x=1$ is $y=3x-2$, and it meets the curve again at $(-2,-8)$. Being tangent is a statement about what happens near one point.
- **Confusing $f'(c)$ with the derivative of the number $f(c)$.** The number $f(c)$ is a constant, and its derivative is $0$. Find the function $f'$ first, then evaluate it.
- **Forgetting the units.** The derivative has the units of $f$ divided by those of $x$: metres per second for a position in metres that depends on time in seconds.

## Where it leads

Computing each derivative from the definition is slow. The [differentiation rules](./differentiation-rules.md) reduce sums, products, quotients and compositions to simpler pieces, and the [derivatives of elementary functions](./derivatives-of-elementary-functions.md) supply the pieces. The [mean value theorem](./mean-value-theorem.md) goes the other way, from information on $f'$ to information on $f$. The linear approximation is refined with polynomials of higher degree in [Taylor's theorem](./taylors-theorem.md), and it is the description that survives with several variables, where dividing by $x-c$ makes no sense, in the [total derivative](../multivariable-calculus/total-derivative-and-jacobian.md).
