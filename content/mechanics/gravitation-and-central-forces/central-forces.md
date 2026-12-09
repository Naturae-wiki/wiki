---
id: mechanics/gravitation-and-central-forces/central-forces
title: "Central forces"
summary: "Forces directed along the line to a fixed centre: conservation of angular momentum and planar motion."
prerequisites: [mechanics/angular-momentum/conservation-of-angular-momentum]
tags: [dynamics, central-forces, angular-momentum]
references:
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 4, section \"Application to planetary motion\"."
aliases: [forze centrali]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A **central force** is directed along the line joining a body to a fixed centre and depends only on the distance from it:

$$
\vec F = f(r)\,\vers{r}
$$

Gravity from a fixed star, the Coulomb force from a fixed nucleus and the force of an ideal spring attached to a fixed point are central forces.

## Two conservation laws

**Angular momentum.** The torque about the centre is $\vec r\times f(r)\vers{r} = \vec 0$, so the [angular momentum](../angular-momentum/conservation-of-angular-momentum.md) $\vec L = m\vec r\times\vec v$ is conserved. Consequences:

- The motion lies in the fixed plane through the centre perpendicular to $\vec L$.
- In [polar coordinates](../kinematics/kinematics-in-polar-coordinates.md) in that plane, $L = mr^2\dot\theta$ is constant, and the areal velocity $\frac12 r^2\dot\theta = L/(2m)$ is constant: Kepler's second law, for **any** central force.

**Energy.** A force of the form $f(r)\vers{r}$ is [conservative](../work-and-energy/conservative-forces.md), with potential energy $U(r) = -\int f(r)\,\dd r$. So

$$
E = \tfrac12 m\left(\dot r^2 + r^2\dot\theta^2\right) + U(r) = \tfrac12 m\dot r^2 + \frac{L^2}{2mr^2} + U(r)
$$

is conserved.

## Reduction to one dimension

The last expression depends only on $r$ and $\dot r$: the radial motion is a one-dimensional problem with the [effective potential](effective-potential.md) $U_\text{eff} = U(r) + L^2/(2mr^2)$. The angle then follows from $\dot\theta = L/(mr^2)$. The shape of the path is found from the [orbit equation](orbit-equation.md).

## Two bodies

Two bodies interacting through a force along the line joining them reduce, after separating the center-of-mass motion, to a single body of [reduced mass](reduced-mass.md) moving in a central force ([two-body problem](two-body-problem.md)).

## Closed orbits

For most central forces, bound orbits do not close: the point of closest approach precesses. Bertrand's theorem states that the only power-law forces for which **all** bound orbits close are the inverse-square law ($f \propto -1/r^2$, ellipses with the centre at a focus) and Hooke's law ($f \propto -r$, ellipses centred on the origin). The slow precession of Mercury's orbit, partly unexplained by Newtonian perturbations, was one of the first confirmations of general relativity.
