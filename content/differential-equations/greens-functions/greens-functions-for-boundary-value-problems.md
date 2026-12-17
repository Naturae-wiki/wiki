---
id: differential-equations/greens-functions/greens-functions-for-boundary-value-problems
title: "Green's functions for boundary value problems"
summary: "Constructing the Green's function that satisfies given boundary conditions and solves inhomogeneous problems."
prerequisites: [differential-equations/greens-functions/greens-functions-for-differential-operators, differential-equations/partial-differential-equations/boundary-and-initial-conditions]
tags: [green-functions, boundary-value-problems, ode]
aliases: [funzioni di Green per problemi al contorno]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

A [Green's function](greens-functions-for-differential-operators.md) only solves a physical problem if it also obeys the same boundary conditions as the unknown field. For a boundary value problem on an interval, the Green's function is built by joining solutions of the homogeneous equation at the source point.

## Construction for a second-order operator

Take $L u = u'' + p(x)u' + q(x) u = f(x)$ on $a<x<b$, with homogeneous boundary conditions at both ends (for example $u(a)=u(b)=0$). We look for $G(x,x')$ with $L_xG=\delta(x-x')$ and the same boundary conditions. Away from $x=x'$ the equation is homogeneous, so:

1. For $x<x'$, $G=A\,u_1(x)$, where $u_1$ solves $Lu_1=0$ and satisfies the condition at $x=a$.
2. For $x>x'$, $G=B\,u_2(x)$, where $u_2$ solves $Lu_2=0$ and satisfies the condition at $x=b$.
3. At $x=x'$, $G$ is continuous and its derivative jumps by $1$: $\partial_xG\big|_{x'^+}-\partial_xG\big|_{x'^-}=1$.

Steps 1 to 3 fix $A$ and $B$ provided $u_1$ and $u_2$ are linearly independent, that is, provided the homogeneous problem has only the trivial solution. The jump condition comes from integrating $L_xG=\delta$ across $x'$. The solution is then $u(x)=\int_a^b G(x,x')f(x')\,\dd x'$, and $G$ is symmetric, $G(x,x')=G(x',x)$, when $L$ is self-adjoint.

## Worked example

Solve $u''=f$ on $[0,1]$ with $u(0)=u(1)=0$. Take $u_1=x$ and $u_2=x-1$. With $x_<=\min(x,x')$ and $x_>=\max(x,x')$,

$$
G(x,x') = -\,x_<\,(1-x_>) .
$$

Check the jump: for $x<x'$, $\partial_xG=-(1-x')$; for $x>x'$, $\partial_xG=x'$; the difference is $x'+(1-x')=1$, as required. For the uniform source $f=1$:

$$
u(x)=-(1-x)\int_0^x x'\,\dd x' - x\int_x^1 (1-x')\,\dd x' = -\tfrac12 x(1-x) .
$$

At $x=\tfrac12$ this gives $u=-\tfrac18$. Direct check: $u=\tfrac12 x(x-1)$ has $u''=1$ and vanishes at both ends.

## Inhomogeneous boundary values and existence

If the boundary values are not zero, solve for a homogeneous-boundary problem after subtracting any function that meets the boundary data, or use Green's second identity, which adds surface terms involving $u$ and $\partial u/\partial n$ on the boundary. If the homogeneous problem has a non-trivial solution (as for $u''=f$ with $u'(0)=u'(1)=0$, where constants are allowed), no ordinary Green's function exists. A solution then exists only if $f$ is orthogonal to that solution, and a modified Green's function is used.

## Use in physics

The same construction gives the potential of a charge distribution between grounded plates, the deflection of a string or beam under a distributed load, and the steady-state temperature of a rod with heat sources. In more dimensions, $G$ for the Poisson equation inside a region with a given boundary is found with the [method of images](method-of-images.md) or by eigenfunction expansion.
