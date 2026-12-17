---
id: geometry/vector-algebra/vector-components
title: "Vector components"
summary: "Components in a Cartesian basis, unit vectors and how to add vectors by components."
prerequisites: [geometry/vector-algebra/vector-addition]
tags: [vectors, coordinates]
references:
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Sections \"Vector Notation\" and \"Addition of vectors given their components\"."
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 5.2 \"Vector Addition and Subtraction: Analytical Methods\": resolving vectors into components."
aliases: [componenti di un vettore, componenti cartesiane]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Choosing Cartesian axes turns every vector into a list of numbers, its **components**, and turns vector geometry into arithmetic.

## Components in a Cartesian basis

Let $\uI$, $\uJ$, $\uK$ be unit vectors along the $x$, $y$ and $z$ axes. Every vector can be written uniquely as

$$
\vec A = A_x\,\uI + A_y\,\uJ + A_z\,\uK
$$

The numbers $A_x$, $A_y$, $A_z$ are the components. Each is the signed length of the projection of $\vec A$ on its axis: positive if the projection points along the axis, negative otherwise.

![A vector $\vec A$ in the plane and its components $A_x = A\cos\theta$ and $A_y = A\sin\theta$, the projections on the two axes.](../../../figures/geometry/vector-algebra/vector-components.svg)

## From magnitude and direction to components, and back

In two dimensions, a vector of magnitude $A$ making an angle $\theta$ with the positive $x$ axis (measured counterclockwise) has

$$
A_x = A\cos\theta, \qquad A_y = A\sin\theta
$$

Conversely, by Pythagoras' theorem,

$$
A = \sqrt{A_x^2 + A_y^2}, \qquad \tan\theta = \frac{A_y}{A_x}
$$

The inverse tangent alone gives an angle between $-90^\circ$ and $90^\circ$; when $A_x < 0$ add $180^\circ$ (in code, use the two-argument function `atan2(A_y, A_x)`). In three dimensions $A = \sqrt{A_x^2 + A_y^2 + A_z^2}$.

## Operations by components

Addition and scalar multiplication act component by component:

$$
\vec A + \vec B = (A_x + B_x)\,\uI + (A_y + B_y)\,\uJ + (A_z + B_z)\,\uK, \qquad c\vec A = cA_x\,\uI + cA_y\,\uJ + cA_z\,\uK
$$

This follows from the [properties of vector addition](vector-addition.md): regroup the terms along each unit vector. A vector equation such as $\vec F = m\vec a$ is therefore three ordinary equations, $F_x = m a_x$, $F_y = m a_y$, $F_z = m a_z$.

**Example.** A displacement of $10\unit{m}$ at $30^\circ$ north of east followed by $6\unit{m}$ due north. With $x$ east and $y$ north: first leg $(8.66, 5.00)\unit{m}$, second $(0, 6.00)\unit{m}$, sum $(8.66, 11.00)\unit{m}$. Magnitude $\sqrt{8.66^2 + 11.00^2} \approx 14.0\unit{m}$, direction $\arctan(11.00/8.66) \approx 51.8^\circ$ north of east.

## Components depend on the axes

The vector itself does not change if the axes are rotated, but its components do. For a rotation of the axes by an angle $\phi$ about $z$,

$$
A_{x'} = A_x\cos\phi + A_y\sin\phi, \qquad A_{y'} = -A_x\sin\phi + A_y\cos\phi
$$

and the magnitude is the same in both frames. Choosing axes adapted to the problem, for example along and across an [inclined plane](../../mechanics/newtonian-dynamics/inclined-plane.md), often makes the components simple.
