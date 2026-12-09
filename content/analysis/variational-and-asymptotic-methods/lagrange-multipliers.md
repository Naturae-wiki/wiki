---
id: analysis/variational-and-asymptotic-methods/lagrange-multipliers
title: "Lagrange multipliers"
summary: "Constrained extremization by adding multiplied constraint terms to the function or functional."
prerequisites: [analysis/variational-and-asymptotic-methods/euler-lagrange-equation]
tags: [variational-methods, constraints, optimisation]
aliases: [moltiplicatori di Lagrange]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Many extremum problems come with side conditions: maximise an area at fixed perimeter, minimise an energy at fixed particle number. The method of Lagrange multipliers handles them by adding the constraint to the quantity to be extremised, multiplied by a new unknown number that is then determined along with the answer.

## Functions of several variables

To find stationary points of $f(x_1,\dots,x_n)$ subject to $g(x_1,\dots,x_n)=0$, form

$$
\Phi(x_1,\dots,x_n,\lambda)=f-\lambda\,g
$$

and require all partial derivatives of $\Phi$ to vanish. The equation $\partial\Phi/\partial\lambda=0$ reproduces the constraint, and $\partial\Phi/\partial x_i=0$ gives $\nabla f=\lambda\nabla g$. Geometrically, at a constrained extremum the level surface of $f$ is tangent to the constraint surface, so the two gradients are parallel, and $\lambda$ is their ratio. With several constraints $g_j=0$ one multiplier $\lambda_j$ is used for each. The multiplier is also a sensitivity: $\lambda=\dd f_\text{ext}/\dd c$ if the constraint is changed to $g=c$.

## Worked example

Maximise $f=xy$ (the area of a rectangle with sides $x,y$) subject to $g=x+y-10=0$ (a half-perimeter of $10\unit{m}$). The conditions are $y=\lambda$, $x=\lambda$, $x+y=10$. Then $x=y=5\unit{m}$, $\lambda=5\unit{m}$, and the maximum area is $25\unit{m^2}$. Check: $\lambda=\dd f_\text{ext}/\dd c$ with $f_\text{ext}=c^2/4$ gives $c/2=5$ at $c=10$, in agreement. A limiting case: for a very elongated rectangle $x=9.9$, $y=0.1$ the area is only $0.99\unit{m^2}$, far below $25\unit{m^2}$.

## Constraints on functionals

The same idea applies to functionals. To extremise $J[y]=\int F\,\dd x$ subject to an integral constraint $K[y]=\int G\,\dd x=\ell$ with fixed end points (an isoperimetric problem), one makes $J-\lambda K$ stationary and applies the [Euler-Lagrange equation](euler-lagrange-equation.md) to $F-\lambda G$:

$$
\frac{\dd}{\dd x}\frac{\partial(F-\lambda G)}{\partial y'}-\frac{\partial(F-\lambda G)}{\partial y}=0 .
$$

The solution contains $\lambda$ and the integration constants, fixed by $K[y]=\ell$ and the boundary values. For holonomic constraints $g(x,y,z)=0$ among the dependent functions, the multiplier $\lambda(x)$ becomes a function. Classic results include the circle as the closed curve of given length with the greatest area, and the catenary as the shape of a hanging chain, which minimises the potential energy at fixed chain length.

## Uses in physics

In mechanics, multipliers give the constraint forces: for a bead on a wire, $\lambda$ is proportional to the normal force. In statistical mechanics the Boltzmann distribution comes from maximising entropy subject to fixed normalisation and mean energy, with multipliers related to $1/(k_BT)$ and the partition function. In quantum mechanics, minimising $\langle\psi|H|\psi\rangle$ with the constraint $\langle\psi|\psi\rangle=1$ gives the Schrödinger equation, with the energy $E$ playing the role of the multiplier.
