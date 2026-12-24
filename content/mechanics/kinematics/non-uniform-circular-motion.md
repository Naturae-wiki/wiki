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
A wheel being spun up, a car braking round a bend and a child on a swing all move on circles, but not at a steady speed. Two things then happen to the velocity at once: its direction turns, as in any circular motion, and its length changes. Each change has its own share of the acceleration. The turning needs a part that points to the centre, and the change of speed needs a part along the circle. The picture to keep is an acceleration arrow that no longer points at the centre. It leans forward when the particle speeds up and backward when it slows down. This page derives the two parts, treats the case of constant angular acceleration, and shows how quickly the inward part takes over.

## Angular acceleration

Let the circle have radius $r$, in metres, and let $\theta$ be the angle turned, in radians, counted positive in the direction of motion. The [angular velocity](uniform-circular-motion.md) $\omega = \dd\theta/\dd t$, in $\mathrm{rad/s}$, now depends on time. Its rate of change is the **angular acceleration**

$$
\alpha = \frac{\dd\omega}{\dd t} = \frac{\dd^2\theta}{\dd t^2},
$$

measured in $\mathrm{rad/s^2}$. It is positive when the particle speeds up and negative when it slows down. All the points of a rigid wheel share the same $\omega$ and the same $\alpha$. Since $v = \omega r$ and $r$ is fixed, the speed changes at the rate

$$
\frac{\dd v}{\dd t} = r\,\frac{\dd\omega}{\dd t} = \alpha r .
$$

## The two components of the acceleration

Put the origin at the centre. Let $\vers r$ be the unit vector from the centre to the particle and $\vers\theta$ the unit vector along the circle in the direction of motion:

$$
\vers r = \cos\theta\,\uI + \sin\theta\,\uJ, \qquad \vers\theta = -\sin\theta\,\uI + \cos\theta\,\uJ .
$$

By the chain rule $\dd\vers r/\dd t = \omega\,\vers\theta$ and $\dd\vers\theta/\dd t = -\omega\,\vers r$. The position is $\vec r = r\,\vers r$, so the velocity is $\vec v = \omega r\,\vers\theta$. Differentiating this product, with both $\omega$ and $\vers\theta$ varying,

$$
\vec a = \frac{\dd\omega}{\dd t}\,r\,\vers\theta + \omega r\,\frac{\dd\vers\theta}{\dd t} = \alpha r\,\vers\theta - \omega^2 r\,\vers r .
$$

- The **centripetal** part has magnitude $a_r = \omega^2 r = v^2/r$ and points to the centre. It is the same expression as in uniform motion, evaluated with the speed at that instant.
- The **tangential** part is $a_t = \alpha r = \dd v/\dd t$, along the motion if positive and against it if negative.

The two are perpendicular, so the magnitude and the angle $\beta$ between $\vec a$ and the inward radius are

$$
a = \sqrt{a_r^2 + a_t^2} = r\sqrt{\omega^4 + \alpha^2}, \qquad \tan\beta = \frac{|a_t|}{a_r} = \frac{|\alpha|}{\omega^2} .
$$

![Circular motion with changing speed, anticlockwise: the acceleration has an inward part $v^2/r$ and a tangential part $\dd v/\dd t$; it leans forward when the particle speeds up and backward when it slows down.](../../../figures/mechanics/kinematics/nonuniform-circular-motion.svg)

The same formula follows from [polar coordinates](kinematics-in-polar-coordinates.md) with $r$ constant (there $a_r$ is the component along $\vers r$, with its sign, so on a circle it is $-\omega^2r$; here it is a magnitude), or from [tangential and normal acceleration](tangential-and-normal-acceleration.md) with radius of curvature $r$.

## Constant angular acceleration

If $\alpha$ is constant, $\theta$ and $\omega$ are related exactly as position and velocity are in [uniformly accelerated motion](uniformly-accelerated-motion.md). Integrating $\dd\omega/\dd t = \alpha$ and then $\dd\theta/\dd t = \omega$, with $\omega = \omega_0$ and $\theta = \theta_0$ at $t = 0$,

$$
\omega = \omega_0 + \alpha t, \qquad \theta = \theta_0 + \omega_0 t + \tfrac12\alpha t^2 .
$$

To eliminate the time, use $\alpha = \dfrac{\dd\omega}{\dd\theta}\dfrac{\dd\theta}{\dd t} = \omega\,\dfrac{\dd\omega}{\dd\theta} = \dfrac{\dd}{\dd\theta}\left(\tfrac12\omega^2\right)$, and integrate over $\theta$:

$$
\omega^2 = \omega_0^2 + 2\alpha(\theta - \theta_0) .
$$

For a start from rest with $\theta_0 = 0$ this says $\omega^2 = 2\alpha\theta$. The centripetal part is then $a_r = 2\theta\,\alpha r$, while the tangential part stays at $\alpha r$. Their ratio depends only on the angle turned, not on how fast the wheel is spun up or how big it is:

$$
\frac{a_r}{a_t} = 2\theta .
$$

At the start the acceleration is purely tangential. After half a radian, about $29^\circ$, the parts are equal. After one full turn the centripetal part is $4\pi \approx 12.6$ times the other, as the figure suggests: the arrow swings from the tangent towards the centre almost at once.

![A wheel spinning up from rest at constant $\alpha$. Left: at $0$, $0.5$, $1$ and $2$ radians the tangential part (dashed) has the same length, while the radial part grows and pulls the total towards the centre. Right: in units of $\alpha r$ the tangential part is $1$ and the radial part is $2\theta$; they are equal at $0.5$ rad.](../../../figures/mechanics/kinematics/nonuniform-spin-up.svg)

## Worked example: a wheel and a braking car

**A wheel.** A wheel of radius $0.30\unit{m}$ spins up from rest with $\alpha = 4.0\unit{rad/s^2}$. After $2.0\unit{s}$ it has $\omega = 8.0\unit{rad/s}$ and $\theta = \tfrac12\times4.0\times2.0^2 = 8.0\unit{rad}$, about $1.3$ turns. A point on the rim has $a_t = 4.0\times0.30 = 1.2\unit{m/s^2}$ and $a_r = 8.0^2\times0.30 = 19.2\unit{m/s^2}$. The ratio is $16 = 2\theta$, as expected.

**A car.** A car enters a bend of radius $80\unit{m}$ at $20\unit{m/s}$ while braking at $3.0\unit{m/s^2}$. Then

$$
a_r = \frac{20^2}{80} = 5.0\unit{m/s^2}, \qquad a = \sqrt{5.0^2 + 3.0^2} = 5.8\unit{m/s^2}, \qquad \beta = \arctan\frac{3.0}{5.0} = 31^\circ,
$$

pointing behind the centre. The tyres must supply the whole $5.8\unit{m/s^2}$, not just the $5.0$ of the bend, which is why hard braking in a corner can start a skid. Two seconds later, at $14\unit{m/s}$, the centripetal part has dropped to $2.45\unit{m/s^2}$, less than the braking. Its fall is quadratic in the speed.

## Angular acceleration that varies: a swinging ball

On a vertical circle gravity both turns the ball and changes its speed, so $\alpha$ is not constant. Take a ball on a string of length $1.0\unit{m}$, released from rest with the string at $60^\circ$ from the vertical. The part of gravity along the circle gives $a_t = g\sin\varphi$ at angle $\varphi$, directed towards the lowest point, and [energy conservation](../work-and-energy/conservation-of-mechanical-energy.md) gives $v^2 = 2gr(\cos\varphi - \cos60^\circ)$.

| $\varphi$ | $a_t$ ($\mathrm{m/s^2}$) | $a_r = v^2/r$ ($\mathrm{m/s^2}$) | $a$ ($\mathrm{m/s^2}$) |
|---|---|---|---|
| $60^\circ$, release | $8.50$ | $0$ | $8.50$ |
| $30^\circ$ | $4.91$ | $7.18$ | $8.70$ |
| $0^\circ$, lowest point | $0$ | $9.81$ | $9.81$ |

The acceleration starts along the circle and turns to point straight at the centre. The equations for constant $\alpha$ would give wrong answers here.

## Checks and common mistakes

**Dimensions.** The radian is a pure number, so $[\alpha r] = [T]^{-2}[L]$ and $[\omega^2 r] = [T]^{-2}[L]$, both accelerations. **Limits.** With $\alpha = 0$ the tangential part vanishes and [uniform circular motion](uniform-circular-motion.md) returns. With $v$ and $\alpha r$ fixed and $r \to \infty$, the centripetal part vanishes and the motion becomes straight-line motion with acceleration $\dd v/\dd t$.

- **Confusing $\alpha$ with $a_t$.** They differ by a factor $r$ and by their units.
- **Using $\omega r$ for the change of speed.** The speed is $\omega r$; its rate of change is $\alpha r$.
- **Adding the parts as numbers.** They are perpendicular, so $1.2$ and $19.2$ give $19.24$, not $20.4$.
- **Taking zero speed to mean zero acceleration.** At the release point of the swing $v = 0$, but $a_t$ is at its largest.
- **Working in degrees or revolutions.** All the formulas that mix $\theta$ and $r$ need radians.

The model assumes a circle of fixed radius and centre. If the distance from the centre changes, further terms appear.

## Connections

This page adds a tangential part to [uniform circular motion](uniform-circular-motion.md). The [angular velocity vector](angular-velocity-vector.md) writes the result as $\vec\alpha\times\vec r + \vec\omega\times(\vec\omega\times\vec r)$. The angular acceleration of a solid body is caused by a torque, as explained in [rotation about a fixed axis](../rigid-body/fixed-axis-rotation.md), and the swinging ball is the [simple pendulum](../oscillations/simple-pendulum.md).
