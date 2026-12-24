---
id: geometry/vector-and-tensor-calculus/gradient
title: Gradient
summary: The vector of partial derivatives of a scalar field, pointing in the direction of steepest increase.
prerequisites: []
tags: [vector-calculus, scalar-fields, derivatives]
aliases: [gradiente]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

A scalar field assigns a number $f(\vec r)$ to every point of space, such as a temperature or a potential energy. The gradient packages all the first partial derivatives of $f$ into one vector and tells you, at each point, how the field changes when you move in any direction.

## Definition in Cartesian coordinates

For a differentiable scalar field $f(x,y,z)$ the gradient is

$$
\nabla f = \frac{\partial f}{\partial x}\,\uI + \frac{\partial f}{\partial y}\,\uJ + \frac{\partial f}{\partial z}\,\uK
$$

where $\uI,\uJ,\uK$ are the Cartesian unit vectors. The symbol $\nabla$ ("nabla" or "del") is the operator $\uI\,\partial_x + \uJ\,\partial_y + \uK\,\partial_z$. If $f$ has dimensions $[F]$ and $x$ has dimension $[L]$, then $\nabla f$ has dimensions $[F][L]^{-1}$. The gradient of a scalar is a vector field.

## Directional derivative

Let $\vers{n}$ be a unit vector. The rate of change of $f$ per unit length along $\vers n$ is the directional derivative

$$
\frac{\dd f}{\dd s} = \vers n\cdot\nabla f = |\nabla f|\cos\theta
$$

where $\theta$ is the angle between $\vers n$ and $\nabla f$. This follows from the chain rule: along the line $\vec r(s)=\vec r_0+s\,\vers n$, $\dd f/\dd s = \sum_i \partial_i f\, n_i$. Two consequences follow immediately. The largest rate of change occurs for $\theta=0$, so $\nabla f$ points in the direction of steepest increase and its magnitude is that maximal rate. For $\theta=\pi/2$ the rate vanishes, so $\nabla f$ is perpendicular to the level surfaces $f=\text{const}$.

## Line integrals and conservative fields

For any path from $A$ to $B$,

$$
\int_A^B \nabla f\cdot\dd\vec r = f(B)-f(A)
$$

so the integral depends only on the endpoints. In physics a conservative force is written $\vec F=-\nabla U$, with $U$ the potential energy, and the electrostatic field is $\vec E=-\nabla V$. The work done by $\vec F$ between two points is then $U(A)-U(B)$ regardless of the path.

**Example.** Take $f(x,y,z)=x^2y+z$. Then $\nabla f = 2xy\,\uI + x^2\,\uJ + \uK$. At the point $(1,2,0)$ this is $4\,\uI+\uJ+\uK$, of magnitude $\sqrt{18}\approx 4.24$. The rate of change along the unit vector $\vers n = (\uI+\uJ)/\sqrt2$ is $(4+1)/\sqrt2\approx 3.54$, smaller than the maximum $4.24$, as it must be.

The figure shows this example in the plane $z = 0$, where $f = x^2y$. The level curves $x^2y = c$ are drawn for several values of $c$, and the in-plane part $(4, 1)$ of the gradient at $(1,2)$ is perpendicular to the level curve through that point. Its projection on $\vers n$ is the directional derivative $3.54$. The $\uK$ component of $\nabla f$, equal to $1$, points out of the plane and is not drawn.

![Level curves of x²y in the plane z = 0, with grey arrows along the gradient direction. At the point (1, 2) the in-plane part (4, 1) of the gradient is perpendicular to the level curve x²y = 2; its projection on n = (1, 1)/√2 has length 3.54, less than the full magnitude √18 ≈ 4.24](../../../figures/geometry/vector-and-tensor-calculus/gradient-level-curves.svg)

**Limiting case.** For a field depending only on $x$, $f=f(x)$, the gradient reduces to $f'(x)\,\uI$, the ordinary derivative.

For the next operators built from $\nabla$, see the [divergence](divergence.md) and the [curl](curl.md).
