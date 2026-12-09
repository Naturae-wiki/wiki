---
id: mechanics/angular-momentum/koenigs-theorems
title: "Koenig's theorems"
summary: "Kinetic energy and angular momentum split into a center-of-mass part and a part relative to the center of mass."
prerequisites: [mechanics/angular-momentum/angular-momentum-of-a-system, mechanics/newtonian-dynamics/center-of-mass-frame, mechanics/work-and-energy/kinetic-energy]
tags: [dynamics, energy, angular-momentum, systems]
references:
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Section \"The center of mass frame of reference\"."
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 3, section \"The center of mass frame of reference\"."
aliases: [teoremi di König]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
**Koenig's theorems** split the kinetic energy and the angular momentum of a system of particles into a part due to the motion of the [center of mass](../newtonian-dynamics/center-of-mass.md) and a part due to the motion relative to it.

## Setting up

Let $\vec r_\text{cm}$, $\vec v_\text{cm}$ be the position and velocity of the center of mass of a system of total mass $M$, and write each particle's position and velocity as

$$
\vec r_i = \vec r_\text{cm} + \vec r_i^{\,*}, \qquad \vec v_i = \vec v_\text{cm} + \vec v_i^{\,*}
$$

where starred quantities are measured in the [center-of-mass frame](../newtonian-dynamics/center-of-mass-frame.md). By definition of the center of mass,

$$
\sum_i m_i\vec r_i^{\,*} = \vec 0, \qquad \sum_i m_i\vec v_i^{\,*} = \vec 0
$$

## First theorem: kinetic energy

$$
K = \sum_i\tfrac12 m_i\,|\vec v_\text{cm} + \vec v_i^{\,*}|^2 = \tfrac12 Mv_\text{cm}^2 + \vec v_\text{cm}\cdot\sum_i m_i\vec v_i^{\,*} + \sum_i\tfrac12 m_iv_i^{*2}
$$

The middle term is zero, so

$$
K = \tfrac12 M v_\text{cm}^2 + K^*
$$

The kinetic energy is that of a single particle of mass $M$ moving with the center of mass, plus the kinetic energy in the center-of-mass frame.

## Second theorem: angular momentum

About a fixed point $O$:

$$
\vec L_O = \sum_i m_i(\vec r_\text{cm} + \vec r_i^{\,*})\times(\vec v_\text{cm} + \vec v_i^{\,*}) = \vec r_\text{cm}\times M\vec v_\text{cm} + \vec L^*
$$

The two cross terms vanish for the same reason. $\vec L^* = \sum m_i\vec r_i^{\,*}\times\vec v_i^{\,*}$ is the angular momentum about the center of mass, the "spin" of the system.

## Uses

- **Rolling wheel.** A wheel of mass $M$, radius $R$ and moment of inertia $I_\text{cm}$ rolling at speed $v$ has $K = \frac12 Mv^2 + \frac12 I_\text{cm}\omega^2$ with $\omega = v/R$ ([rolling motion](../rigid-body/rolling-motion.md)).
- **Collisions.** Only $K^*$ can be converted into other forms in a collision of an isolated system ([inelastic collisions](../newtonian-dynamics/inelastic-collisions.md)).
- **Orbits.** The angular momentum of a spinning planet is the orbital term plus its spin.

## Two bodies

For two particles $K^* = \frac12\mu v_\text{rel}^2$ and $\vec L^* = \mu\,\vec r_\text{rel}\times\vec v_\text{rel}$, with $\mu$ the [reduced mass](../gravitation-and-central-forces/reduced-mass.md): the internal motion behaves as one particle of mass $\mu$.
