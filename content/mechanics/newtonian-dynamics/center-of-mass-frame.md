---
id: mechanics/newtonian-dynamics/center-of-mass-frame
title: "Center-of-mass frame"
summary: "The frame in which total momentum is zero, and why it simplifies collisions and two-body problems."
prerequisites: [mechanics/newtonian-dynamics/center-of-mass, mechanics/kinematics/galilean-transformations]
tags: [dynamics, momentum, reference-frames]
references:
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Section \"The center of mass frame of reference\": collisions and the slingshot effect."
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 3, section \"The center of mass frame of reference\"."
aliases: [sistema del centro di massa, sistema di riferimento del centro di massa]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
The **center-of-mass frame** (CM frame) is the frame of reference that moves with the [center of mass](center-of-mass.md) of a system. In it the total momentum is zero, which makes collisions and two-body problems much simpler.

## Definition

If the center of mass moves with velocity $\vec v_\text{cm} = \vec P/M$, the velocities in the CM frame are, by a [Galilean transformation](../kinematics/galilean-transformations.md),

$$
\vec v_i^{\,*} = \vec v_i - \vec v_\text{cm}
$$

and the total momentum there is $\sum m_i\vec v_i^{\,*} = \vec P - M\vec v_\text{cm} = \vec 0$. For an isolated system the CM frame is inertial.

## Two bodies

For two bodies the CM-frame momenta are equal and opposite:

$$
\vec p_1^{\,*} = -\vec p_2^{\,*} = \mu\,(\vec v_1 - \vec v_2), \qquad \mu = \frac{m_1m_2}{m_1 + m_2}
$$

where $\mu$ is the [reduced mass](../gravitation-and-central-forces/reduced-mass.md). In the CM frame the bodies approach each other along a line and, after a collision, move apart back to back.

## Kinetic energy

The kinetic energy in any frame splits into the energy of the center of mass and the energy in the CM frame (the first of [Koenig's theorems](../angular-momentum/koenigs-theorems.md)):

$$
K = \tfrac12 M v_\text{cm}^2 + K^*, \qquad K^* = \sum_i \tfrac12 m_i v_i^{*2}
$$

Since $\vec P$ is conserved in an isolated system, $\frac12 Mv_\text{cm}^2$ cannot change. Only $K^*$ is available to be converted into other forms, for example in an [inelastic collision](inelastic-collisions.md). For two bodies, $K^* = \frac12\mu v_\text{rel}^2$.

## Elastic collisions in the CM frame

In a one-dimensional [elastic collision](elastic-collisions.md), both momentum ($= 0$) and $K^*$ are conserved, so each body simply reverses its CM velocity: $\vec v_i^{\,*\prime} = -\vec v_i^{\,*}$. Transforming back gives the laboratory result without solving a quadratic equation:

$$
v_i' = 2v_\text{cm} - v_i
$$

## Gravitational slingshot

A probe passing behind a planet is, in the planet's frame (essentially the CM frame), deflected without change of speed. In the Sun's frame the planet's velocity is added before and after, and the probe can gain up to twice the planet's orbital speed. Voyager and Cassini used this effect to reach the outer planets.

## In particle physics

The energy available to create new particles in a collision is the CM energy. A beam hitting a fixed target wastes most of its energy in moving the center of mass, which is why colliders with two opposing beams, whose laboratory frame is the CM frame, reach much higher useful energies.
