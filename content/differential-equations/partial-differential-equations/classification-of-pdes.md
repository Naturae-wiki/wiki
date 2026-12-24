---
id: differential-equations/partial-differential-equations/classification-of-pdes
title: Classification of PDEs
summary: Sorting second-order linear PDEs into elliptic, parabolic and hyperbolic types by the sign of a discriminant, and what each type means for solutions.
prerequisites: [geometry/vector-and-tensor-calculus/gradient]
tags: [pde, classification, characteristics]
aliases: [classificazione delle equazioni alle derivate parziali, classificazione delle EDP]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Many partial differential equations of mathematical physics are linear and of second order, and they fall into three families whose solutions behave very differently. The family is decided by the highest-order terms alone, through a quantity that plays the same role as the discriminant of a quadratic.

## The general second-order equation

For an unknown function $u(x,y)$ of two variables, the general linear second-order PDE is

$$
A\,u_{xx} + 2B\,u_{xy} + C\,u_{yy} + D\,u_x + E\,u_y + F\,u = G ,
$$

where subscripts denote partial derivatives, and $A, B, C, D, E, F, G$ are functions of $x$ and $y$. The terms with $D$, $E$, $F$ do not affect the type. Only the principal part, built from $A$, $B$, $C$, counts.

## Elliptic, parabolic, hyperbolic

At a given point the equation is called

- **elliptic** if $B^2 - AC < 0$,
- **parabolic** if $B^2 - AC = 0$,
- **hyperbolic** if $B^2 - AC > 0$.

The names come from the conic sections $Ax^2 + 2Bxy + Cy^2 + Dx + Ey = \text{const}$. The type is unchanged by smooth changes of variables, and it may vary from point to point when $A, B, C$ depend on position.

The standard physical examples are: the Laplace equation $u_{xx} + u_{yy} = 0$ (elliptic, $A = C = 1$, $B = 0$); the heat equation $u_t = D_0\,u_{xx}$ (parabolic, only one second derivative so $AC = 0 = B$); and the wave equation $u_{tt} = c^2 u_{xx}$ (hyperbolic). For the wave equation written with $x$ first and $t$ second, $A = -c^2$, $B = 0$, $C = 1$, so $B^2 - AC = c^2 > 0$.

## Characteristics and meaning

The curves along which the principal part degenerates solve

$$
A\,(\dd y)^2 - 2B\,\dd x\,\dd y + C\,(\dd x)^2 = 0 .
$$

These **characteristic curves** are real and distinct for hyperbolic equations, real and coincident for parabolic ones, and absent (complex) for elliptic ones. Information travels along real characteristics: the wave equation has $x \mp ct = \text{const}$, which gives propagation at the finite speed $c$. Elliptic equations have no preferred direction of propagation, and solutions are smooth and determined by conditions on a closed boundary. Parabolic equations smooth and spread data in one time direction.

**Example.** The equation $x\,u_{xx} + u_{yy} = 0$ has $A = x$, $B = 0$, $C = 1$, so $B^2 - AC = -x$. It is elliptic for $x > 0$, parabolic on the line $x = 0$, and hyperbolic for $x < 0$. A second check: $3u_{xx} + 4u_{xy} + 2u_{yy} = 0$ has $B = 2$, so $B^2 - AC = 4 - 6 = -2 < 0$, hence elliptic.

**Use in physics.** Static potentials (electrostatics, steady incompressible potential flow) are elliptic, diffusion is parabolic, and wave propagation is hyperbolic. Deciding the type tells you which [boundary and initial conditions](boundary-and-initial-conditions.md) give a sensible problem. The concept of characteristics is developed further in the [method of characteristics](method-of-characteristics.md).
