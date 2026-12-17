---
id: mechanics/rigid-body/torque-free-rigid-body
title: "Torque-free rigid body"
summary: "Free rotation: stability about the principal axes, Poinsot's construction and the tennis racket theorem."
prerequisites: [mechanics/rigid-body/eulers-equations]
tags: [rigid-body, rotation, stability]
aliases: [corpo rigido libero, moto alla Poinsot]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A rigid body with no external torque, such as an object tossed in the air (the torque of gravity about the center of mass is zero) or a satellite in space, conserves its angular momentum and its rotational kinetic energy. Its rotation can nevertheless be surprisingly complex.

## Conservation laws

About the center of mass, with principal moments $I_1 < I_2 < I_3$ and angular velocity components $\omega_i$ along the [principal axes](principal-axes-of-inertia.md):

$$
L^2 = I_1^2\omega_1^2 + I_2^2\omega_2^2 + I_3^2\omega_3^2 = \text{const}, \qquad 2K = I_1\omega_1^2 + I_2\omega_2^2 + I_3\omega_3^2 = \text{const}
$$

The vector $\vec L$ is fixed in space, but its components along the body axes change as the body turns. In the space of $(L_1, L_2, L_3)$ the first equation is a sphere, the second an ellipsoid: the motion follows their intersection curves.

## Stability: the intermediate axis theorem

From [Euler's equations](eulers-equations.md), rotation about a principal axis is a steady motion. Its stability depends on the axis:

- about the axis of **largest** moment $I_3$: stable;
- about the axis of **smallest** moment $I_1$: stable;
- about the **intermediate** axis $I_2$: **unstable**.

Near $I_1$ and $I_3$ the intersection curves are small loops around the axis; near $I_2$ they cross, so a small perturbation grows into a large excursion.

![Constant-$L^2$ sphere and constant-energy curves on it: small closed loops around the axes of largest and smallest moment, crossing separatrices through the intermediate axis.](../../../figures/mechanics/rigid-body/intermediate-axis.svg)

**Tennis racket theorem.** Throw a tennis racket (or a phone, or a book held shut with a rubber band) spinning about each axis. Spins about the long axis and about the axis perpendicular to the face are steady; a spin about the remaining axis (in the plane of the face, across the handle) is accompanied by a half flip of the face. Astronauts have filmed a wing nut (the Dzhanibekov effect) flipping periodically in orbit.

## Energy dissipation

With internal friction, a body conserves $L$ but loses energy. Since $K = L^2/(2I)$ for rotation about a principal axis, the state of lowest energy for given $L$ is rotation about the axis of **largest** moment. The first American satellite, Explorer 1 (1958), designed to spin about its long axis (minimum $I$), started tumbling within hours because its flexible antennas dissipated energy: the only truly stable spin of a non-rigid body is about the axis of maximum moment.

## Symmetric body: free precession

If $I_1 = I_2$, $\omega_3$ is constant and the angular velocity vector precesses around the symmetry axis at the rate $\Omega = \omega_3(I_3 - I_1)/I_1$ as seen in the body. The Earth, slightly flattened, shows this as the Chandler wobble of its rotation axis, with a period of about 433 days (longer than the rigid-body value of about 305 days because the Earth is not rigid).
