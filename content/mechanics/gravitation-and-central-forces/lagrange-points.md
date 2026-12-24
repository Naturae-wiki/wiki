---
id: mechanics/gravitation-and-central-forces/lagrange-points
title: "Lagrange points"
summary: "The five equilibrium points of the restricted three-body problem and their stability."
prerequisites: [mechanics/gravitation-and-central-forces/three-body-problem, mechanics/kinematics/rotating-reference-frames]
tags: [gravity, three-body-problem, rotating-frames]
aliases: [punti di Lagrange, punti lagrangiani]
references:
  - title: "Lagrange point"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Lagrange_point"
    license: "CC-BY-SA-4.0"
    note: "Mass-ratio condition, Sun–Earth and Earth–Moon distances, 23-day time constant, spacecraft, history."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Bodies closer to the Sun go round faster than the Earth, and bodies farther out go round more slowly. So a spacecraft parked anywhere else soon drifts away from us. There are exceptions. In a system of two large bodies circling each other there are five places where a small third body, given the right speed, keeps its position relative to both for ever, as if the three were painted on a turning disc. These are the **Lagrange points**, $L_1$ to $L_5$. Three were found by Euler and the other two by Lagrange, in the 18th century. Today they hold space telescopes and thousands of asteroids.

## What balances at a Lagrange point

Two masses $M_1 > M_2$, in kilograms, move on circles about their common centre of mass, a constant distance $a$ apart, in metres. Their angular velocity satisfies $\Omega^2 = G(M_1 + M_2)/a^3$. The third body is so light that it does not disturb them. This is the *circular restricted* [three-body problem](three-body-problem.md).

Look at it from the [rotating frame](../kinematics/rotating-reference-frames.md) in which the two masses stand still, with the origin at the centre of mass. A body *at rest* there feels the attraction of both masses and the [centrifugal force](../kinematics/centrifugal-force.md), and all three derive from one effective potential, in joules per kilogram:

$$
\Phi(x, y) = -\frac{GM_1}{r_1} - \frac{GM_2}{r_2} - \tfrac12\Omega^2\left(x^2 + y^2\right),
$$

where $r_1$ and $r_2$ are the distances from the two masses. The Lagrange points are where $\nabla\Phi = 0$. Seen from outside, nothing is at rest: there the combined gravity is just what is needed to go round in the same period as the two masses.

![Contours of the effective potential in the rotating frame for a mass ratio of 9, with the five Lagrange points. Contours cross at $L_1$, $L_2$ and $L_3$, which are saddle points, and close around $L_4$ and $L_5$, which are maxima.](../../../figures/mechanics/gravitation-and-central-forces/lagrange-points.svg)

## The three points on the line

$L_1$ lies between the masses, $L_2$ beyond the smaller one, and $L_3$ beyond the larger one, on the opposite side. Each results from a different balance. At $L_1$ the Earth pulls *back* on a probe, which weakens the Sun's grip and lets it circle more slowly than its distance would require. At $L_2$ the Earth adds its pull, and the probe goes round faster than it otherwise could.

For $M_2 \ll M_1$ the position follows from a short calculation. At a small distance $d$ from $M_2$ along the line, compare the Sun's gravity with the centrifugal force. At $d = 0$ they balance. Moving outwards by $d$ reduces gravity by $2GM_1d/a^3 = 2\Omega^2d$ and increases the centrifugal force by $\Omega^2d$, so there is a net outward push of $3\Omega^2d$ per unit mass. Moving inwards gives the same push in the other direction. The attraction of $M_2$ must cancel it:

$$
\frac{GM_2}{d^2} = 3\Omega^2d = \frac{3GM_1}{a^3}\,d \quad\Longrightarrow\quad d \approx a\left(\frac{M_2}{3M_1}\right)^{1/3} .
$$

This distance is also called the **Hill radius**. $L_1$ and $L_2$ sit at about this distance on either side of $M_2$. $L_3$ is almost exactly at the distance $a$ from the larger mass.

## The two triangular points

$L_4$ and $L_5$ form equilateral triangles with the two masses, $60^\circ$ ahead of the smaller one and $60^\circ$ behind it. The proof takes one line. Let $\vec r_1'$ and $\vec r_2'$ be the positions of the masses. When both distances equal $a$, the total gravity per unit mass at $\vec r$ is

$$
-\frac{GM_1}{a^3}(\vec r - \vec r_1') - \frac{GM_2}{a^3}(\vec r - \vec r_2') = -\frac{G(M_1 + M_2)}{a^3}\,\vec r = -\Omega^2\,\vec r .
$$

The terms with $\vec r_1'$ and $\vec r_2'$ vanished because $M_1\vec r_1' + M_2\vec r_2' = 0$ at the centre of mass. What is left is exactly the centripetal acceleration of a circular motion at $\Omega$. The result holds for *any* two masses. Lagrange showed in 1772 that three bodies of arbitrary mass can also circle for ever as an equilateral triangle.

## Worked example: Sun and Earth

Take $M_1/M_2 = 3.329\times10^5$ and $a = 1.496\times10^8\unit{km}$. The formula gives

$$
d \approx 1.496\times10^8\times\left(\frac{1}{3\times3.329\times10^5}\right)^{1/3} = 1.50\times10^6\unit{km},
$$

$1\,\%$ of the distance to the Sun, and about four times as far as the Moon. Solving $\nabla\Phi = 0$ numerically gives $1.492\times10^6\unit{km}$ for $L_1$ and $1.502\times10^6\unit{km}$ for $L_2$.

**Check at $L_1$.** Per unit mass, the Sun pulls with $6.050\times10^{-3}\unit{m/s^2}$. On the other side are the Earth's pull, $0.179\times10^{-3}$, and the centrifugal force, $5.871\times10^{-3}$. They add up to $6.050\times10^{-3}\unit{m/s^2}$.

For the Earth and the Moon the mass ratio is only $81.3$, and the approximation is rougher: it gives $61\,500\unit{km}$ from the Moon, while the true values are $58\,000$ and $64\,500\unit{km}$.

## Stability

A pencil balanced on its tip is in equilibrium too. What happens after a small push? Near $L_1$ the potential is a saddle, and the equations of motion have a solution that grows as $\mathrm{e}^{\lambda t}$ with $\lambda = 2.51\,\Omega$ when $M_2 \ll M_1$. For the Sun and Earth, a small error is multiplied by $\mathrm{e}$ every $23$ days. Spacecraft at $L_1$ and $L_2$ need small corrections at regular intervals.

$L_4$ and $L_5$ are *maxima* of $\Phi$, so one would expect a body to roll off. It starts to, but as soon as it moves the [Coriolis force](../kinematics/coriolis-force.md) bends its path round. To see when this is enough, set $\Omega = 1$, $a = 1$ and $\mu = M_2/(M_1 + M_2)$. For small displacements $\xi$ and $\eta$ along $x$ and $y$,

$$
\ddot\xi - 2\dot\eta = -\Phi_{xx}\xi - \Phi_{xy}\eta, \qquad \ddot\eta + 2\dot\xi = -\Phi_{xy}\xi - \Phi_{yy}\eta ,
$$

with the second derivatives at $L_4$ equal to $\Phi_{xx} = -\tfrac34$, $\Phi_{yy} = -\tfrac94$ and $\Phi_{xy} = -\tfrac{3\sqrt3}{4}(1 - 2\mu)$. Inserting $\xi, \eta \propto \mathrm{e}^{\lambda t}$, a non-zero solution requires

$$
(\lambda^2 + \Phi_{xx})(\lambda^2 + \Phi_{yy}) - \Phi_{xy}^2 + 4\lambda^2 = \lambda^4 + \lambda^2 + \tfrac{27}{4}\,\mu(1 - \mu) = 0 .
$$

The motion stays bounded if both values of $\lambda^2$ are real and negative, so that $\lambda$ is imaginary and the body oscillates. This needs a positive discriminant, $27\mu(1 - \mu) < 1$, or

$$
\frac{M_1}{M_2} > \frac{25 + \sqrt{621}}{2} \approx 24.96 .
$$

The Sun and Jupiter, with ratio $1047$, satisfy it easily. Without the Coriolis term $4\lambda^2$, both values of $\lambda^2$ would be positive and the body would indeed roll away.

![Left: Sun and Jupiter in the frame that turns with them. A body released at rest 15° ahead of $L_4$ circles slowly round it. Right: distance from the equilibrium point after a release 0.001 of the separation away. It grows at once at $L_1$ (dotted), grows while oscillating at $L_4$ for a mass ratio of 10 (dashed), and stays small at $L_4$ for the Sun and Jupiter (solid).](../../../figures/mechanics/gravitation-and-central-forces/lagrange-point-stability.svg)

## Who lives there

- **Sun–Earth $L_1$** has an uninterrupted view of the Sun: the solar observatory SOHO works around it.
- **Sun–Earth $L_2$** keeps the Sun, Earth and Moon on the same side, so one shield protects a cold telescope. The James Webb Space Telescope has been there since January 2022. It circles the point on a wide loop and does not sit on it.
- **Sun–Jupiter $L_4$ and $L_5$** hold thousands of *Trojan* asteroids, spread over wide regions around the two points.

## Common mistakes

- **"At $L_1$ the two pulls are equal."** That happens only $2.6\times10^5\unit{km}$ from the Earth, inside the Moon's orbit. At $L_1$ the Sun pulls over $30$ times harder.
- **"Maximum of the potential means unstable."** This holds for bodies at rest in an inertial frame. Here a force that depends on velocity changes the outcome.
- **"Lagrange points attract things."** There is no mass there. Bodies stay near $L_4$ because of the combined motion.
- **Trusting the model to the last digit.** Real orbits are slightly eccentric and other planets pull too, so the points are moving targets.
