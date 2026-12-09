---
id: mechanics/kinematics/uniform-circular-motion
title: "Uniform circular motion"
summary: "Motion on a circle at constant speed: angular velocity, period, and centripetal acceleration v^2/r."
prerequisites: [mechanics/kinematics/tangential-and-normal-acceleration]
tags: [kinematics, circular-motion]
references:
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Sections \"Uniform Circular Motion\" and \"In uniform circular motion, the acceleration vector is inward.\": derivation of v^2/r."
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 6.2 \"Uniform Circular Motion\": centripetal acceleration and period."
aliases: [moto circolare uniforme]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A particle in **uniform circular motion** moves on a circle of radius $r$ at constant speed $v$. Its speed does not change, but its velocity does, so it accelerates.

## Angular quantities

The position is described by the angle $\theta(t)$ from a fixed radius. The arc length is $s = r\theta$ (with $\theta$ in radians). The **angular velocity** is

$$
\omega = \frac{\dd\theta}{\dd t}, \qquad v = \omega r
$$

and in uniform motion $\omega$ is constant. One revolution takes the **period** $T$, and the **frequency** is the number of revolutions per unit time:

$$
T = \frac{2\pi r}{v} = \frac{2\pi}{\omega}, \qquad f = \frac1T, \qquad \omega = 2\pi f
$$

$\omega$ is measured in $\mathrm{rad/s}$, $f$ in hertz ($\mathrm{s^{-1}}$).

## Position and velocity

With the centre at the origin and $\theta = \omega t$,

$$
\vec r(t) = r\cos\omega t\,\uI + r\sin\omega t\,\uJ, \qquad \vec v(t) = -\omega r\sin\omega t\,\uI + \omega r\cos\omega t\,\uJ
$$

The velocity is tangent to the circle: $\vec r\cdot\vec v = 0$.

## Centripetal acceleration

Differentiating once more:

$$
\vec a(t) = -\omega^2 r\cos\omega t\,\uI - \omega^2 r\sin\omega t\,\uJ = -\omega^2\,\vec r
$$

The acceleration points towards the centre and has magnitude

$$
a_c = \omega^2 r = \frac{v^2}{r}
$$

This is the **centripetal acceleration**.

**Geometric argument.** In a short time $\Delta t$ the velocity vector, of constant length $v$, turns by the same angle $\Delta\theta = \omega\Delta t$ as the radius. The change $\Delta\vec v$ has magnitude $v\Delta\theta$ and, for small $\Delta t$, points to the centre. Dividing by $\Delta t$ gives $a = v\omega = v^2/r$.

![In uniform circular motion the velocity is tangent to the circle and the acceleration points to the centre, with constant magnitude $v^2/r$.](../../../figures/mechanics/kinematics/uniform-circular-motion.svg)

## Dimensions and limits

$[v^2/r] = [L]^2[T]^{-2}/[L] = [L][T]^{-2}$, as for an acceleration. At fixed speed, a tighter curve (smaller $r$) needs a larger acceleration; at fixed radius it grows with the square of the speed.

**Example.** The Moon moves around the Earth with $r \approx 3.84\times10^8\unit{m}$ and $T \approx 27.3\unit{days} = 2.36\times10^6\unit{s}$. Then $a_c = 4\pi^2 r/T^2 \approx 2.7\times10^{-3}\unit{m/s^2}$, about $g/3600 = g/60^2$. Since the Moon is about 60 Earth radii away, this is the inverse-square law that led Newton to [universal gravitation](../gravitation-and-central-forces/universal-gravitation.md).

## Dynamics

By Newton's second law a net force of magnitude $m v^2/r$ directed to the centre is needed to keep a body on the circle. Which forces provide it (tension, friction, gravity, the normal force) is discussed in [dynamics of circular motion](../newtonian-dynamics/dynamics-of-circular-motion.md).
