---
id: mechanics/kinematics/centrifugal-force
title: "Centrifugal force"
summary: "The fictitious force in a rotating frame directed away from the axis, and its effect on apparent gravity."
prerequisites: [mechanics/kinematics/fictitious-forces, mechanics/kinematics/rotating-reference-frames]
tags: [dynamics, reference-frames, rotation]
aliases: [forza centrifuga]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
In a frame rotating with angular velocity $\vec\omega$, a body appears to be pushed away from the axis of rotation. This apparent push is the **centrifugal force**, one of the [fictitious forces](fictitious-forces.md).

## Expression

From the acceleration in [rotating reference frames](rotating-reference-frames.md), Newton's law written in the rotating frame contains the term

$$
\vec F_\text{cf} = -m\,\vec\omega\times(\vec\omega\times\vec r) = m\omega^2\vec R
$$

where $\vec R$ is the vector from the rotation axis to the body, perpendicular to the axis. It is directed away from the axis and has magnitude $m\omega^2 R$.

It does not depend on the velocity of the body relative to the rotating frame, and it is present even for a body at rest in that frame.

## Potential energy

The centrifugal force is conservative in the rotating frame. It derives from the potential energy

$$
U_\text{cf} = -\tfrac12 m\omega^2 R^2
$$

since $-\dd U_\text{cf}/\dd R = m\omega^2 R$. This is useful for equilibrium problems in rotating systems.

## Apparent gravity on the Earth

On the rotating Earth a body at rest feels the true gravitational force plus the centrifugal force. Their sum is the **effective gravity** $m\vec g_\text{eff}$, which is what a plumb line and a scale measure. At latitude $\lambda$, $R = R_\oplus\cos\lambda$ and the centrifugal acceleration is $\omega^2 R_\oplus\cos\lambda$:

- at the equator, $\omega^2 R_\oplus \approx (7.29\times10^{-5})^2\cdot6.38\times10^6 \approx 0.034\unit{m/s^2}$, which reduces $g$ by about $0.3\,\%$;
- at the poles it vanishes;
- at intermediate latitudes the plumb line is tilted by up to about $0.1^\circ$ (at $45^\circ$), so it does not point exactly at the Earth's centre.

Over geological time the same effect has flattened the Earth at the poles.

## Rotating bucket

The free surface of water in a bucket rotating at constant $\omega$ is an equipotential surface of gravity plus centrifugal potential, $g z - \frac12\omega^2 R^2 = \text{const}$, i.e. a paraboloid

$$
z(R) = z_0 + \frac{\omega^2 R^2}{2g}
$$

## Centrifugal versus centripetal

In an inertial frame there is no centrifugal force: a body moving in a circle needs a real net force towards the centre (centripetal force) to keep turning. A passenger in a turning car is pushed by the door towards the centre; in the car's frame the same situation is described as the passenger pushed outwards by the centrifugal force and held by the door. Both descriptions give the same physics.
