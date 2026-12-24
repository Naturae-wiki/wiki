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
  - title: "Atan2"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Atan2"
    license: "CC-BY-SA-4.0"
    note: "Range of the one-argument arctangent, the half-turn correction for x < 0, and argument order in different languages."
  - title: "Rotation of axes in two dimensions"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Rotation_of_axes_in_two_dimensions"
    license: "CC-BY-SA-4.0"
    note: "Formulas for the coordinates in axes rotated by an angle, and their derivation."
aliases: [componenti di un vettore, componenti cartesiane, scomposizione di un vettore]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Choosing Cartesian axes turns every vector into a list of numbers, its **components**, and turns vector geometry into arithmetic. Instead of drawing arrows tip to tail and measuring the result with a ruler and protractor, one adds and scales numbers. The picture to keep in mind is a vector as the diagonal of a box whose edges lie along the axes: the components are the signed lengths of those edges.

## Components in a Cartesian basis

Let $\uI$, $\uJ$, $\uK$ be unit vectors (vectors of length one, without units) along the $x$, $y$ and $z$ axes, which are mutually perpendicular. Every vector can be written uniquely as

$$
\vec A = A_x\,\uI + A_y\,\uJ + A_z\,\uK
$$

The numbers $A_x$, $A_y$, $A_z$ are the components; they carry the units of $\vec A$, so a force of a few newtons has components in newtons. Each is the signed length of the projection of $\vec A$ on its axis: positive if the projection points along the axis, negative otherwise. The three terms $A_x\uI$, $A_y\uJ$, $A_z\uK$ are vectors, sometimes called the *vector components*; their sum, by the [tip-to-tail rule](vector-addition.md), is $\vec A$.

![A vector $\vec A$ in the plane and its components $A_x = A\cos\theta$ and $A_y = A\sin\theta$, the projections on the two axes.](../../../figures/geometry/vector-algebra/vector-components.svg)

The figure shows the two-dimensional case: dropping perpendiculars from the tip of $\vec A$ onto the axes gives the two components, and the vector is the diagonal of the rectangle they span.

**Why the decomposition exists and is unique.** In the plane, draw the line through the tip of $\vec A$ parallel to the $y$ axis; it meets the $x$ axis at a point whose coordinate is $A_x$, and the rest of the vector, $\vec A - A_x\uI$, lies along the $y$ axis, so it equals $A_y\uJ$ for some number $A_y$. If there were two decompositions, $A_x\uI + A_y\uJ = A'_x\uI + A'_y\uJ$, then $(A_x - A'_x)\uI = (A'_y - A_y)\uJ$: a vector along $x$ equal to a vector along $y$, which is possible only if both are zero. So $A'_x = A_x$ and $A'_y = A_y$. The same argument works in three dimensions. Because the axes are perpendicular, the component along $x$ is also the [dot product](dot-product.md) $A_x = \vec A\cdot\uI$.

## From magnitude and direction to components, and back

In two dimensions, a vector of magnitude $A$ making an angle $\theta$ with the positive $x$ axis (measured counterclockwise) has

$$
A_x = A\cos\theta, \qquad A_y = A\sin\theta
$$

These come from the right triangle whose hypotenuse is $\vec A$, and they keep the right signs in every quadrant, because cosine and sine do. Conversely, by Pythagoras' theorem,

$$
A = \sqrt{A_x^2 + A_y^2}, \qquad \tan\theta = \frac{A_y}{A_x}
$$

The inverse tangent alone gives an angle between $-90^\circ$ and $90^\circ$, and it cannot tell $\vec A$ from $-\vec A$, since both have the same ratio $A_y/A_x$. When $A_x < 0$ add $180^\circ$; in code, use the two-argument function `atan2(A_y, A_x)`, which picks the quadrant from the signs (some spreadsheets take the arguments in the other order). In three dimensions $A = \sqrt{A_x^2 + A_y^2 + A_z^2}$, by Pythagoras applied twice: first to the projection on the $xy$ plane, then to that projection and $A_z$. The direction can be given by the angles $\alpha$, $\beta$, $\gamma$ with the three axes, whose *direction cosines* are $\cos\alpha = A_x/A$, $\cos\beta = A_y/A$, $\cos\gamma = A_z/A$, and satisfy $\cos^2\alpha + \cos^2\beta + \cos^2\gamma = 1$.

**Check.** For $\theta = 0$ the formulas give $A_x = A$, $A_y = 0$: a vector along the $x$ axis has no $y$ component. For $\theta = 90^\circ$ the roles swap. In every case $A_x^2 + A_y^2 = A^2(\cos^2\theta + \sin^2\theta) = A^2$, so going to components and back returns the same magnitude.

**Example (quadrant).** The vector $\vec A = (-3, -4)\unit{m}$ has $A = \sqrt{9 + 16} = 5\unit{m}$. A calculator gives $\arctan\big((-4)/(-3)\big) = \arctan(4/3) \approx 53.1^\circ$, which points into the first quadrant, the opposite way. Since $A_x < 0$, the correct direction is $53.1^\circ + 180^\circ = 233.1^\circ$, equivalently $-126.9^\circ$, the value `atan2(-4, -3)` returns.

## Operations by components

Addition and scalar multiplication act component by component:

$$
\vec A + \vec B = (A_x + B_x)\,\uI + (A_y + B_y)\,\uJ + (A_z + B_z)\,\uK, \qquad c\vec A = cA_x\,\uI + cA_y\,\uJ + cA_z\,\uK
$$

This follows from the [properties of vector addition](vector-addition.md): write both vectors in components, use commutativity and associativity to collect the terms along each unit vector, and use distributivity, $A_x\uI + B_x\uI = (A_x + B_x)\uI$. Two vectors are equal exactly when all their components are equal, by uniqueness. A vector equation such as $\vec F = m\vec a$ is therefore three ordinary equations, $F_x = m a_x$, $F_y = m a_y$, $F_z = m a_z$.

**Example (displacements).** A walker goes $10\unit{m}$ at $30^\circ$ north of east, then $6\unit{m}$ due north. With $x$ east and $y$ north, the first leg is $(10\cos 30^\circ, 10\sin 30^\circ) = (8.66, 5.00)\unit{m}$, the second $(0, 6.00)\unit{m}$, and the sum $(8.66, 11.00)\unit{m}$. The magnitude is $\sqrt{8.66^2 + 11.00^2} \approx 14.0\unit{m}$ and the direction $\arctan(11.00/8.66) \approx 51.8^\circ$ north of east; here $A_x > 0$, so no correction is needed. The result is less than $10 + 6 = 16\unit{m}$, as it must be for legs that are not parallel.

## Components depend on the axes

The vector itself does not change if the axes are rotated, but its components do. Rotate the axes counterclockwise by an angle $\phi$ about $z$. The new unit vectors are $\uI' = \cos\phi\,\uI + \sin\phi\,\uJ$ and $\uJ' = -\sin\phi\,\uI + \cos\phi\,\uJ$, and the new components are the projections on them, $A_{x'} = \vec A\cdot\uI'$ and $A_{y'} = \vec A\cdot\uJ'$:

$$
A_{x'} = A_x\cos\phi + A_y\sin\phi, \qquad A_{y'} = -A_x\sin\phi + A_y\cos\phi
$$

Squaring and adding, the cross terms cancel and $A_{x'}^2 + A_{y'}^2 = A_x^2 + A_y^2$: the magnitude is the same in both frames. Repeating the walker's example with the $x'$ axis along the first leg ($\phi = 30^\circ$): the first leg is $(10, 0)\unit{m}$, the second $(6\sin 30^\circ, 6\cos 30^\circ) = (3.00, 5.20)\unit{m}$, and the sum $(13.0, 5.20)\unit{m}$. These numbers differ from $(8.66, 11.00)$, but the magnitude is again $\sqrt{13.0^2 + 5.20^2} \approx 14.0\unit{m}$.

Choosing axes adapted to the problem often makes the components simple: for a block on an [inclined plane](../../mechanics/newtonian-dynamics/inclined-plane.md) of angle $\theta$, axes along and across the slope split the weight $mg$ into $mg\sin\theta$ along the slope and $mg\cos\theta$ into it. For $m = 2.0\unit{kg}$ and $\theta = 30^\circ$, these are $9.8\unit{N}$ and $17.0\unit{N}$.

## Common mistakes

- **Using sine and cosine the wrong way round.** $A\cos\theta$ is the component along the side *adjacent* to the angle; if $\theta$ is measured from the $y$ axis, the roles swap.
- **Trusting the one-argument arctangent** for vectors with $A_x < 0$, as in the quadrant example.
- **Adding magnitudes instead of components.** $|\vec A + \vec B| = A + B$ only for parallel vectors pointing the same way.
- **Treating components as the vector.** The list $(A_x, A_y, A_z)$ describes $\vec A$ only together with the axes; a different choice of axes gives different numbers for the same arrow.
- **Using these formulas with non-perpendicular axes.** On oblique axes the projections and the parallelogram edges differ, and $A^2 \ne A_x^2 + A_y^2$.

## Where it fits

Components build on [vectors](vectors.md) and [vector addition](vector-addition.md), and they are the working tool of almost everything that follows: the [dot product](dot-product.md) and [cross product](cross-product.md) are computed from them, and [vector functions of a scalar](vector-functions-of-a-scalar.md) are differentiated one component at a time. In mechanics, [projectile motion](../../mechanics/kinematics/projectile-motion.md) splits into two independent one-dimensional motions along the axes, and [Newton's laws](../../mechanics/newtonian-dynamics/newtons-laws.md) are solved component by component. Curvilinear coordinates, such as the polar ones in [kinematics in polar coordinates](../../mechanics/kinematics/kinematics-in-polar-coordinates.md), use unit vectors that change from point to point, and the rotation rule above is the first step towards [Cartesian tensors](../vector-and-tensor-calculus/cartesian-tensors.md).
