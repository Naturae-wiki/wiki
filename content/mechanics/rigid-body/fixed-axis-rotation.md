---
id: mechanics/rigid-body/fixed-axis-rotation
title: "Rotation about a fixed axis"
summary: "The equation tau = I alpha for rotation about a fixed axis, with angular kinematics."
prerequisites: [mechanics/rigid-body/rigid-body-kinematics, mechanics/angular-momentum/angular-momentum-theorem]
tags: [rigid-body, rotation, dynamics]
references:
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Section \"Dynamics\" (rigid-body rotation): L = I omega and torque."
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 6.3 \"Rotational Motion\"."
aliases: [rotazione attorno a un asse fisso, corpo rigido con asse fisso]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
The simplest motion of a rigid body is rotation about an axis fixed in an inertial frame: a door, a wheel on a fixed axle, a pulley. Its dynamics is the rotational analogue of one-dimensional motion under Newton's second law.

## Angular kinematics

All points share the same rotation angle $\theta(t)$, angular velocity $\omega = \dot\theta$ and angular acceleration $\alpha = \ddot\theta$. A point at distance $R$ from the axis has speed $v = \omega R$, tangential acceleration $\alpha R$ and centripetal acceleration $\omega^2R$ ([non-uniform circular motion](../kinematics/non-uniform-circular-motion.md)).

## Angular momentum about the axis

Each particle moves on a circle of radius $R_i$ about the axis, so its angular momentum about the axis is $m_iR_i^2\omega$. Adding up,

$$
L_z = I\omega, \qquad I = \sum_i m_iR_i^2
$$

where $I$ is the [moment of inertia](moment-of-inertia.md) about the axis.

## Equation of motion

From the [angular momentum theorem for systems](../angular-momentum/angular-momentum-of-a-system.md), projected on the axis, with $I$ constant:

$$
\tau_z = I\alpha
$$

where $\tau_z$ is the sum of the external [torques](../angular-momentum/torque.md) about the axis. The forces exerted by the bearings act on the axis and have no torque about it.

| Translation | Rotation about a fixed axis |
|---|---|
| $x$, $v$, $a$ | $\theta$, $\omega$, $\alpha$ |
| $m$ | $I$ |
| $F = ma$ | $\tau = I\alpha$ |
| $p = mv$ | $L = I\omega$ |
| $K = \frac12 mv^2$ | $K = \frac12 I\omega^2$ |
| $P = Fv$ | $P = \tau\omega$ |

## Example: a massive pulley

A mass $m$ hangs from a rope wound around a pulley of radius $R$ and moment of inertia $I$, free to turn without friction. For the mass, $mg - T = ma$; for the pulley, $TR = I\alpha$; the rope does not slip, so $a = \alpha R$. Solving,

$$
a = \frac{g}{1 + I/(mR^2)}, \qquad T = \frac{mg}{1 + mR^2/I}
$$

For a uniform disc, $I = \frac12 MR^2$, $a = g/(1 + M/(2m))$. With $I \to 0$ the mass falls freely.

**Check.** If the pulley is very heavy ($I \gg mR^2$), $a \to 0$ and $T \to mg$.

## Energy

The kinetic energy of the rotating body is $\frac12 I\omega^2$ ([rotational kinetic energy](rotational-kinetic-energy.md)), and the work done by a torque turning the body by $\dd\theta$ is $\tau\,\dd\theta$.

## When the axis is not a symmetry axis

If the axis is not a principal axis of the body, $\vec L$ is not parallel to $\vec\omega$ and rotates with the body: the bearings must then exert a torque, causing vibrations in an unbalanced wheel. This is why car wheels are balanced ([principal axes of inertia](principal-axes-of-inertia.md)).
