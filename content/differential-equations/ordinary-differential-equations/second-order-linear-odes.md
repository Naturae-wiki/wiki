---
id: differential-equations/ordinary-differential-equations/second-order-linear-odes
title: Second-order linear ODEs
summary: Linear equations with constant or variable coefficients, their homogeneous and particular solutions.
prerequisites: [differential-equations/ordinary-differential-equations/first-order-odes]
tags: [ode, second-order, oscillations]
aliases: [equazioni differenziali lineari del secondo ordine, EDO lineari del secondo ordine]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

A second-order linear ODE has the form $y''+p(x)\,y'+q(x)\,y=f(x)$. It governs the harmonic oscillator, the driven RLC circuit and, after separation of variables, many problems in waves and quantum mechanics. It builds on the techniques of [first-order ODEs](first-order-odes.md).

## Structure of the solution

When $f=0$ the equation is homogeneous. Its solutions form a two-dimensional vector space: if $y_1$ and $y_2$ are linearly independent solutions, every solution is $y_h=c_1y_1+c_2y_2$ (independence is tested with the [Wronskian](wronskian.md)). For the inhomogeneous equation, the general solution is

$$
y=y_h+y_p
$$

where $y_p$ is any one particular solution. This follows from linearity: the difference of two solutions solves the homogeneous equation.

## Constant coefficients

For $y''+by'+cy=0$ with constants $b,c$, try $y=e^{rx}$. This gives the characteristic equation $r^2+br+c=0$ with roots $r_{\pm}=\tfrac12\big(-b\pm\sqrt{b^2-4c}\big)$.

- Distinct real roots: $y=c_1e^{r_+x}+c_2e^{r_-x}$.
- Repeated root $r$: $y=(c_1+c_2x)e^{rx}$.
- Complex roots $\alpha\pm i\beta$: $y=e^{\alpha x}(c_1\cos\beta x+c_2\sin\beta x)$.

## Particular solutions

For a source $f$ that is an exponential, polynomial, sine or cosine, the method of undetermined coefficients works: guess $y_p$ of the same form, multiplying by $x$ if it duplicates a homogeneous solution. For a general $f$, variation of parameters gives
$$
y_p=-y_1\int\frac{y_2f}{W}\,\dd x+y_2\int\frac{y_1f}{W}\,\dd x,\qquad W=y_1y_2'-y_1'y_2
$$

## Example: damped oscillator

A mass $m=1\unit{kg}$ on a spring of constant $k=25\unit{N/m}$ with a drag force $-b\dot x$, $b=2\unit{kg/s}$, obeys $m\ddot x+b\dot x+kx=0$, i.e. $\ddot x+2\dot x+25x=0$ in SI units. The characteristic equation $r^2+2r+25=0$ has roots $r=-1\pm i\sqrt{24}$ (since $\sqrt{1-25}=i\sqrt{24}$), so
$$
x(t)=e^{-t}\big(c_1\cos(\sqrt{24}\,t)+c_2\sin(\sqrt{24}\,t)\big),\qquad \sqrt{24}\approx4.90\unit{rad/s}
$$
With $x(0)=1\unit{m}$ and $\dot x(0)=0$: $c_1=1$ and $-c_1+\sqrt{24}c_2=0$, so $c_2=1/\sqrt{24}\approx0.204$.

**Limiting cases.** Without damping ($b=0$) the roots are $\pm i\sqrt c$ and the solution oscillates at angular frequency $\omega=\sqrt c$, here $5\unit{rad/s}$. For $b^2>4c$ the motion is overdamped and decays without oscillating.

The figure follows the example as the damping $b$ changes, with $c=25\unit{s^{-2}}$, $x(0)=1\unit{m}$ and $\dot x(0)=0$. For $b=0$ the motion is $\cos 5t$; for $b=2\unit{s^{-1}}$ it oscillates with an amplitude that decays as $e^{-t}$; at $b=10\unit{s^{-1}}$, where $b^2=4c$, the double root $r=-5$ gives $x=(1+5t)e^{-5t}$, the fastest return without overshoot; for $b=26\unit{s^{-1}}$ the roots are $-1$ and $-25$, and $x=(25e^{-t}-e^{-25t})/24$ creeps back slowly. Panel (b) shows where the roots move as $b$ grows.

![(a) Solutions of x″ + b x′ + 25 x = 0 with x(0) = 1 and x′(0) = 0 for b = 0, 2, 10 and 26 per second: undamped, underdamped, critically damped and overdamped. (b) The roots of the characteristic equation in the complex plane: complex roots move along the circle of radius 5 from ±5i to the double root −5 at b = 10, then split along the real axis towards −1 and −25](../../../figures/differential-equations/ordinary-differential-equations/damping-regimes-and-roots.svg)

**Dimensional check.** In $\ddot x+2\dot x+25x=0$ the coefficients carry units $\mathrm{s^{-1}}$ and $\mathrm{s^{-2}}$, matching $\ddot x$ and $\dot x$ relative to $x$.
