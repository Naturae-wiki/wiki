---
id: mechanics/kinematics/rotating-reference-frames
title: "Rotating reference frames"
summary: "Time derivatives of vectors in a rotating frame and the general law of transformation of acceleration."
prerequisites: [mechanics/kinematics/non-inertial-frames]
tags: [kinematics, reference-frames, rotation]
aliases: [sistemi di riferimento rotanti]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Many measurements are made in rotating frames, the Earth's surface first of all. To apply Newton's laws there, we need the rule that relates time derivatives measured in a rotating frame to those measured in an inertial one.

## Derivative of a vector in a rotating frame

Let the frame $S'$ rotate with angular velocity $\vec\omega$ relative to the inertial frame $S$, with a common origin. Write a vector in terms of the unit vectors of $S'$:

$$
\vec A = A'_x\,\uI' + A'_y\,\uJ' + A'_z\,\uK'
$$

An observer in $S'$ sees the unit vectors as fixed and measures only the change of the components; call this $(\dd\vec A/\dd t)_\text{rot}$. In $S$ the unit vectors also turn, with $\dd\uI'/\dd t = \vec\omega\times\uI'$ and so on (see [angular velocity vector](angular-velocity-vector.md)). Hence

$$
\left(\frac{\dd\vec A}{\dd t}\right)_\text{in} = \left(\frac{\dd\vec A}{\dd t}\right)_\text{rot} + \vec\omega\times\vec A
$$

This operator identity holds for any vector.

## Velocity

Applied to the position vector,

$$
\vec v_\text{in} = \vec v_\text{rot} + \vec\omega\times\vec r
$$

The inertial velocity is the velocity relative to the rotating frame plus the velocity of the point of the frame where the particle is.

## Acceleration

Applying the rule again to $\vec v_\text{in}$ and taking $\vec\omega$ constant:

$$
\vec a_\text{in} = \vec a_\text{rot} + 2\,\vec\omega\times\vec v_\text{rot} + \vec\omega\times(\vec\omega\times\vec r)
$$

If $\vec\omega$ changes in time there is an extra term $\dot{\vec\omega}\times\vec r$ (the Euler term); if the origin of $S'$ accelerates with $\vec A_0$ there is also $\vec A_0$.

**Derivation of the factor 2.** $\vec a_\text{in} = (\dd\vec v_\text{in}/\dd t)_\text{rot} + \vec\omega\times\vec v_\text{in}$. The first term is $\vec a_\text{rot} + \vec\omega\times\vec v_\text{rot}$; the second is $\vec\omega\times\vec v_\text{rot} + \vec\omega\times(\vec\omega\times\vec r)$. The term $\vec\omega\times\vec v_\text{rot}$ appears twice.

## Interpretation

- $\vec\omega\times(\vec\omega\times\vec r) = -\omega^2\vec R$, with $\vec R$ the perpendicular distance vector from the axis, is the **centripetal** acceleration of the point of the frame.
- $2\,\vec\omega\times\vec v_\text{rot}$ is the **Coriolis** acceleration; it exists only for particles moving relative to the rotating frame.

Moving these terms to the force side of Newton's law gives the [centrifugal](centrifugal-force.md) and [Coriolis](coriolis-force.md) forces.

**Check.** A particle at rest in $S$ seen from $S'$: $\vec v_\text{rot} = -\vec\omega\times\vec r$, and it moves on a circle backwards in the rotating frame. Substituting in the acceleration formula with $\vec a_\text{in} = 0$ gives $\vec a_\text{rot} = -\omega^2\vec R$ (for $\vec r$ perpendicular to $\vec\omega$): exactly the centripetal acceleration that circular motion at angular velocity $\omega$ in $S'$ requires.
