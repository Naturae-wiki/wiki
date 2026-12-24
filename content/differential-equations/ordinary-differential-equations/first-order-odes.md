---
id: differential-equations/ordinary-differential-equations/first-order-odes
title: First-order ODEs
summary: Equations relating a function to its first derivative, solved by separation, integrating factors and exact methods.
prerequisites: []
tags: [ode, first-order, integrating-factor]
aliases: [equazioni differenziali ordinarie del primo ordine, EDO del primo ordine]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

A first-order ordinary differential equation (ODE) relates an unknown function $y(x)$ to its first derivative $y'=\dd y/\dd x$. Such equations describe radioactive decay, cooling, charging capacitors and motion with drag. A general solution contains one arbitrary constant, fixed by an initial condition $y(x_0)=y_0$.

## Separable equations

If the equation can be written $y'=g(x)\,h(y)$, separate the variables and integrate:

$$
\int\frac{\dd y}{h(y)}=\int g(x)\,\dd x+C
$$

Solutions with $h(y_*)=0$ are constant solutions that the division may lose and must be checked separately. For exponential decay $\dd N/\dd t=-\lambda N$ this gives $N=N_0e^{-\lambda t}$, where $\lambda$ has dimensions $[T]^{-1}$.

## Linear equations and the integrating factor

The linear first-order equation $y'+p(x)\,y=q(x)$ is solved by multiplying by $\mu(x)=\exp\!\big(\int p\,\dd x\big)$. Because $\mu'=p\mu$, the left side becomes $(\mu y)'$, so

$$
y(x)=\frac{1}{\mu(x)}\left[\int\mu(x)\,q(x)\,\dd x+C\right]
$$

The solution is the sum of a homogeneous part $C/\mu$, which solves $y'+py=0$, and a particular solution that responds to the source $q$.

## Exact equations

An equation written $M(x,y)\,\dd x+N(x,y)\,\dd y=0$ is exact if $\partial_yM=\partial_xN$. Then there is a function $F(x,y)$ with $\partial_xF=M$ and $\partial_yF=N$, and the solutions are the level curves $F(x,y)=\text{const}$. If the equation is not exact, an integrating factor depending on $x$ or $y$ alone sometimes makes it so. This is the same condition by which a force field is the gradient of a potential.

**Example (cooling).** A body at temperature $T$ in surroundings at $T_s$ obeys Newton's law $\dot T=-k(T-T_s)$ with $k=0.1\unit{min^{-1}}$. Set $u=T-T_s$, so $\dot u=-ku$ and $u=u_0e^{-kt}$. For a drink at $T(0)=90\,^\circ\mathrm{C}$ in a room at $T_s=20\,^\circ\mathrm{C}$, $u_0=70\,\mathrm{K}$. After $t=10\unit{min}$, $u=70e^{-1}\approx25.75\,\mathrm{K}$, so $T\approx45.8\,^\circ\mathrm{C}$.

**Example (integrating factor).** Solve $y'+2y=e^{-x}$ with $y(0)=1$. Here $\mu=e^{2x}$, and $(e^{2x}y)'=e^{x}$ gives $e^{2x}y=e^{x}+C$. The condition $y(0)=1$ gives $C=0$, so $y=e^{-x}$. Substitution confirms $-e^{-x}+2e^{-x}=e^{-x}$.

Both examples are drawn below. In panel (a) each short segment has the slope that the equation $y'=e^{-x}-2y$ prescribes at its point; every solution $y=e^{-x}+Ce^{-2x}$ runs along the segments, and the initial condition picks out one curve. Panel (b) shows the cooling law for three starting temperatures.

![(a) Direction field of y′ + 2y = e^(−x) with solution curves for several constants C; the solid curve is the solution with y(0) = 1, y = e^(−x). (b) Newton's law of cooling with k = 0.1 per minute in a room at 20 °C: every curve approaches the room temperature, and the drink starting at 90 °C is at about 45.8 °C after 10 minutes](../../../figures/differential-equations/ordinary-differential-equations/slope-field-and-cooling.svg)

**Dimensional check.** In $\dot T=-k(T-T_s)$ the constant $k$ must have dimension $[T]^{-1}$ (time), which holds for $0.1\unit{min^{-1}}$.

**Limiting case.** As $t\to\infty$, $T\to T_s$ whatever the initial temperature: the constant solution $T=T_s$ is the stable equilibrium. Higher-order extensions are in [second-order linear ODEs](second-order-linear-odes.md).
