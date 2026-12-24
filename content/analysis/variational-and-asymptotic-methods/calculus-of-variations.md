---
id: analysis/variational-and-asymptotic-methods/calculus-of-variations
title: "Calculus of variations"
summary: "Finding functions that make an integral functional stationary."
prerequisites: [differential-equations/ordinary-differential-equations/first-order-odes]
tags: [variational-methods, functionals, optimisation]
aliases: [calcolo delle variazioni]
references:
  - title: "Calculus of variations"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Calculus_of_variations"
    license: "CC-BY-SA-4.0"
    note: "Functionals as maps from functions to scalars, first and second variation, vanishing first variation at an extremal."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Ordinary calculus asks at which *point* a function is stationary. The calculus of variations asks for which *function* a number computed from the whole function is stationary: which curve between two points is shortest, which path a planet follows, which shape a soap film takes. The picture to keep in mind is a landscape in which every location is an entire curve and the height is the number assigned to it. We look for the places where the ground is level in every direction. The trick that makes this possible is to walk along one direction at a time, which turns the problem back into ordinary calculus. This page explains that trick, the *first variation*, and what it can and cannot tell; turning it into a differential equation is the job of the [Euler-Lagrange equation](euler-lagrange-equation.md).

## Functionals

A **functional** $J[y]$ assigns a number to each function $y(x)$ in some class. The typical case is

$$
J[y]=\int_{x_1}^{x_2}F\big(x,\,y(x),\,y'(x)\big)\,\dd x ,
$$

where $F$ is a given smooth function of three arguments and the prime is $\dd/\dd x$. The value of $J$ depends on $y$ over the whole interval, not on its value at one place. The units of $J$ are those of $F$ times those of $x$.

The class of allowed functions is part of the problem. Here the **admissible** functions are continuously differentiable and take fixed values at the ends, $y(x_1)=y_1$ and $y(x_2)=y_2$. Three examples:

- **Length.** A short piece of the graph of $y$ has length $\sqrt{\dd x^2+\dd y^2}=\sqrt{1+y'^2}\,\dd x$, so $F=\sqrt{1+y'^2}$ and $J$ is a length.
- **Travel time of light.** With refractive index $n(x,y)$ and vacuum speed $c$, $F=n\sqrt{1+y'^2}/c$ and $J$ is a time.
- **Action.** In mechanics the variable is time $t$, the function is a position $q(t)$ and $F$ is the Lagrangian, an energy, so $J$ is in joule seconds.

## The first variation

Let $y$ be a candidate and let $\eta(x)$ be any continuously differentiable function with $\eta(x_1)=\eta(x_2)=0$. The curves

$$
y_\varepsilon(x)=y(x)+\varepsilon\,\eta(x)
$$

all have the right end points. The function $\eta$ is a direction in the landscape, and the number $\varepsilon$ says how far we go. Along this line $J[y_\varepsilon]$ is an ordinary function of $\varepsilon$, which we can differentiate. The **first variation** is its slope at the candidate:

$$
\delta J[y;\eta]=\frac{\dd}{\dd\varepsilon}J[y+\varepsilon\eta]\Big|_{\varepsilon=0}.
$$

To compute it, move the derivative inside the integral and use the chain rule. At fixed $x$, the second argument of $F$ changes at the rate $\eta$ and the third at the rate $\eta'$, so

$$
\delta J[y;\eta]=\int_{x_1}^{x_2}\left(\frac{\partial F}{\partial y}\,\eta+\frac{\partial F}{\partial y'}\,\eta'\right)\dd x ,
$$

with the partial derivatives evaluated on the candidate $y$. The result is linear in $\eta$: it plays the role of the directional derivative $\nabla f\cdot\vec h$ of a function of several variables.

We call $y$ **stationary** when $\delta J[y;\eta]=0$ for *every* admissible $\eta$. This is necessary for a minimum. If $J[y_\varepsilon]\ge J[y]$ for all small $\varepsilon$ of either sign, then an ordinary function of $\varepsilon$ has a minimum at $\varepsilon=0$, and its derivative there must vanish. The same argument holds for a maximum.

## Worked example: the shortest curve

Compare curves joining $(0,0)$ and $(1,1)$, with coordinates in metres, using $J[y]=\int_0^1\sqrt{1+y'^2}\,\dd x$.

- The line $y=x$ has $y'=1$, so $J=\sqrt2=1.4142\unit{m}$.
- The parabola $y=x^2$ has $y'=2x$, so $J=\int_0^1\sqrt{1+4x^2}\,\dd x=\tfrac12\sqrt5+\tfrac14\operatorname{arsinh}2=1.4789\unit{m}$, longer by $4.6\,\%$.

Beating one rival proves little, so test the line against every direction. Here $\partial F/\partial y=0$, and on the line $\partial F/\partial y'=y'/\sqrt{1+y'^2}=1/\sqrt2$, a constant. Therefore

$$
\delta J=\frac1{\sqrt2}\int_0^1\eta'\,\dd x=\frac{\eta(1)-\eta(0)}{\sqrt2}=0
$$

for all admissible $\eta$: the straight line is stationary. The figure shows one direction, $\eta=\sin(\pi x)$, for which

$$
J(\varepsilon)=\int_0^1\sqrt{1+\big(1+\varepsilon\pi\cos\pi x\big)^2}\,\dd x .
$$

![Left: the straight line from (0,0) to (1,1) and three varied curves with the same end points, obtained by adding a multiple $\varepsilon$ of a sine arch. Right: the length of each member of the family against $\varepsilon$; markers match those on the left. The graph is flat at $\varepsilon=0$, the straight line, which is what a vanishing first variation means.](../../../figures/analysis/variational-and-asymptotic-methods/length-of-varied-curves.svg)

Numerically, $J(0.1)=1.42306$ and $J(0.2)=1.45095$, so the excess over $\sqrt2$ is $0.00884$ and then $0.03674$. Doubling $\varepsilon$ multiplies the excess by $4.15$, close to the factor $4$ of a quadratic: there is no first-order term. The second-order term can be predicted too. Since $\partial^2F/\partial y'^2=(1+y'^2)^{-3/2}=2^{-3/2}$ on the line, the excess is about $\tfrac12\varepsilon^2\,2^{-3/2}\int_0^1\eta'^2\,\dd x=\pi^2\varepsilon^2/(8\sqrt2)=0.872\,\varepsilon^2$, or $0.0087$ at $\varepsilon=0.1$.

## Minimum, maximum or neither

A vanishing first variation says only that the ground is level. Two tools say more.

**Convexity.** Suppose $F$ is convex in the pair $(y,y')$, so that its graph lies above each of its tangent planes. Then, for any admissible $\eta$,

$$
F(x,y+\eta,y'+\eta')\ge F(x,y,y')+\frac{\partial F}{\partial y}\eta+\frac{\partial F}{\partial y'}\eta' .
$$

Integrating gives $J[y+\eta]\ge J[y]+\delta J[y;\eta]$. If $y$ is stationary the last term is zero, and $y$ is a global minimum. The function $\sqrt{1+y'^2}$ is convex in $y'$, so the straight line really is the shortest graph.

**The second variation.** Without convexity, look at the $\varepsilon^2$ term. Take the oscillator-like functional $J[y]=\int_0^L(y'^2-y^2)\,\dd x$ with $y(0)=y(L)=0$ and dimensionless variables. The function $y=0$ is stationary. Along $\eta=\sin(\pi x/L)$,

$$
J[\varepsilon\eta]=\varepsilon^2\,\frac L2\left(\frac{\pi^2}{L^2}-1\right).
$$

For $L=2$ this is $+1.47\,\varepsilon^2$, but for $L=4$ it is $-0.77\,\varepsilon^2$: moving in this direction *lowers* $J$. Fast wiggles still raise it, so for $L>\pi$ the stationary function is a saddle. The same thing happens to the action of a mass on a spring over more than half a period, which is why "least action" is better called stationary action.

## Trial functions

The method also works backwards. Rather than solve for the exact stationary function, insert a trial function with a few free parameters, so that $J$ becomes an ordinary function to optimise. This is the *Rayleigh-Ritz method*. The lowest vibration of a string of unit length with fixed ends minimises

$$
R[y]=\frac{\int_0^1y'^2\,\dd x}{\int_0^1y^2\,\dd x},\qquad y(0)=y(1)=0,
$$

whose exact minimum is $\pi^2=9.8696$, reached by $\sin\pi x$. The crude guess $y=x(1-x)$ gives $R=\tfrac13\big/\tfrac1{30}=10$, only $1.3\,\%$ too high. The estimate is good because an error of size $\varepsilon$ in a stationary function costs only an error of order $\varepsilon^2$ in the functional.

## Common mistakes and limits

- **Varying the end points.** If $\eta$ does not vanish at the ends, the curve is competing in a different problem. Free ends are allowed, but they bring extra conditions.
- **Testing a single $\eta$.** One flat direction proves nothing; stationarity must hold for all of them.
- **Reading stationary as minimal.** Use convexity, the second variation or a direct comparison to decide.
- **Assuming a minimum exists.** For $J=\int_0^1x^2y'^2\,\dd x$ with $y(0)=0$ and $y(1)=1$, the function that rises linearly to $1$ over $0<x<d$ and then stays flat (with the corner slightly rounded to keep it admissible) gives $J\approx d/3$, which can be made as small as we like. Yet $J=0$ would need $y'=0$ everywhere, against the end conditions, so no admissible function reaches the lower bound.

## Connections

The next step is the [Euler-Lagrange equation](euler-lagrange-equation.md), which converts "zero for every $\eta$" into a differential equation. Side conditions, such as a fixed length, are handled with [Lagrange multipliers](lagrange-multipliers.md). In physics the idea appears as the [principle of least action](../../mechanics/lagrangian-mechanics/principle-of-least-action.md), as [Fermat's principle](../../optics/geometrical-optics/fermats-principle.md) for light, and, for fields, through a [Lagrangian density](../../mechanics/classical-field-theory/lagrangian-density.md). Trial functions built from small pieces lead to [finite element methods](../../numerical-analysis/differential-equations/finite-element-methods.md).
