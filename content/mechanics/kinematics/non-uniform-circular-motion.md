---
id: mechanics/kinematics/non-uniform-circular-motion
title: "Non-uniform circular motion"
summary: "Circular motion with changing speed: angular acceleration and tangential acceleration."
prerequisites: [mechanics/kinematics/uniform-circular-motion]
tags: [kinematics, circular-motion]
references:
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Section \"Nonuniform Circular Motion\": radial component v^2/r and tangential component dv/dt."
aliases: [moto circolare non uniforme, moto circolare vario]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
When a particle moves on a circle with changing speed, its acceleration has, besides the centripetal part, a **tangential** part along the circle.

## Angular acceleration

The angular velocity $\omega = \dd\theta/\dd t$ now depends on time. Its rate of change is the **angular acceleration**

$$
\alpha = \frac{\dd\omega}{\dd t} = \frac{\dd^2\theta}{\dd t^2}
$$

measured in $\mathrm{rad/s^2}$. The speed is $v = \omega r$ and its rate of change is $\dd v/\dd t = \alpha r$.

## Acceleration components

From [kinematics in polar coordinates](kinematics-in-polar-coordinates.md) with $r$ constant:

$$
\vec a = -\omega^2 r\,\vers{r} + \alpha r\,\vers{\theta}
$$

- **radial** (centripetal) component: $a_r = \omega^2 r = v^2/r$, towards the centre;
- **tangential** component: $a_t = \alpha r = \dd v/\dd t$.

The magnitude is $a = r\sqrt{\omega^4 + \alpha^2}$. The acceleration points ahead of the centre when the particle speeds up and behind it when it slows down.

![Circular motion with changing speed: the acceleration has an inward part $v^2/r$ and a tangential part $\dd v/\dd t$; it leans forward when the particle speeds up and backward when it slows down.](../../../figures/mechanics/kinematics/nonuniform-circular-motion.svg)

## Constant angular acceleration

If $\alpha$ is constant, the angle obeys the same equations as position in [uniformly accelerated motion](uniformly-accelerated-motion.md):

$$
\omega = \omega_0 + \alpha t, \qquad \theta = \theta_0 + \omega_0 t + \tfrac12\alpha t^2, \qquad \omega^2 = \omega_0^2 + 2\alpha(\theta - \theta_0)
$$

**Example.** A wheel of radius $0.30\unit{m}$ spins up from rest with $\alpha = 4.0\unit{rad/s^2}$. After $2.0\unit{s}$: $\omega = 8.0\unit{rad/s}$, $\theta = 8.0\unit{rad}$ (about 1.3 turns). A point on the rim has $a_t = 1.2\unit{m/s^2}$ and $a_r = 64\cdot0.30 = 19.2\unit{m/s^2}$: the radial part already dominates.

## Vertical circle

A body swinging on a vertical circle (a pendulum, a roller-coaster loop) is in non-uniform circular motion: gravity has a tangential component that changes the speed, and the speed in turn sets the required centripetal acceleration at each point. Its analysis combines these kinematics with [energy conservation](../work-and-energy/conservation-of-mechanical-energy.md).
