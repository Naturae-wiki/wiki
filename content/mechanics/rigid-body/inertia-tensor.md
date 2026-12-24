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
For rotation about a fixed axis, one number, the [moment of inertia](moment-of-inertia.md), tells how the body responds. For a body that may turn about any axis through a point, one number is not enough, for two reasons. The resistance depends on the direction of the axis. And, more surprisingly, the angular momentum $\vec L$ generally does not point along the angular velocity $\vec\omega$. Picture a dumbbell mounted askew on an axle: the axle stays still, but $\vec L$ is tilted, and it is carried around as the dumbbell turns. The **inertia tensor** is the object that takes the vector $\vec\omega$ and returns the vector $\vec L$. In a set of axes it is a symmetric $3\times3$ matrix.

## Definition

Let a rigid body rotate with angular velocity $\vec\omega$, in $\mathrm{rad/s}$, about a point $O$ that is fixed or is the centre of mass. Let particle $i$, of mass $m_i$, have position $\vec r_i$ relative to $O$. Its velocity relative to $O$ is $\vec v_i = \vec\omega\times\vec r_i$ ([rigid-body kinematics](rigid-body-kinematics.md)), so

$$
\vec L = \sum_i m_i\,\vec r_i\times(\vec\omega\times\vec r_i) = \sum_i m_i\left[r_i^2\,\vec\omega - (\vec r_i\cdot\vec\omega)\,\vec r_i\right] .
$$

The second form uses the identity $\vec a\times(\vec b\times\vec c) = \vec b\,(\vec a\cdot\vec c) - \vec c\,(\vec a\cdot\vec b)$. Now write component $j$. In the first term $\omega_j = \sum_k\delta_{jk}\,\omega_k$, where the Kronecker delta $\delta_{jk}$ is $1$ if $j = k$ and $0$ otherwise. In the second, $\vec r_i\cdot\vec\omega = \sum_kx_{i,k}\,\omega_k$, where $x_{i,k}$ is the $k$-th coordinate of particle $i$. Collecting the factor $\omega_k$ gives $L_j = \sum_kI_{jk}\,\omega_k$, with

$$
I_{jk} = \sum_i m_i\left(r_i^2\,\delta_{jk} - x_{i,j}\,x_{i,k}\right) \quad\longrightarrow\quad \int\rho\left(r^2\delta_{jk} - x_jx_k\right)\dd V
$$

for a continuous body of density $\rho$. The unit is $\mathrm{kg\,m^2}$. The formula is built from $\delta_{jk}$ and products of coordinates, so under a rotation of the axes by a matrix $R$ it changes as $I' = R\,I\,R^{\mathsf T}$. That is what makes it a [tensor](../../geometry/vector-and-tensor-calculus/cartesian-tensors.md) and not just a table of nine numbers.

## What the entries mean

Written out,

$$
I = \begin{pmatrix} \sum m(y^2 + z^2) & -\sum mxy & -\sum mxz \\ -\sum mxy & \sum m(x^2 + z^2) & -\sum myz \\ -\sum mxz & -\sum myz & \sum m(x^2 + y^2) \end{pmatrix} .
$$

- The **diagonal** entries are the ordinary moments of inertia about the three coordinate axes.
- The **off-diagonal** entries are the **products of inertia**. They measure lopsidedness: $I_{xz}$ vanishes if for every mass at $(x, y, z)$ there is an equal one at $(-x, y, z)$. If $\vec\omega$ lies along $z$, then $I_{xz}$ and $I_{yz}$ give the sideways parts of $\vec L$.

The matrix is symmetric, so six numbers describe it. They contain the moment of inertia about *every* axis through $O$. If $\vers{n}$ is a unit vector, the distance $R$ of a particle from the axis along $\vers n$ satisfies $R^2 = r^2 - (\vec r\cdot\vers n)^2$, and therefore

$$
\sum_{jk}n_j\,I_{jk}\,n_k = \sum_i m_i\left[r_i^2 - (\vec r_i\cdot\vers n)^2\right] = \sum_i m_iR_i^2 = I_n .
$$

## Kinetic energy

The kinetic energy of the motion about $O$ is $K = \frac12\sum m_i\,\vec v_i\cdot(\vec\omega\times\vec r_i)$. Permuting the triple product cyclically turns $\vec v_i\cdot(\vec\omega\times\vec r_i)$ into $\vec\omega\cdot(\vec r_i\times\vec v_i)$, so

$$
K = \tfrac12\,\vec\omega\cdot\vec L = \tfrac12\sum_{jk}I_{jk}\,\omega_j\omega_k .
$$

This is a [quadratic form](../../algebra/linear-algebra/quadratic-forms.md) in $\vec\omega$. Being a kinetic energy, it is never negative. It is zero for some $\vec\omega\ne0$ only if all the mass lies on a single line through $O$ and $\vec\omega$ points along that line. Since $K\ge0$, the angle between $\vec\omega$ and $\vec L$ is never more than $90^\circ$.

## Principal axes in brief

A real symmetric matrix can always be made diagonal by turning the axes. The special axes are the body's **principal axes**, and the diagonal entries $I_1, I_2, I_3$ are the **principal moments**. In these axes

$$
L_a = I_a\,\omega_a, \qquad K = \tfrac12\left(I_1\omega_1^2 + I_2\omega_2^2 + I_3\omega_3^2\right) .
$$

Only when $\vec\omega$ lies along a principal axis is $\vec L$ parallel to it. How to find these axes, by symmetry or as [eigenvectors](../../algebra/linear-algebra/eigenvalues-and-eigenvectors.md), is the subject of [principal axes of inertia](principal-axes-of-inertia.md).

## Worked example: a tilted dumbbell

Two point masses of $1\unit{kg}$ sit at $(1,0,1)\unit{m}$ and $(-1,0,-1)\unit{m}$, joined by a massless rod through the origin. For each mass $r^2 = 2\unit{m^2}$, and $xz = 1\unit{m^2}$, $xy = yz = 0$. Hence

$$
I = \begin{pmatrix} 2 & 0 & -2 \\ 0 & 4 & 0 \\ -2 & 0 & 2 \end{pmatrix}\unit{kg\,m^2} .
$$

Let it turn about the $z$ axis with $\vec\omega = (0,0,1)\unit{rad/s}$. The third column of the matrix gives $\vec L = (-2,0,2)\unit{kg\,m^2/s}$, at $45^\circ$ to $\vec\omega$ and at right angles to the rod, as on the left of the figure.

**Check of the energy.** $K = \frac12\vec\omega\cdot\vec L = 1\unit{J}$. Directly, each mass is $1\unit{m}$ from the axis and moves at $1\unit{m/s}$, giving $K = 2\cdot\frac12(1)(1)^2 = 1\unit{J}$.

**The torque.** The dumbbell turns at a constant rate, yet $\vec L$ changes: it is carried around a cone. A vector fixed in a turning body changes at the rate $\vec\omega\times\vec L$, so the axle must supply

$$
\vec\tau = \vec\omega\times\vec L = (0,0,1)\times(-2,0,2) = (0,-2,0)\unit{N\,m} .
$$

The same follows from forces. Each mass needs a centripetal force of $m\omega^2\cdot1\unit{m} = 1\unit{N}$ towards the axis, one at $z = +1\unit{m}$ and the other at $z = -1\unit{m}$. This pair of opposite forces is a couple of $2\unit{N\,m}$. The torque turns with the body, so the bearings feel it as vibration.

![A dumbbell in the $xz$ plane turning about the vertical axis, at one instant and half a turn later. The angular momentum $L$ is perpendicular to the rod, not along the angular velocity $\omega$, and is carried around a cone (dashed circle). The torque needed points out of the page in the first drawing and into it in the second: it turns with the body.](../../../figures/mechanics/rigid-body/dumbbell-angular-momentum.svg)

**The special axes.** Along the rod, $\vec\omega\propto(1,0,1)$ gives $I\vec\omega = 0$: point masses on the axis have no moment. Along $(1,0,-1)$ and along $y$ the result is $4\vec\omega$. The principal moments are $0, 4, 4\unit{kg\,m^2}$, and their sum equals the sum of the diagonal entries, $2 + 4 + 2 = 8$, as it must for any choice of axes.

## Changing the reference point

The tensor depends on the point $O$ as well as on the axes. If $I^\text{cm}$ is the tensor about the centre of mass and $\vec d$ is the vector between the centre of mass and $O$, then with parallel axes

$$
I_{jk} = I^\text{cm}_{jk} + M\left(d^2\delta_{jk} - d_jd_k\right) .
$$

To prove it, put $\vec r = \vec d + \vec r\,'$, with $\vec d$ now pointing from $O$ to the centre of mass, in the definition. Terms linear in $\vec r\,'$ vanish because $\sum m\,\vec r\,' = 0$. The diagonal entries are the [parallel axis theorem](parallel-axis-theorem.md).

## Common mistakes

- **Writing $\vec L = I\vec\omega$ with a single number $I$.** This is safe only along a principal axis. About a fixed axis, $L_z = I_{zz}\,\omega$ holds for the *component* along the axis.
- **Dropping the minus sign of the products of inertia.** Some books define them without it; the matrix always contains it.
- **Treating the matrix as constant in fixed axes.** In axes at rest its entries change as the body turns. They are constant only in axes attached to the body, which is why [Euler's equations](eulers-equations.md) are written there.
- **Using any moving point as $O$.** The simple law $\dd\vec L/\dd t = \vec\tau$ needs a fixed point or the centre of mass.
