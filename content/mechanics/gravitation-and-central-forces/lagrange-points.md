---
id: mechanics/gravitation-and-central-forces/lagrange-points
title: "Lagrange points"
summary: "The five equilibrium points of the restricted three-body problem and their stability."
prerequisites: [mechanics/gravitation-and-central-forces/three-body-problem, mechanics/kinematics/rotating-reference-frames]
tags: [gravity, three-body-problem, rotating-frames]
aliases: [punti di Lagrange, punti lagrangiani]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
In the system of two bodies orbiting each other in circles, such as the Sun and the Earth, there are five points where a third, small body can stay at rest relative to the two. These are the **Lagrange points** $L_1$ to $L_5$.

## The restricted three-body problem

Consider two masses $M_1 > M_2$ in circular orbit about their center of mass with angular velocity $\Omega$, and a third body of negligible mass. In the [rotating frame](../kinematics/rotating-reference-frames.md) in which the two masses are at rest, the third body feels gravity from both plus the [centrifugal](../kinematics/centrifugal-force.md) and [Coriolis](../kinematics/coriolis-force.md) forces. Gravity and centrifugal force derive from the effective potential

$$
\Phi(\vec r) = -\frac{GM_1}{|\vec r - \vec r_1|} - \frac{GM_2}{|\vec r - \vec r_2|} - \tfrac12\Omega^2\left(x^2 + y^2\right)
$$

Equilibrium points, where the body can stay at rest in the rotating frame, are the stationary points of $\Phi$.

## The five points

- $L_1$, $L_2$, $L_3$ lie on the line through the two masses: $L_1$ between them, $L_2$ beyond the smaller mass, $L_3$ beyond the larger one. For $M_2 \ll M_1$ the distance of $L_1$ and $L_2$ from $M_2$ is approximately the Hill radius

$$
r_\text{H} \approx a\left(\frac{M_2}{3M_1}\right)^{1/3}
$$

where $a$ is the separation. For the Sun–Earth system $r_\text{H} \approx 1.5\times10^9\unit{m}$, about four times the Earth–Moon distance.

- $L_4$ and $L_5$ form equilateral triangles with the two masses, $60^\circ$ ahead of and behind the smaller one in its orbit.

![Contours of the effective potential in the rotating frame of two masses, with the five Lagrange points.](../../../figures/mechanics/gravitation-and-central-forces/lagrange-points.svg)

## Stability

- $L_1$, $L_2$, $L_3$ are saddle points of $\Phi$: **unstable**. A spacecraft placed there needs small corrections to stay. They are still very useful: the solar observatory SOHO sits near the Sun–Earth $L_1$, and the James Webb Space Telescope orbits around $L_2$.
- $L_4$ and $L_5$ are maxima of $\Phi$, yet they are **stable** if $M_1/M_2 > 24.96$, because the Coriolis force turns a drifting body into a closed loop around the point. Jupiter's Trojan asteroids, thousands of them, gather around its $L_4$ and $L_5$.

## Exact special solutions

Lagrange found the equilateral configuration in 1772 as one of the few exact solutions of the [three-body problem](three-body-problem.md), valid for three arbitrary masses rotating rigidly.
