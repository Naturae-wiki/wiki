---
id: differential-equations/partial-differential-equations/method-of-characteristics
title: Method of characteristics
summary: Reducing a first-order PDE to ODEs along curves in the domain, and locating wave fronts and shock formation.
prerequisites: [differential-equations/ordinary-differential-equations/first-order-odes, differential-equations/partial-differential-equations/classification-of-pdes]
tags: [pde, characteristics, first-order]
aliases: [metodo delle caratteristiche]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

For a first-order PDE there are special curves in the $(x,t)$ plane along which the equation becomes an ordinary differential equation. Solving those ODEs and assembling the curves gives the solution.

## Quasi-linear first-order equations

Consider

$$
u_t + a(x,t,u)\,u_x = b(x,t,u),
$$

for an unknown $u(x,t)$. Along a curve $x = x(t)$ the total derivative is $\frac{\dd u}{\dd t} = u_t + \dot x\,u_x$. Choosing the curve with $\dot x = a$ makes this equal to the left-hand side, so the PDE becomes the pair of ODEs

$$
\frac{\dd x}{\dd t} = a, \qquad \frac{\dd u}{\dd t} = b .
$$

These curves are the **characteristics**. Each characteristic starts at a point $x_0$ of the initial line $t = 0$ with $u = u_0(x_0)$, and the solution is read off by following it.

## Advection

If $a = c$ is constant and $b = 0$ (the transport equation $u_t + c\,u_x = 0$) the characteristics are the straight lines $x = x_0 + ct$ and $u$ is constant on them, so $u(x,t) = u_0(x - ct)$: the initial profile moves rigidly at speed $c$. For the second-order [wave equation](wave-equation.md), the factorisation $(\partial_t - c\partial_x)(\partial_t + c\partial_x)u = 0$ shows that its characteristics $x \mp ct = \text{const}$ are the paths of wave fronts.

**Example.** Solve $u_t + 2u_x = 0$ with $u(x,0) = e^{-x^2}$, where the speed has units of $\mathrm{m/s}$. The characteristic through $x_0$ is $x = x_0 + 2t$, and $u = e^{-x_0^2}$, so $u(x,t) = e^{-(x - 2t)^2}$. At $t = 3\unit{s}$ the peak, value $1$, sits at $x = 6\unit{m}$. Dimension check: $[a] = [L]/[T]$, as needed for $a\,u_x$ to match $u_t$.

## Nonlinear case and shock formation

For the inviscid Burgers equation $u_t + u\,u_x = 0$ we have $a = u$, so $u$ is constant on the characteristic $x = x_0 + u_0(x_0)\,t$, and the speed of each characteristic depends on its initial value. The solution is implicitly $u = u_0(x - ut)$. Characteristics with larger speed catch up with slower ones ahead of them and cross when $\partial x/\partial x_0 = 1 + u_0'(x_0)\,t = 0$, which first happens at the breaking time

$$
t_b = \frac{-1}{\min_{x_0} u_0'(x_0)} ,
$$

provided $u_0'$ is somewhere negative. After $t_b$ the single-valued solution fails and a shock forms.

**Example.** With $u_0(x) = -\tanh x$ we have $u_0' = -\mathrm{sech}^2 x$, whose minimum is $-1$ at $x_0 = 0$, so $t_b = 1$ in dimensionless units. For $u_0 = 0.5$ (constant, $u_0' = 0$) there is no breaking.

**Use in physics.** Transport and advection, traffic flow, gas dynamics, geometric optics (wave fronts and rays) and Hamilton-Jacobi theory all use characteristics. Its link to [classification](classification-of-pdes.md) is that hyperbolic equations have real characteristics.
