---
id: mechanics/kinematics/non-inertial-frames
title: Non-inertial frames
summary: Frames that accelerate or rotate relative to an inertial frame; the acceleration of a particle measured in them differs from the inertial one by extra terms, derived here.
prerequisites: [mechanics/kinematics/relative-motion, mechanics/kinematics/angular-velocity-vector]
tags: [kinematics, frames, rotation]
aliases: [sistemi di riferimento non inerziali]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

An inertial frame is one in which a free particle moves with constant velocity. A frame $S'$ that accelerates or rotates with respect to an inertial frame $S$ is **non-inertial**: in it, free particles are seen to accelerate. To describe motion in such frames we need the relation between the accelerations measured in $S$ and in $S'$.

## Linearly accelerating frame

Suppose $S'$ keeps its axes parallel to those of $S$ but its origin has acceleration $\vec A$ relative to $S$. From [relative motion](relative-motion.md), $\vec a = \vec A + \vec a'$, where $\vec a$ is the particle's acceleration in $S$ and $\vec a'$ in $S'$. Since $S$ is inertial, $m\vec a = \vec F$ is the sum of the real forces, so in $S'$

$$
m\vec a' = \vec F - m\vec A
$$

The extra term $-m\vec A$ is an apparent force, discussed in [fictitious forces](fictitious-forces.md).

**Example.** A $70\unit{kg}$ person stands on a scale in a lift accelerating upwards at $A = 2\unit{m/s^2}$. In the lift frame the person is at rest, $a' = 0$, so $N - mg - mA = 0$ and the scale reads $N = m(g+A) = 70\cdot 11.81 \approx 827\unit{N}$, against $687\unit{N}$ at rest. In free fall, $A = -g$ and $N = 0$: weightlessness.

## Rotating frame

Let $S'$ rotate with angular velocity $\vec\Omega$ about an axis through the common origin. For any vector $\vec Q$, its rates of change in the inertial and rotating frames are related by

$$
\left(\frac{\dd \vec Q}{\dd t}\right)_S = \left(\frac{\dd \vec Q}{\dd t}\right)_{S'} + \vec\Omega \times \vec Q
$$

because the axes of $S'$ turn at rate $\vec\Omega$. Applying it to $\vec r$ gives $\vec v = \vec v' + \vec\Omega\times\vec r$, and applying it again to $\vec v$ (with $\vec\Omega$ constant):

$$
\vec a = \vec a' + 2\,\vec\Omega\times\vec v' + \vec\Omega\times(\vec\Omega\times\vec r)
$$

Here $\vec r$, $\vec v'$, $\vec a'$ are position, velocity and acceleration measured in $S'$. The term $2\vec\Omega\times\vec v'$ is the Coriolis acceleration and $\vec\Omega\times(\vec\Omega\times\vec r)$ is the centripetal acceleration; both vanish if $\Omega = 0$. If $\vec\Omega$ also changes with time, there is an additional term $\dot{\vec\Omega}\times\vec r$.

## General case

For a frame whose origin accelerates with $\vec A$ and whose axes rotate with $\vec\Omega$,

$$
\vec a = \vec a' + \vec A + 2\,\vec\Omega\times\vec v' + \vec\Omega\times(\vec\Omega\times\vec r') + \dot{\vec\Omega}\times\vec r'
$$

Dimensional check: every term has dimension $[L][T]^{-2}$, since $\Omega$ has $[T]^{-1}$. A quick test of whether a frame is inertial is to release a body with no forces acting and watch whether it accelerates.
