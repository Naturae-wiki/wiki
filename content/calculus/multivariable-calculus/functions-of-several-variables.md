---
id: calculus/multivariable-calculus/functions-of-several-variables
title: "Functions of several variables"
summary: "Surfaces and level curves, and limits that must agree along every path."
prerequisites: [calculus/limits-and-continuity/continuity, geometry/vector-algebra/vector-components]
tags: [multivariable-calculus, limits, level-curves]
aliases: [funzioni di più variabili, curve di livello, limiti in più variabili]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Basic Analysis: Introduction to Real Analysis"
    author: "Jiří Lebl"
    url: "https://github.com/jirilebl/ra"
    license: "CC-BY-SA-4.0"
    note: "Metric spaces chapter, section on continuous functions (ch-metric.tex): polynomials in two variables are continuous; xy/(x^2+y^2) is not at the origin."
---

The height of the ground depends on two numbers, the coordinates of the place on the map. A function of several variables is a rule of this kind: it takes a list of numbers and returns one number. Two things change with respect to one variable. The graph is a surface, which is hard to draw, so we often replace it with a map of its contour lines. And a point can be approached from infinitely many directions, along straight or curved routes, so a limit is a stronger demand than before: every route must lead to the same value.

## Graphs and level curves

Let $D$ be a subset of $\mathbb{R}^n$, the set of lists $x=(x_1,\dots,x_n)$ of real numbers. A real function of $n$ variables is a map $f:D\to\mathbb{R}$. The numbers $x_i$ can be read as the [components of a vector](../../geometry/vector-algebra/vector-components.md), and the distance between two points is

$$
|x-a|=\sqrt{(x_1-a_1)^2+\dots+(x_n-a_n)^2}.
$$

For $n=2$ the **graph** is the set of points $(x,y,f(x,y))$ in space. When $f$ is continuous on a reasonable region, this is what we usually call a surface. The **level set** of value $c$ is the set of points of $D$ where $f=c$. For two variables it is usually a curve, but it may also be a single point, empty, or a whole region if $f$ is constant there.

Take $f(x,y)=x^2+4y^2$. For $c>0$ the equation $x^2+4y^2=c$ describes an ellipse with semi-axes $\sqrt c$ along $x$ and $\sqrt c/2$ along $y$. For $c=0$ the level set is the origin alone, and for $c<0$ it is empty. The levels $c=1,4,9$ cross the $x$ axis at $1,2,3$ and the $y$ axis at $0.5,1,1.5$: equal steps along an axis, but growing steps in height, so the bowl gets steeper as we move outwards. If we draw contours at equal steps of height, they crowd together where the surface is steep.

Two level curves with different values never meet at a point of the domain, because $f$ has one value there. Contours that seem to run into the same point are a sign that something goes wrong at that point, as in the right-hand panel of the figure.

![Left, level curves of $x^2+4y^2$ for the values 1, 4 and 9. Right, level curves of $xy/(x^2+y^2)$, which are half-lines ending at the origin with different values, so there is no limit there.](../../../figures/calculus/multivariable-calculus/level-curves-and-paths.svg)

## The limit

Let $a$ be a limit point of $D$, meaning that every ball around $a$ contains points of $D$ different from $a$. We say that $f(x)\to L$ as $x\to a$ if for every $\varepsilon>0$ there is $\delta>0$ such that

$$
x\in D,\quad 0<|x-a|<\delta \quad\Longrightarrow\quad |f(x)-L|<\varepsilon .
$$

The words are those of one variable, with the distance in the plane or in space instead of the absolute value. The function is **continuous** at a point $a$ of $D$ if $f(x)\to f(a)$, exactly as in [one variable](../limits-and-continuity/continuity.md); if $a$ is an isolated point of $D$, nothing is required. Sums, products, quotients with nonzero denominator and compositions of continuous functions are continuous, with the same proofs. Since each coordinate is a continuous function, polynomials in several variables are continuous everywhere, and rational functions are continuous where the denominator is not zero.

**Path test.** Suppose $f(x)\to L$ as $x\to a$, and let $\gamma(t)$ be a path in $D$ with $\gamma(t)\to a$ as $t\to0^+$ and $\gamma(t)\neq a$ for $t>0$. Then $f(\gamma(t))\to L$.

*Proof.* Given $\varepsilon>0$, take $\delta$ from the definition of the limit. Since $\gamma(t)\to a$, there is $\eta>0$ such that $0<|\gamma(t)-a|<\delta$ for $0<t<\eta$. For these $t$ we get $|f(\gamma(t))-L|<\varepsilon$. $\blacksquare$

So two paths with different limits prove that the limit does not exist. In the other direction, agreement along some paths proves nothing, while agreement along all sequences is enough.

**Sequences.** If $f(x_k)\to L$ for every sequence of points $x_k\in D\setminus\{a\}$ with $x_k\to a$, then $f(x)\to L$.

*Proof.* Suppose the limit is not $L$. Then there is an $\varepsilon>0$ for which no $\delta$ works. In particular $\delta=1/k$ fails for each $k=1,2,\dots$, so there is $x_k\in D$ with $0<|x_k-a|<1/k$ and $|f(x_k)-L|\ge\varepsilon$. This sequence tends to $a$ but $f(x_k)$ does not tend to $L$, against the assumption. $\blacksquare$

## Two limits that do not exist

Let $f(x,y)=\dfrac{xy}{x^2+y^2}$ away from the origin. On the line $y=mx$, with $x\neq0$,

$$
f(x,mx)=\frac{mx^2}{x^2+m^2x^2}=\frac{m}{1+m^2}.
$$

The value is constant on the line and depends on the slope: $0$ on the axis $m=0$, $0.3$ for $m=1/3$ and also for $m=3$, $0.5$ for $m=1$, $-0.5$ for $m=-1$. There is no limit at the origin. Notice that if we set $f(0,0)=0$, then $f(x,0)=0$ and $f(0,y)=0$ for all $x$ and $y$: the function is continuous in each variable separately at the origin, but it is not continuous there.

Straight lines are not enough either. Let $g(x,y)=\dfrac{x^2y}{x^4+y^2}$. On $y=mx$ with $m\neq0$ we have

$$
g(x,mx)=\frac{mx^3}{x^4+m^2x^2}=\frac{mx}{x^2+m^2}\longrightarrow 0 ,
$$

and $g=0$ on both axes. Every line gives $0$. But on the parabola $y=x^2$ we find $g(x,x^2)=x^4/(2x^4)=1/2$. So the limit does not exist.

## Proving that a limit exists

To prove a limit we need an estimate that holds for all points near $a$, whatever the direction. Consider

$$
h(x,y)=\frac{x^2y}{x^2+y^2}.
$$

Since $x^2\le x^2+y^2$, we have $|h(x,y)|\le|y|\le\sqrt{x^2+y^2}$. Given $\varepsilon>0$, the choice $\delta=\varepsilon$ works, so $h\to0$ at the origin.

Polar coordinates help to find such estimates. With $x=r\cos\theta$ and $y=r\sin\theta$ we get $h=r\cos^2\theta\sin\theta$, so $|h|\le r$. As a numerical check, at $(0.03,0.04)$ we have $r=0.05$ and $h=0.0009\cdot0.04/0.0025=0.0144$, below $0.05$. The general rule is this: if $|f-L|\le\rho(r)$ for all $\theta$, with $\rho(r)\to0$ as $r\to0$, then $f\to L$. The bound must not depend on the angle. For the function $g$ above,

$$
g=\frac{r\cos^2\theta\sin\theta}{r^2\cos^4\theta+\sin^2\theta},
$$

which tends to $0$ for each fixed $\theta$, yet no such bound exists, because the parabola reaches the origin with $\theta$ changing along the way.

## Common mistakes and where it leads

- *Testing a few lines and concluding that the limit exists.* Paths can only disprove a limit, unless one controls all of them.
- *Taking the limits one after the other.* For $xy/(x^2+y^2)$ letting $x\to0$ first and then $y\to0$ gives $0$, and so does the opposite order, but the limit does not exist.
- *Fixing $\theta$ in polar coordinates.* That tests half-lines and nothing more.
- *Confusing a level curve with the graph.* The level curve lies in the domain, the graph in a space with one more dimension.

Moving along one coordinate at a time leads to [partial derivatives](partial-derivatives.md), and asking for a good approximation in all directions at once leads to the [total derivative](total-derivative-and-jacobian.md). The direction in which $f$ grows fastest, perpendicular to the level curves, is given by the [gradient](../../geometry/vector-and-tensor-calculus/gradient.md). The definition of limit used here needs a distance and no other structure, which is the starting point of [metric spaces](../../real-analysis/metric-spaces/metric-spaces.md).
