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
Throw an irregular stone with a spin and it usually wobbles. Yet every body, however irregular, has three special directions, at right angles to one another, about which it can turn without wobbling. These are its **principal axes of inertia**. About them, angular momentum and angular velocity are parallel. In general they are not, and the difference is what shakes a badly balanced wheel. For a box the three directions are those of the edges; for a wheel they are the axle and any two perpendicular diameters. This page shows why the axes always exist, how to find them, and what goes wrong when a body turns about any other axis.

## Definition

Choose a point $O$ of the body, fixed in space or coinciding with the center of mass. For an angular velocity $\vec\omega$ about $O$ the angular momentum is

$$
\vec L = \mathsf I\,\vec\omega, \qquad I_{ij} = \int\left(r^2\delta_{ij} - x_ix_j\right)\dd m ,
$$

where $\mathsf I$ is the [inertia tensor](inertia-tensor.md), in $\mathrm{kg\,m^2}$, and $x_i$ are the coordinates of the mass element at distance $r$ from $O$. A **principal axis** at $O$ is a line through $O$ along a unit vector $\vers e$ such that

$$
\mathsf I\,\vers e = I_e\,\vers e .
$$

A rotation about $\vers e$ then has $\vec L = I_e\,\vec\omega$. In the language of linear algebra, $\vers e$ is an eigenvector of $\mathsf I$. The eigenvalue $I_e$, a **principal moment of inertia**, is the ordinary moment of inertia about that axis.

## Why there are always three

The matrix $\mathsf I$ is real and symmetric. The [spectral theorem](../../algebra/linear-algebra/spectral-theorem.md) says that every such matrix has real eigenvalues, here $I_1, I_2, I_3$, and an orthonormal basis of eigenvectors. In axes along that basis,

$$
\mathsf I = \begin{pmatrix} I_1 & 0 & 0 \\ 0 & I_2 & 0 \\ 0 & 0 & I_3 \end{pmatrix}, \qquad \vec L = (I_1\omega_1,\ I_2\omega_2,\ I_3\omega_3), \qquad K = \tfrac12\left(I_1\omega_1^2 + I_2\omega_2^2 + I_3\omega_3^2\right) ,
$$

with $K$ the kinetic energy of the rotation. The moment about any axis whose direction makes angles with cosines $n_1, n_2, n_3$ with the principal axes is

$$
I_n = I_1n_1^2 + I_2n_2^2 + I_3n_3^2, \qquad n_1^2 + n_2^2 + n_3^2 = 1 ,
$$

a weighted average of the three. So the largest and the smallest moment of inertia among all axes through $O$ are themselves principal moments.

The moments cannot be chosen freely. In principal axes $I_1 + I_2 = \int(x_1^2 + x_2^2 + 2x_3^2)\,\dd m \ge \int(x_1^2 + x_2^2)\,\dd m = I_3$. Each principal moment is at most the sum of the other two, with equality for a flat body ([perpendicular axis theorem](perpendicular-axis-theorem.md)).

## Finding them by symmetry

Often no calculation is needed.

- **Mirror plane.** An axis perpendicular to a plane of symmetry, at a point $O$ of the plane, is principal. Take the plane as $z = 0$. For each element at $(x, y, z)$ there is an equal one at $(x, y, -z)$. In $I_{xz} = -\int xz\,\dd m$ and $I_{yz} = -\int yz\,\dd m$ their contributions cancel, so $\mathsf I$ sends the $z$ direction into itself.
- **Rotation axis.** An axis of rotational symmetry is principal. The vector $\mathsf I\,\vers e$ must be unchanged by the symmetry rotation, and only vectors along the axis are.
- **Three-fold symmetry or higher.** If turning the body by $360^\circ/n$ with $n\ge3$ leaves it the same, the two moments perpendicular to the axis are equal. The body is a [symmetric top](symmetric-top.md), and every direction in the perpendicular plane is principal. This holds for a propeller with three blades and for a square prism, not only for round bodies.
- **Cube and sphere.** A cube has several such axes in different directions. All three moments about its centre are equal, and every axis through the centre is principal.

For a uniform box with sides $a, b, c$ and mass $M$, the principal axes through the centre are parallel to the edges, with $I_1 = \frac1{12}M(b^2 + c^2)$ about the direction of $a$, and similarly for the others.

## Worked example: a plate at its corner

Take a thin uniform plate of mass $M = 1.2\unit{kg}$ with sides $a = 0.40\unit{m}$ along $x$ and $b = 0.20\unit{m}$ along $y$, and put $O$ at a corner. No symmetry helps with the in-plane axes. The entries are

$$
I_{xx} = \tfrac13Mb^2 = 0.016, \qquad I_{yy} = \tfrac13Ma^2 = 0.064, \qquad I_{xy} = -\int xy\,\dd m = -\tfrac14Mab = -0.024 ,
$$

all in $\mathrm{kg\,m^2}$. The normal to the plate is principal, because the plate's own plane is a mirror plane, with moment $0.016 + 0.064 = 0.080$. For an axis in the plane at angle $\theta$ from the long side,

$$
I(\theta) = I_{xx}\cos^2\theta + I_{yy}\sin^2\theta + 2I_{xy}\sin\theta\cos\theta .
$$

The principal axes are at the extremes. Setting $\dd I/\dd\theta = (I_{yy} - I_{xx})\sin2\theta + 2I_{xy}\cos2\theta$ to zero,

$$
\tan2\theta = \frac{-2I_{xy}}{I_{yy} - I_{xx}} = \frac{0.048}{0.048} = 1 ,
$$

so $\theta = 22.5^\circ$ or $112.5^\circ$. The eigenvalues follow from the $2\times2$ block:

$$
I_\pm = \frac{I_{xx} + I_{yy}}2 \pm\sqrt{\left(\frac{I_{yy} - I_{xx}}2\right)^2 + I_{xy}^2} = 0.040\pm0.0339 ,
$$

that is, $0.0061$ and $0.0739\unit{kg\,m^2}$. Their sum is $0.080$, as it must be for a flat body.

![Left: a uniform 0.40 m by 0.20 m plate and its principal axes at the lower left corner. Axis 1 is at 22.5° from the long side, below the diagonal, which is at 26.6°. Right: moment of inertia about an in-plane axis through the corner, against its angle. The minimum and the maximum are the principal moments, and their axes are at right angles.](../../../figures/mechanics/rigid-body/plate-principal-axes.svg)

Note that axis 1 is *not* the diagonal, which is at $26.6^\circ$ and has the slightly larger moment $0.0064\unit{kg\,m^2}$. The guess that a principal axis at the corner should run through the center of mass is wrong here.

## Why they matter: balancing

If a body turns steadily about a principal axis, $\vec L = I_e\vec\omega$ is constant and no torque is needed. About any other axis fixed in the body, $\vec L$ is swept around with the body, and the bearings must supply $\vec\tau = \dd\vec L/\dd t = \vec\omega\times\vec L$.

Take a uniform disc whose axle passes through its center but is tilted by an angle $\beta$ from its symmetry axis. Along the symmetry axis 3 and the diameter 1, $\vec\omega = (\omega\sin\beta, 0, \omega\cos\beta)$ and $\vec L = (I_1\omega\sin\beta, 0, I_3\omega\cos\beta)$. The cross product has only a component along axis 2, of size

$$
\tau = (I_3 - I_1)\,\omega^2\sin\beta\cos\beta .
$$

For a disc of $8.0\unit{kg}$ and radius $0.30\unit{m}$, $I_3 - I_1 = \frac14MR^2 = 0.18\unit{kg\,m^2}$. With a tilt of only $1^\circ$ and $\omega = 100\unit{rad/s}$, the torque is $31\unit{N\,m}$. Its direction turns with the disc about $16$ times per second, and it grows as the square of the speed.

Such a wheel is **dynamically unbalanced**, although its center of mass is on the axle and it stays at rest in any position. It is balanced by adding small weights that make the axle a principal axis.

**Checks.** The torque vanishes for $\beta = 0$ and $\beta = 90^\circ$, both principal axes, and for $I_1 = I_3$, when every axis is principal. Its dimensions are $[M][L]^2[T]^{-2}$, those of a torque.

## Common mistakes

- **Forgetting the point.** Principal axes belong to a body *and* a point. At its center the plate above has axes along its sides, but at the corner they are turned.
- **Thinking that they require symmetry.** Symmetry only makes them easy to find.
- **Thinking that balance at rest is enough.** It puts the center of mass on the axle, not the principal axis.
- **Taking "no torque needed" for "stable".** Free rotation about the axis with the intermediate moment is possible but unstable, as the page on the [torque-free rigid body](torque-free-rigid-body.md) shows.

The principal axes are fixed in the body, and in them the tensor is constant and diagonal. This makes them the natural frame for [Euler's equations](eulers-equations.md).
