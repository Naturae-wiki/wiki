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
A door on its hinges, a wheel on a fixed axle, a pulley, the rotor of a motor: all these bodies can move in only one way. They have one degree of freedom, the angle turned, and so one equation of motion is enough. That equation has the same form as Newton's second law for motion along a line, with torque in place of force, angular acceleration in place of acceleration, and the moment of inertia in place of mass. The picture to keep in mind is a heavy merry-go-round. To set it spinning you push at the rim, along the rim, and it responds slowly if its mass is large or far from the axle.

## Angular kinematics

Let the axis, fixed in an inertial frame, be the $z$ axis, and let $\theta(t)$ be the angle turned, in radians, positive counterclockwise seen from the tip of the axis. Since the body is rigid, all its points share the same angle, the same angular velocity $\omega = \dot\theta$ in $\mathrm{rad/s}$ and the same angular acceleration $\alpha = \ddot\theta$ in $\mathrm{rad/s^2}$. What differs from point to point is the distance $R$ from the axis. A point at distance $R$ has speed $|\omega|R$, tangential acceleration $\alpha R$ and centripetal acceleration $\omega^2R$ ([non-uniform circular motion](../kinematics/non-uniform-circular-motion.md)).

If $\alpha$ is constant, integrating twice gives formulas identical to those of [uniformly accelerated motion](../kinematics/uniformly-accelerated-motion.md):

$$
\omega = \omega_0 + \alpha t, \qquad \theta = \theta_0 + \omega_0t + \tfrac12\alpha t^2, \qquad \omega^2 = \omega_0^2 + 2\alpha(\theta - \theta_0) .
$$

## Angular momentum about the axis

Particle $i$, of mass $m_i$, is at $(x_i, y_i, z_i)$ and moves with velocity $\vec\omega\times\vec r_i = (-\omega y_i,\ \omega x_i,\ 0)$. The $z$ component of its [angular momentum](../angular-momentum/angular-momentum.md) is

$$
m_i\,(x_iv_{iy} - y_iv_{ix}) = m_i\,(x_i^2 + y_i^2)\,\omega = m_iR_i^2\,\omega ,
$$

where $R_i$ is the distance from the axis; the height $z_i$ has dropped out. Adding up all the particles,

$$
L_z = I\omega, \qquad I = \sum_i m_iR_i^2 .
$$

The constant $I$, in $\mathrm{kg\,m^2}$, is the [moment of inertia](moment-of-inertia.md) of the body about this axis.

## Equation of motion

For a system of particles the internal torques cancel in pairs, and the total angular momentum changes only through the external [torques](../angular-momentum/torque.md) ([angular momentum of a system](../angular-momentum/angular-momentum-of-a-system.md)). Take the component along the axis: $\dd L_z/\dd t = \tau_z$. For a rigid body turning about a fixed axis the distances $R_i$ do not change, so $I$ is constant and

$$
\tau_z = \frac{\dd(I\omega)}{\dd t} = I\alpha ,
$$

where $\tau_z$ is the sum of the external torques about the axis, in $\mathrm{N\,m}$. The bearings exert forces that hold the axis in place. In an ideal bearing these forces act on the axis itself or point straight at it, and so have no torque about it: this is why the axis is the right place to take torques. A real bearing adds a small friction torque, to be counted in $\tau_z$.

The dimensions agree: $[M][L]^2\cdot[T]^{-2}$ on the right, a force times a length on the left. The analogy with motion along a line can be read off term by term.

| Translation | Rotation about a fixed axis |
|---|---|
| $x$, $v$, $a$ | $\theta$, $\omega$, $\alpha$ |
| $m$ | $I$ |
| $F = ma$ | $\tau = I\alpha$ |
| $p = mv$ | $L = I\omega$ |
| $K = \frac12 mv^2$ | $K = \frac12 I\omega^2$ |
| $P = Fv$ | $P = \tau\omega$ |

The last two rows are derived in [rotational kinetic energy](rotational-kinetic-energy.md).

## Worked example: a massive pulley

A block of mass $m$ hangs from a light rope wound on a pulley of radius $R$ and moment of inertia $I$, which turns without friction. Call $T$ the tension of the rope, and take the block's acceleration $a$ positive downwards and $\alpha$ positive in the sense of unwinding.

- Block: $mg - T = ma$.
- Pulley: the rope pulls at the rim with lever arm $R$, so $TR = I\alpha$. The weight of the pulley and the force of the axle act at the axis and have no torque.
- The rope does not slip: $a = \alpha R$.

From the last two equations $T = Ia/R^2$. Substituting in the first, $mg = (m + I/R^2)\,a$, so

$$
a = \frac{g}{1 + I/(mR^2)}, \qquad T = \frac{mg}{1 + mR^2/I} .
$$

The pulley behaves as if an extra mass $I/R^2$ had to be accelerated along with the block. For a uniform disc of mass $M$, $I = \frac12MR^2$ and $a = g/(1 + M/(2m))$, whatever the radius.

Now some numbers: $M = 2.0\unit{kg}$, $R = 0.10\unit{m}$, $m = 0.50\unit{kg}$, so $I = 0.010\unit{kg\,m^2}$ and $M/(2m) = 2$. Then $a = g/3 = 3.27\unit{m/s^2}$, $\alpha = a/R = 32.7\unit{rad/s^2}$ and $T = 3.27\unit{N}$, two thirds of the block's weight of $4.905\unit{N}$. After $1.0\unit{s}$ from rest the pulley spins at $32.7\unit{rad/s}$ and has turned $16.35\unit{rad}$, or $2.6$ turns, while the block has come down $1.635\unit{m}$. The axle carries $Mg + T = 22.9\unit{N}$, less than the $24.5\unit{N}$ it would carry if the pulley were blocked.

![Left: forces on a massive pulley and on the block hanging from it; the tension $T$ is the only force with a torque about the axle. Right: acceleration of the block and tension of the rope, for a uniform disc, against the ratio of the pulley's mass to the block's. The markers show the worked example, $M/m = 4$.](../../../figures/mechanics/rigid-body/massive-pulley.svg)

**Checks.** As the right-hand graph shows, a very light pulley ($I\to0$) gives $a\to g$ and $T\to0$: the block falls freely. A very heavy one ($I\gg mR^2$) gives $a\to0$ and $T\to mg$: the block barely moves. Energy agrees too. In that second the block loses $mgh = 8.02\unit{J}$ of potential energy, and the kinetic energies are $\frac12mv^2 = 2.67\unit{J}$ and $\frac12I\omega^2 = 5.35\unit{J}$, which add up to $8.02\unit{J}$.

## What the bearings have to do

The equation $\tau_z = I\alpha$ gives the motion but says nothing about the forces that keep the axis fixed. For a badly balanced body these can be large, for two separate reasons.

- **The center of mass is off the axis.** If it is at distance $e$, it moves on a circle and the bearings must supply $M\omega^2e$. A $10\unit{kg}$ wheel with its center of mass only $1\unit{mm}$ off the axis, at $100\unit{rad/s}$, pulls on its bearings with $100\unit{N}$, in a direction that turns with the wheel.
- **The axis is not a [principal axis](principal-axes-of-inertia.md).** Then $\vec L$ is not parallel to $\vec\omega$ and turns with the body. A changing $\vec L$ needs a torque, perpendicular to the axis, even at constant $\omega$.

Both make a car wheel vibrate, and the small weights clipped to its rim correct both.

## Common mistakes

- **Setting $T = mg$.** The tension equals the block's weight only if the block does not accelerate. When a massive pulley speeds up, the tensions on the two sides of a rope passing over it also differ, unlike the ideal pulley of [connected bodies](../newtonian-dynamics/connected-bodies.md).
- **Using degrees or revolutions per minute** in $v = \omega R$ or $\tau = I\alpha$. These need radians: $1\unit{rpm} = 2\pi/60\unit{rad/s}$.
- **Mixing axes.** $I$ and $\tau_z$ must refer to the same axis.
- **Using $\tau = I\alpha$ when $I$ changes.** For a skater pulling in the arms the correct law is $\tau_z = \dd(I\omega)/\dd t$ ([conservation of angular momentum](../angular-momentum/conservation-of-angular-momentum.md)).

## Connections

This page combines [rigid-body kinematics](rigid-body-kinematics.md) with the [angular momentum theorem](../angular-momentum/angular-momentum-theorem.md). The [physical pendulum](../oscillations/physical-pendulum.md) and the [torsion pendulum](../oscillations/torsion-pendulum.md) are direct applications. When the axis itself is free to turn, one equation is no longer enough, and [Euler's equations](eulers-equations.md) take over.
