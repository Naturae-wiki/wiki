---
id: mechanics/rigid-body/inertia-tensor
title: Inertia tensor
summary: The matrix relating angular momentum to angular velocity for a rigid body, with its principal axes and moments.
prerequisites: [mechanics/rigid-body/moment-of-inertia, geometry/vector-and-tensor-calculus/cartesian-tensors]
tags: [rigid-body, tensors, rotation]
aliases: ["tensore d'inerzia"]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

For rotation about a single fixed axis the [moment of inertia](moment-of-inertia.md) is one number. For a body free to turn about any axis through a fixed point, the angular momentum $\vec L$ generally does not point along the angular velocity $\vec\omega$, and a $3\times 3$ matrix is needed to connect them.

## Definition

Let a rigid body rotate with angular velocity $\vec\omega$ about a point $O$ (for instance its centre of mass), and let $\vec r_i = (x_1,x_2,x_3)$ be the position of particle $i$ relative to $O$. Its velocity is $\vec v_i = \vec\omega\times\vec r_i$, so

$$
\vec L = \sum_i m_i\, \vec r_i \times(\vec\omega\times\vec r_i) = \sum_i m_i\left[r_i^2\,\vec\omega - (\vec r_i\cdot\vec\omega)\,\vec r_i\right].
$$

This is linear in $\vec\omega$, so $L_j = \sum_k I_{jk}\,\omega_k$ with the inertia tensor

$$
I_{jk} = \sum_i m_i\left(r_i^2\,\delta_{jk} - x_{i,j}\,x_{i,k}\right) \;\to\; \int \rho\left(r^2\delta_{jk} - x_j x_k\right)\dd V .
$$

Here $\delta_{jk}$ is the Kronecker delta. The diagonal entries are moments of inertia about the coordinate axes, for instance $I_{xx} = \sum m(y^2+z^2)$. The off-diagonal entries, such as $I_{xz} = -\sum m\,xz$, are called products of inertia. The tensor is symmetric, and the kinetic energy of rotation is

$$
K = \tfrac12\,\vec\omega\cdot\vec L = \tfrac12\sum_{jk} I_{jk}\,\omega_j\omega_k ,
$$

a [quadratic form](../../algebra/linear-algebra/quadratic-forms.md) in $\vec\omega$ that is positive for any $\vec\omega\ne 0$.

## Principal axes

A real symmetric matrix can always be diagonalised by an orthogonal change of axes (see [eigenvalues and eigenvectors](../../algebra/linear-algebra/eigenvalues-and-eigenvectors.md)). In the body-fixed axes that do this, the **principal axes**, the tensor is $\mathrm{diag}(I_1, I_2, I_3)$ and

$$
L_a = I_a\,\omega_a, \qquad K = \tfrac12\left(I_1\omega_1^2 + I_2\omega_2^2 + I_3\omega_3^2\right).
$$

The numbers $I_1, I_2, I_3$ are the principal moments. If $\vec\omega$ lies along a principal axis, then $\vec L\parallel\vec\omega$. Symmetry helps: an axis of rotational symmetry is a principal axis, and so is any axis perpendicular to a mirror plane of the body. If two principal moments are equal the body is a symmetric top, and if all three are equal (a sphere or a cube) every axis through $O$ is principal.

The principal moments obey triangle inequalities, for example $I_1 + I_2 \ge I_3$, because $I_1 + I_2 = \sum m(x_1^2+x_2^2+2x_3^2)\ge \sum m(x_1^2+x_2^2)=I_3$.

## Worked example

Two point masses of $1\unit{kg}$ sit at $(1,0,1)\unit{m}$ and $(-1,0,-1)\unit{m}$, joined by a massless rod. For each mass $r^2 = 2\unit{m^2}$, so

$$
I = \begin{pmatrix} 2 & 0 & -2 \\ 0 & 4 & 0 \\ -2 & 0 & 2 \end{pmatrix}\unit{kg\,m^2}.
$$

The $y$ direction is already principal with $I = 4$. The $xz$ block has eigenvalues $0$ (eigenvector $(1,0,1)$, along the rod) and $4$ (eigenvector $(1,0,-1)$). The principal moments are therefore $0, 4, 4\unit{kg\,m^2}$: the dumbbell has no moment about its own axis, which is the limiting case of point masses lying on the axis.

Now let $\vec\omega = (0,0,1)\unit{rad/s}$. Then $\vec L = I\vec\omega = (-2,0,2)\unit{kg\,m^2/s}$, which is not parallel to $\vec\omega$, and $K = \tfrac12\vec\omega\cdot\vec L = 1\unit{J}$. Directly, each mass has speed $|\vec\omega\times\vec r| = 1\unit{m/s}$, giving $K = 2\cdot\tfrac12(1)(1)^2 = 1\unit{J}$.

Because $\vec L$ and $\vec\omega$ differ in direction, a torque is needed even to keep $\vec\omega$ constant: this is the origin of [Euler's equations](eulers-equations.md).
