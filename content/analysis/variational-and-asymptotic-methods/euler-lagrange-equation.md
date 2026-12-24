---
id: analysis/variational-and-asymptotic-methods/euler-lagrange-equation
title: "Euler-Lagrange equation"
summary: "The differential equation a function must satisfy to make an action-like functional stationary."
prerequisites: [analysis/variational-and-asymptotic-methods/calculus-of-variations]
tags: [variational-methods, euler-lagrange, lagrangian]
aliases: [equazione di Eulero-Lagrange, equazioni di Eulero-Lagrange]
references:
  - title: "Euler–Lagrange equation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Euler%E2%80%93Lagrange_equation"
    license: "CC-BY-SA-4.0"
    note: "Route of the derivation (first variation, integration by parts, fundamental lemma), twice continuously differentiable solutions, second-order equation."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

If a route is the quickest way from one town to another, then every short piece of it is also the quickest way between its own two ends; otherwise we could improve that piece alone. The Euler-Lagrange equation builds on this idea: it turns a statement about a whole curve, "this integral is stationary", into a condition at each point of the curve, a differential equation. Once we have it, problems as different as the shortest line, the quickest slide and the motion of a pendulum are solved in the same way: write the integrand, take a few derivatives, solve the equation. This page derives the equation, shows two shortcuts that often save half the work, and uses it to find the curve of fastest descent.

## Statement

Consider the functional

$$
J[y]=\int_{x_1}^{x_2}F\big(x,y(x),y'(x)\big)\,\dd x ,
$$

where $F$ is a given smooth function and $y$ has fixed values $y(x_1)=y_1$ and $y(x_2)=y_2$. If a twice continuously differentiable $y$ makes $J$ stationary, then at every point of the interval

$$
\frac{\dd}{\dd x}\!\left(\frac{\partial F}{\partial y'}\right)-\frac{\partial F}{\partial y}=0 .
$$

Two kinds of derivative appear. In $\partial F/\partial y$ and $\partial F/\partial y'$ the three arguments of $F$ are treated as independent. The total derivative $\dd/\dd x$ is taken afterwards, along the curve, so that it also sees the change of $y$ and $y'$:

$$
\frac{\dd}{\dd x}F_{y'}=F_{y'x}+F_{y'y}\,y'+F_{y'y'}\,y'' ,
$$

with subscripts for partial derivatives. The equation is therefore in general a second-order ordinary differential equation, and the two end values normally fix its two constants. **Dimensions:** both terms have the units of $F$ divided by those of $y$, since dividing by $y'$ and then by $x$ is the same as dividing by $y$.

## Derivation

As shown for the [first variation](calculus-of-variations.md), replace $y$ by $y+\varepsilon\eta$ with $\eta(x_1)=\eta(x_2)=0$. Stationarity requires, for every such $\eta$,

$$
\int_{x_1}^{x_2}\left(\frac{\partial F}{\partial y}\,\eta+\frac{\partial F}{\partial y'}\,\eta'\right)\dd x=0 .
$$

**Step 1: free $\eta$ from its derivative.** Integrate the second term by parts:

$$
\int_{x_1}^{x_2}F_{y'}\,\eta'\,\dd x=\big[F_{y'}\,\eta\big]_{x_1}^{x_2}-\int_{x_1}^{x_2}\eta\,\frac{\dd F_{y'}}{\dd x}\,\dd x .
$$

The boundary term is zero because $\eta$ vanishes at both ends. What remains is

$$
\int_{x_1}^{x_2}g(x)\,\eta(x)\,\dd x=0,\qquad g=F_y-\frac{\dd F_{y'}}{\dd x}.
$$

**Step 2: the fundamental lemma.** We claim that a continuous $g$ with this property is zero. Suppose instead that $g(x_0)>0$ at some interior point. By continuity $g>0$ on a small interval $(a,b)$ around $x_0$. Choose $\eta=(x-a)^2(b-x)^2$ inside that interval and $\eta=0$ outside; this function is continuously differentiable and vanishes at $x_1$ and $x_2$. Then $\int g\,\eta\,\dd x>0$, a contradiction. The case $g(x_0)<0$ is the same with the sign reversed. So $g=0$ throughout, which is the Euler-Lagrange equation.

If $J$ depends on several functions $y_1,\dots,y_n$, each can be varied alone, and there is one equation for each.

## Two first integrals

**$F$ does not contain $y$.** Then $\partial F/\partial y=0$ and the equation says that $\partial F/\partial y'$ is constant along the solution. For the length of a curve, $F=\sqrt{1+y'^2}$, so $y'/\sqrt{1+y'^2}$ is constant, hence $y'$ is constant and the curve is a straight line. In mechanics this is the conserved momentum of a [cyclic coordinate](../../mechanics/lagrangian-mechanics/cyclic-coordinates.md).

**$F$ does not contain $x$ explicitly.** Differentiate $F-y'F_{y'}$ along the curve:

$$
\frac{\dd}{\dd x}\big(F-y'F_{y'}\big)=F_x+F_y\,y'+F_{y'}\,y''-y''F_{y'}-y'\frac{\dd F_{y'}}{\dd x}
=F_x+y'\Big(F_y-\frac{\dd F_{y'}}{\dd x}\Big).
$$

The bracket is zero on a solution. So if $F_x=0$ we obtain the **Beltrami identity**

$$
F-y'\,\frac{\partial F}{\partial y'}=\text{const}.
$$

This is a first-order equation, one integration ahead of the original. In mechanics it is, up to sign, the conservation of the [energy function](../../mechanics/lagrangian-mechanics/energy-function.md).

## Worked example: the fastest slide

A bead slides without friction from rest at $A=(0,0)$ to $B$, a horizontal distance $2\unit{m}$ away and $1\unit{m}$ lower. Which curve takes the least time? Measure $y$ downwards. Energy conservation gives the speed $v=\sqrt{2gy}$, with $g=9.81\unit{m/s^2}$, so the travel time is

$$
T[y]=\int\frac{\dd s}{v}=\int_0^{2\unit{m}}\sqrt{\frac{1+y'^2}{2gy}}\;\dd x .
$$

There is no explicit $x$, so use the Beltrami identity. Since $F_{y'}=y'\big/\sqrt{2gy\,(1+y'^2)}$,

$$
F-y'F_{y'}=\frac{(1+y'^2)-y'^2}{\sqrt{2gy\,(1+y'^2)}}=\frac1{\sqrt{2gy\,(1+y'^2)}}=\text{const},
$$

which means $y\,(1+y'^2)=2R$ for some length $R$. To solve it, set $y=R(1-\cos\theta)$. Then $y'^2=2R/y-1=(1+\cos\theta)/(1-\cos\theta)=\cot^2(\theta/2)$, and

$$
\frac{\dd x}{\dd\theta}=\frac{1}{y'}\frac{\dd y}{\dd\theta}=R\sin\theta\,\tan\frac\theta2=R(1-\cos\theta)
\quad\Longrightarrow\quad x=R(\theta-\sin\theta).
$$

This is a **cycloid**, the curve traced by a point on the rim of a wheel of radius $R$. The time is simple too: $\dd T=\sqrt{2R/y}\;\dd x/\sqrt{2gy}=\sqrt{R/g}\;\dd\theta$, so $T=\sqrt{R/g}\;\theta_B$.

Now the numbers. At $B$, $(\theta-\sin\theta)/(1-\cos\theta)=2$, whose numerical solution is $\theta_B=3.508$. Then $R=1\unit{m}/(1-\cos\theta_B)=0.517\unit{m}$ and $T=0.806\unit{s}$. Along the straight line, with length $\ell=\sqrt5\unit{m}$ and drop $h=1\unit{m}$, the time is $\ell\sqrt{2/(gh)}=1.010\unit{s}$, a quarter longer. A circular arc that starts vertically takes $0.830\unit{s}$.

![A bead sliding without friction from A to B, 2 m across and 1 m down, on three tracks. Markers show its position every 0.2 s. The straight line (dashed, squares) is the shortest and the slowest; the circular arc (dotted, triangles) dips too far; the cycloid (solid, circles), which solves the Euler-Lagrange equation, is the quickest.](../../../figures/analysis/variational-and-asymptotic-methods/brachistochrone-race.svg)

The figure shows why the cycloid wins: it drops steeply at first, so the bead gains speed early and covers the rest of the way fast. It even dips to $2R=1.034\unit{m}$, slightly below $B$. **Check:** $\sqrt{R/g}$ has units $\sqrt{\mathrm{m}/(\mathrm{m/s^2})}=\mathrm{s}$.

## In mechanics

Replace $x$ by time $t$, $y$ by a coordinate $q$ and $F$ by the Lagrangian $L$, the kinetic minus the potential energy. The equation becomes

$$
\frac{\dd}{\dd t}\frac{\partial L}{\partial\dot q}-\frac{\partial L}{\partial q}=0 .
$$

For a mass $m$ on a spring of stiffness $k$, $L=\tfrac12m\dot q^2-\tfrac12kq^2$, so $\partial L/\partial\dot q=m\dot q$ and $\partial L/\partial q=-kq$, giving $m\ddot q+kq=0$: Newton's law. With $m=0.5\unit{kg}$ and $k=8\unit{N/m}$ the angular frequency is $\omega=\sqrt{k/m}=4\unit{rad/s}$ and the period $2\pi/\omega=1.571\unit{s}$.

## Common mistakes and limits

- **Mixing up the derivatives.** In $\partial F/\partial y$ keep $y'$ fixed, even though $y'$ is the slope of the same function. Only $\dd/\dd x$ follows the curve.
- **Trusting every Beltrami solution.** Because of the factor $y'$ in its derivation, the identity is also satisfied by constant functions, $y'=0$, which may not solve the Euler-Lagrange equation. Check them in the original equation.
- **Reading the solution as a minimum.** The equation is necessary, not sufficient. It finds maxima and saddles as well.
- **Forgetting free ends.** If $y(x_2)$ is not prescribed, the boundary term survives and gives the *natural boundary condition* $F_{y'}=0$ at $x_2$.
- **Missing solutions with corners.** The derivation assumed two continuous derivatives. Some problems have broken solutions, like a light ray bending at a water surface, and need a matching condition at the corner.

If $F$ also contains $y''$, integrating by parts twice adds a term: $F_y-\frac{\dd}{\dd x}F_{y'}+\frac{\dd^2}{\dd x^2}F_{y''}=0$.

## Connections

This page completes the [calculus of variations](calculus-of-variations.md); constraints are added with [Lagrange multipliers](lagrange-multipliers.md). It is the engine of the [principle of least action](../../mechanics/lagrangian-mechanics/principle-of-least-action.md) and of [Lagrange's equations](../../mechanics/lagrangian-mechanics/lagranges-equations.md), and gives curved light rays through [Fermat's principle](../../optics/geometrical-optics/fermats-principle.md). For functions of several variables, such as fields in space and time, the same steps lead to the equations derived from a [Lagrangian density](../../mechanics/classical-field-theory/lagrangian-density.md).
