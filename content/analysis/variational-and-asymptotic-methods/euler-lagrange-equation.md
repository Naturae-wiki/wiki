---
id: analysis/variational-and-asymptotic-methods/euler-lagrange-equation
title: "Euler-Lagrange equation"
summary: "The differential equation a function must satisfy to make an action-like functional stationary."
prerequisites: [analysis/variational-and-asymptotic-methods/calculus-of-variations]
tags: [variational-methods, euler-lagrange, lagrangian]
aliases: [equazione di Eulero-Lagrange, equazioni di Eulero-Lagrange]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

The Euler-Lagrange equation is the differential equation that a function must obey to make a functional of the form $J[y]=\int F(x,y,y')\,\dd x$ stationary under variations that keep the end points fixed. It turns a variational problem into an ordinary differential equation.

## Derivation

Take the functional $J[y]=\int_{x_1}^{x_2}F(x,y,y')\,\dd x$ with $y(x_1)$ and $y(x_2)$ fixed. As shown for the [first variation](calculus-of-variations.md), stationarity under $y\to y+\varepsilon\eta$ with $\eta(x_1)=\eta(x_2)=0$ requires

$$
\int_{x_1}^{x_2}\left(\frac{\partial F}{\partial y}\,\eta+\frac{\partial F}{\partial y'}\,\eta'\right)\dd x=0 .
$$

Integrate the second term by parts: $\int F_{y'}\eta'\,\dd x=\big[F_{y'}\eta\big]_{x_1}^{x_2}-\int \eta\,\frac{\dd}{\dd x}F_{y'}\,\dd x$. The boundary term vanishes because $\eta=0$ at the ends. What remains is $\int\eta\,\big(F_y-\tfrac{\dd}{\dd x}F_{y'}\big)\dd x=0$ for every $\eta$, and the fundamental lemma of the calculus of variations (a continuous function that integrates to zero against every smooth $\eta$ is itself zero) gives

$$
\frac{\dd}{\dd x}\!\left(\frac{\partial F}{\partial y'}\right)-\frac{\partial F}{\partial y}=0 .
$$

For several functions $y_i$ there is one such equation for each. In mechanics, with $F\to L(q,\dot q,t)$, it is Lagrange's equation $\frac{\dd}{\dd t}\frac{\partial L}{\partial\dot q}-\frac{\partial L}{\partial q}=0$.

## First integrals

If $F$ does not depend on $y$, then $F_{y'}$ is constant (a conserved momentum). If $F$ does not depend on $x$ explicitly, the combination $F-y'F_{y'}$ is constant (the Beltrami identity), the analogue of energy conservation. These reduce the second-order equation to a first-order one.

## Worked example: the harmonic oscillator

Take $L=\tfrac12m\dot x^2-\tfrac12kx^2$ for a mass $m$ on a spring of stiffness $k$. Then $\partial L/\partial\dot x=m\dot x$ and $\partial L/\partial x=-kx$, so the equation is $m\ddot x+kx=0$, and the solutions are oscillations with angular frequency $\omega=\sqrt{k/m}$. For $m=0.5\unit{kg}$ and $k=8\unit{N/m}$, $\omega=\sqrt{16}\unit{s^{-1}}=4\unit{s^{-1}}$, so the period is $2\pi/4=1.571\unit{s}$. Dimensional check: $[k/m]=\mathrm{N\,m^{-1}\,kg^{-1}}=\mathrm{s^{-2}}$.

Second example: for $F=\sqrt{1+y'^2}$ (curve length), $F_y=0$ and $F_{y'}=y'/\sqrt{1+y'^2}$ must be constant, so $y'$ is constant and the curve is a straight line, as expected.

## Limits and extensions

The equation is a necessary condition: its solutions are stationary curves, not always minima. If $F$ also depends on $y''$ the equation becomes $F_y-\frac{\dd}{\dd x}F_{y'}+\frac{\dd^2}{\dd x^2}F_{y''}=0$. For fields $\phi(x,t)$ the equation is $\partial_\mu\big(\partial\mathcal L/\partial(\partial_\mu\phi)\big)-\partial\mathcal L/\partial\phi=0$, from which the wave equation and Maxwell's equations follow for suitable Lagrangian densities. When constraints apply, see [Lagrange multipliers](lagrange-multipliers.md).
