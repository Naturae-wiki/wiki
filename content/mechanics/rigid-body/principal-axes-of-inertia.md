---
id: mechanics/rigid-body/principal-axes-of-inertia
title: "Principal axes of inertia"
summary: "The eigenvectors of the inertia tensor and the principal moments."
prerequisites: [mechanics/rigid-body/inertia-tensor, algebra/linear-algebra/spectral-theorem]
tags: [rigid-body, inertia-tensor, linear-algebra]
aliases: ["assi principali d'inerzia"]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
For every rigid body and every point, there are three mutually perpendicular axes, the **principal axes of inertia**, about which the [inertia tensor](inertia-tensor.md) is diagonal. About these axes, angular momentum and angular velocity are parallel.

## Angular momentum and the inertia tensor

For a body rotating with angular velocity $\vec\omega$ about a fixed point (or about its center of mass),

$$
\vec L = \mathsf{I}\,\vec\omega, \qquad L_i = \sum_j I_{ij}\,\omega_j
$$

with $I_{ij} = \int\left(r^2\delta_{ij} - x_ix_j\right)\dd m$. In general $\vec L$ is not parallel to $\vec\omega$.

## Principal axes as eigenvectors

$\mathsf{I}$ is a real symmetric matrix. By the [spectral theorem](../../algebra/linear-algebra/spectral-theorem.md) it has three real eigenvalues $I_1, I_2, I_3$, the **principal moments of inertia**, and three orthogonal eigenvectors, the principal axes. In the basis of the principal axes,

$$
\mathsf{I} = \begin{pmatrix} I_1 & 0 & 0 \\ 0 & I_2 & 0 \\ 0 & 0 & I_3 \end{pmatrix}, \qquad \vec L = (I_1\omega_1,\ I_2\omega_2,\ I_3\omega_3), \qquad K = \tfrac12\left(I_1\omega_1^2 + I_2\omega_2^2 + I_3\omega_3^2\right)
$$

All principal moments are non-negative, and each is at most the sum of the other two (triangle inequality).

## Finding them by symmetry

- Any axis of rotational symmetry is a principal axis.
- Any axis perpendicular to a plane of mirror symmetry is a principal axis.
- If two principal moments are equal ($I_1 = I_2$, a **symmetric top**), every axis in their plane is principal.
- If all three are equal (a sphere, a cube about its centre), every axis is principal.

**Example.** A uniform rectangular box with sides $a, b, c$: principal axes are parallel to the edges through the centre, with $I_1 = \frac1{12}M(b^2 + c^2)$ and cyclic permutations.

## Why they matter

If a body rotates about a principal axis, $\vec L \parallel \vec\omega$ and, for a fixed direction of rotation, $\vec L$ is constant: no torque is needed to maintain the rotation. About any other axis $\vec L$ turns with the body, and the bearings must supply a torque $\dd\vec L/\dd t$. A wheel whose axle is not a principal axis is **dynamically unbalanced** and shakes the car; balancing it means adding small weights to make the axle principal.

The free rotation about the principal axes is studied in [torque-free rigid body](torque-free-rigid-body.md) and [Euler's equations](eulers-equations.md).
