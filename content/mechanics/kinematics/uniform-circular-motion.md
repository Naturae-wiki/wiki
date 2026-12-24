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
A point on a turning record, a seat on a big wheel, a satellite in a circular orbit: each goes round and round at a steady speed. Nothing seems to change, and yet the velocity changes all the time, because its direction does. **Uniform circular motion** is motion on a circle at constant speed. It is the simplest motion in which the acceleration only turns the velocity. The picture to keep is a velocity arrow always at right angles to the radius, swinging round exactly as fast as the radius does. The change in that arrow always points towards the centre, and so does the acceleration.

## Angle, angular velocity and period

Let the circle have radius $r$, in metres, and let $\theta$ be the angle, in radians, between a fixed radius and the one that ends on the particle. The arc travelled is $s = r\theta$; this simple form is the reason for using radians. The **angular velocity** is the rate of change of the angle, and dividing $\dd s = r\,\dd\theta$ by $\dd t$ relates it to the speed $v$:

$$
\omega = \frac{\dd\theta}{\dd t}, \qquad v = \omega r .
$$

In uniform motion $\omega$ is constant, so $\theta = \theta_0 + \omega t$. One revolution takes the **period** $T$, in seconds, and the number of revolutions per second is the **frequency** $f$, in hertz:

$$
T = \frac{2\pi r}{v} = \frac{2\pi}{\omega}, \qquad f = \frac1T, \qquad \omega = 2\pi f .
$$

All the points of a rotating disc share the same $\omega$, but the speed grows in proportion to the distance from the axis. The unit of $\omega$ is $\mathrm{rad/s}$. The same letter denotes the angular frequency of an oscillation, and the page on the [angular velocity vector](angular-velocity-vector.md) gives it a direction too.

## Velocity and acceleration from the coordinates

Put the centre at the origin and let $\theta = \omega t$. The position is

$$
\vec r(t) = r\cos\omega t\,\uI + r\sin\omega t\,\uJ .
$$

Differentiating each component, with a factor $\omega$ from the chain rule,

$$
\vec v(t) = -\omega r\sin\omega t\,\uI + \omega r\cos\omega t\,\uJ .
$$

Its magnitude is $\omega r\sqrt{\sin^2\omega t + \cos^2\omega t} = \omega r$, and $\vec r\cdot\vec v = \omega r^2(-\cos\omega t\sin\omega t + \sin\omega t\cos\omega t) = 0$, so it is tangent to the circle. Differentiating once more,

$$
\vec a(t) = -\omega^2 r\cos\omega t\,\uI - \omega^2 r\sin\omega t\,\uJ = -\omega^2\,\vec r .
$$

The minus sign says that $\vec a$ is opposite to $\vec r$: it points from the particle to the centre. This is the **centripetal acceleration**, of magnitude

$$
a_c = \omega^2 r = \frac{v^2}{r} = \frac{4\pi^2 r}{T^2} .
$$

The magnitude is constant, but the vector is not, since it turns with the particle. The figure shows the two vectors at three positions.

![In uniform circular motion the velocity is tangent to the circle and the acceleration points to the centre, with constant magnitude $v^2/r$.](../../../figures/mechanics/kinematics/uniform-circular-motion.svg)

## The same result from geometry

The result can also be seen without coordinates. In a time $\Delta t$ the radius turns by $\Delta\theta = \omega\Delta t$. The velocity stays perpendicular to the radius, so it turns by the same angle. Draw the two velocities from one point, as on the right of the next figure. They form an isosceles triangle with two sides of length $v$ and the angle $\Delta\theta$ between them. The two radii and the chord $\Delta\vec r$ form another isosceles triangle with the same angle. The triangles are similar, so

$$
\frac{|\Delta\vec v|}{v} = \frac{|\Delta\vec r|}{r} .
$$

![Left: two positions on the circle and the chord between them. Right: the corresponding velocities, drawn from one point, with their difference. The two triangles have the same angle between equal sides, so they are similar.](../../../figures/mechanics/kinematics/centripetal-velocity-triangle.svg)

Divide by $\Delta t$ and let it go to zero. The chord becomes as long as the arc, so $|\Delta\vec r|/\Delta t \to v$, and

$$
a = \lim_{\Delta t\to0}\frac{|\Delta\vec v|}{\Delta t} = \frac{v}{r}\,\lim_{\Delta t\to0}\frac{|\Delta\vec r|}{\Delta t} = \frac{v^2}{r} .
$$

As $\Delta\theta \to 0$ the two sides $\vec v$ become nearly parallel, so $\Delta\vec v$ becomes perpendicular to them, that is, directed to the centre. The limit matters. The average acceleration over a finite angle is $v^2/r$ times $\sin(\Delta\theta/2)/(\Delta\theta/2)$: the factor is $0.900$ for a quarter turn, $0.989$ for $30^\circ$ and $0.99999$ for $1^\circ$.

## Worked example: a spinning drum

A washing machine spins a drum of radius $0.25\unit{m}$ at $1400$ revolutions per minute.

- Frequency and period: $f = 1400/60 = 23.3\unit{Hz}$, $T = 1/f = 0.0429\unit{s}$.
- Angular velocity: $\omega = 2\pi f = 147\unit{rad/s}$.
- Speed of the wall: $v = \omega r = 36.7\unit{m/s}$, about $130\unit{km/h}$.
- Centripetal acceleration: $a_c = \omega^2 r = 5.37\times10^3\unit{m/s^2}$, about $550$ times $g$.

The clothes are kept on the circle by the push of the wall. The water in them meets no such push where the drum has holes, so it leaves through them. At half the spin rate the acceleration would be four times smaller.

## Worked example: the Moon

The Moon moves round the Earth on a nearly circular orbit with $r = 3.84\times10^8\unit{m}$ and $T = 27.3\unit{days} = 2.36\times10^6\unit{s}$. Its speed is $2\pi r/T = 1.02\unit{km/s}$ and

$$
a_c = \frac{4\pi^2 r}{T^2} = \frac{4\pi^2\times3.84\times10^8}{(2.36\times10^6)^2} = 2.72\times10^{-3}\unit{m/s^2} .
$$

Compare this with the acceleration of a falling stone: $9.81/(2.72\times10^{-3}) \approx 3600 = 60^2$. The Moon is about $60$ Earth radii from the Earth's centre, while the stone is one radius away. So the acceleration decreases as the inverse square of the distance, which is the test Newton made of [universal gravitation](../gravitation-and-central-forces/universal-gravitation.md). The Moon is falling all the time, just enough to bend its path into a circle.

## Checks and limits of the model

**Dimensions.** $[v^2/r] = [L]^2[T]^{-2}/[L] = [L][T]^{-2}$, and $[\omega^2 r] = [T]^{-2}[L]$, both accelerations.

**Straight-line limit.** At a fixed speed, $v^2/r \to 0$ as $r \to \infty$: a very large circle is locally a straight line, and motion along it needs no acceleration.

**Radius, one way or the other.** Does the acceleration grow or shrink with $r$? Both formulas are right, and the answer depends on what is held fixed. At the same speed a tighter bend needs more acceleration, $v^2/r$. At the same $\omega$, as on a rigid disc, the outer points need more, $\omega^2 r$.

**Validity.** The results require constant speed and a fixed centre. If the speed changes, $v^2/r$ is still the component towards the centre, but a tangential component is added: see [non-uniform circular motion](non-uniform-circular-motion.md).

## Common mistakes

- **"Constant speed, so no acceleration."** The speed is constant; the velocity is not.
- **"The acceleration is constant."** Only its magnitude is. The equations of [uniformly accelerated motion](uniformly-accelerated-motion.md) need a constant vector and do not apply here.
- **"The body is thrown outwards when released."** If the string breaks, the body leaves along the tangent, with the velocity it had. The outward push felt inside a turning car is a [centrifugal force](centrifugal-force.md), which appears only in the rotating frame.
- **Using revolutions per minute or degrees in $v = \omega r$.** Convert to $\mathrm{rad/s}$ first.

## Connections

This is the case $\rho = r$, $\dd v/\dd t = 0$ of [tangential and normal acceleration](tangential-and-normal-acceleration.md). By Newton's second law the acceleration needs a net force $m v^2/r$ towards the centre; which forces supply it is the subject of [dynamics of circular motion](../newtonian-dynamics/dynamics-of-circular-motion.md). For gravity it leads to [circular orbits](../gravitation-and-central-forces/circular-orbits.md). The projection of the motion on a diameter, $x = r\cos\omega t$, is the motion of a [harmonic oscillator](../oscillations/harmonic-oscillator.md).
