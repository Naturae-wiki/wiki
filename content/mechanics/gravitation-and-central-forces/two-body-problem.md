---
id: mechanics/gravitation-and-central-forces/two-body-problem
title: Two-body problem
summary: "Two particles interacting through a central force reduce to a free center of mass plus one effective particle of reduced mass moving in the same force field."
prerequisites: [mechanics/gravitation-and-central-forces/central-forces, mechanics/newtonian-dynamics/center-of-mass-frame]
tags: [central-force, reduced-mass, two-body]
references:
  - title: "Charon (moon)"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Charon_(moon)"
    license: "CC-BY-SA-4.0"
    note: "Distance between Pluto and Charon, orbital period, mass ratio 0.1218, mass of Charon, centre of mass outside Pluto."
aliases: [problema dei due corpi]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---
A planet does not go around a fixed Sun. The Sun pulls the planet, the planet pulls back just as hard, and both move. That seems to make the problem twice as complicated: two positions, six coordinates, each force depending on both bodies. In fact it costs nothing. The motion splits exactly into two independent parts: the **centre of mass**, which drifts in a straight line and can be ignored, and the **separation**, which behaves like one body moving around a fixed centre. The picture to keep is two dancers holding hands across an invisible point. Each circles that point on a separate path; only the line between them needs to be computed.

## The problem

Two particles of masses $m_1$ and $m_2$, in kilograms, are at $\vec r_1$ and $\vec r_2$, in metres. They act on each other with opposite forces that depend only on the separation $\vec r = \vec r_2 - \vec r_1$, and nothing else acts on them. With $\vec F(\vec r)$ the force on particle 2,

$$
m_1\ddot{\vec r}_1 = -\vec F(\vec r), \qquad m_2\ddot{\vec r}_2 = \vec F(\vec r).
$$

The equations are coupled, since each contains both positions. The task is to find combinations of $\vec r_1$ and $\vec r_2$ for which they are not.

## Separating the motion

**Add the equations.** The forces cancel. With $M = m_1 + m_2$ and the [centre of mass](../newtonian-dynamics/center-of-mass.md) $\vec R = (m_1\vec r_1 + m_2\vec r_2)/M$,

$$
M\ddot{\vec R} = \vec 0 ,
$$

so $\vec R$ moves at constant velocity. The frame moving with it, the [centre-of-mass frame](../newtonian-dynamics/center-of-mass-frame.md), is inertial, and there $\vec R$ can be placed at the origin.

**Divide by the masses and subtract.**

$$
\ddot{\vec r} = \ddot{\vec r}_2 - \ddot{\vec r}_1 = \vec F\left(\frac1{m_2} + \frac1{m_1}\right)
\quad\Rightarrow\quad
\mu\,\ddot{\vec r} = \vec F(\vec r), \qquad \mu = \frac{m_1m_2}{m_1 + m_2}.
$$

The separation moves like a single particle whose mass is the [reduced mass](reduced-mass.md) $\mu$, in the field of a fixed centre. Two coupled vector equations have become two independent ones, the first of them trivial.

**Go back.** From $\vec r_2 = \vec r_1 + \vec r$ and the definition of $\vec R$, $M\vec R = M\vec r_1 + m_2\vec r$, hence

$$
\vec r_1 = \vec R - \frac{m_2}{M}\,\vec r, \qquad \vec r_2 = \vec R + \frac{m_1}{M}\,\vec r .
$$

## What the real orbits look like

In the centre-of-mass frame both positions are fixed multiples of the same vector $\vec r$. So whatever curve the separation traces, each body traces a *copy of the same shape*, scaled down by $m_1/M$ or $m_2/M$, and body 1's copy is turned by half a turn. For a bound pair under gravity the curve is an ellipse with a focus at the origin. Both bodies then follow ellipses of the same eccentricity, with a common focus at the centre of mass, always on opposite sides of it, and with the same period.

![Left: two gravitating bodies with $m_1 = 4m_2$ in the centre-of-mass frame, at four numbered instants. They are always on opposite sides of the centre of mass, and the light one has the orbit four times larger. Right: the separation vector at the same instants, drawn from a fixed point; it traces an ellipse of the same shape, as a single body of mass $\mu$ would.](../../../figures/mechanics/gravitation-and-central-forces/two-body-orbits.svg)

The sizes are in inverse proportion to the masses: $r_1/r_2 = v_1/v_2 = m_2/m_1$. For the Sun and Jupiter, separated by $7.785\times10^{11}\unit{m}$ with a mass ratio of $1047$, the Sun's orbit has a radius of $7.43\times10^8\unit{m}$, slightly more than the Sun's own radius of $6.96\times10^8\unit{m}$. The Sun travels around it at $12.5\unit{m/s}$ in $11.9$ years. A distant astronomer could detect Jupiter by this wobble, and many planets of other stars have been found in the same way, from the changing Doppler shift of the starlight.

## Conserved quantities

If the force is [central](central-forces.md), $\vec F = f(r)\,\vers r$ with potential energy $U(r)$, the relative motion conserves its angular momentum and its energy. For the first, the product rule leaves only one term, since $\dot{\vec r}\times\dot{\vec r} = \vec 0$:

$$
\vec L = \mu\,\vec r\times\dot{\vec r}, \qquad
\dot{\vec L} = \mu\,\vec r\times\ddot{\vec r} = \vec r\times\vec F = \vec 0 .
$$

The separation therefore stays in a fixed plane, where polar coordinates $(r, \varphi)$ suffice, and

$$
E = \tfrac12\mu\dot r^2 + \tfrac12\mu r^2\dot\varphi^2 + U(r)
$$

is constant too. These are the total angular momentum and energy as seen in the centre-of-mass frame; in any other inertial frame one adds the contributions of the centre of mass, $M\vec R\times\dot{\vec R}$ and $\tfrac12M\dot R^2$. From here the problem continues in one dimension, with the [effective potential](effective-potential.md).

For gravity, $f = -Gm_1m_2/r^2$. Since $m_1m_2 = \mu M$, dividing the equation of motion by $\mu$ gives

$$
\ddot{\vec r} = -\frac{GM}{r^2}\,\vers r .
$$

This is the equation of a light body around a fixed mass equal to the *total* mass. Every formula for a fixed centre carries over with that replacement. In particular, with $a$ the semi-major axis of the relative orbit,

$$
T^2 = \frac{4\pi^2a^3}{G(m_1 + m_2)} .
$$

## Worked example: weighing Pluto and Charon

Charon circles Pluto on a nearly circular orbit. The distance between the two is $a = 1.9596\times10^7\unit{m}$ and the period is $T = 6.3872\unit{d} = 5.5186\times10^5\unit{s}$. The period law gives the sum of the masses:

$$
m_1 + m_2 = \frac{4\pi^2a^3}{GT^2} = \frac{4\pi^2(1.9596\times10^7)^3}{6.674\times10^{-11}\,(5.5186\times10^5)^2} = 1.462\times10^{22}\unit{kg}.
$$

The separation alone cannot say how this is shared. That takes the two orbits about the centre of mass, whose sizes give a mass ratio $m_2/m_1 = 0.1218$. Then

- Pluto has $m_1 = 1.462\times10^{22}/1.1218 = 1.303\times10^{22}\unit{kg}$ and Charon $m_2 = 1.59\times10^{21}\unit{kg}$;
- Pluto is $a\,m_2/M = 2128\unit{km}$ from the centre of mass and Charon $17\,468\unit{km}$. Pluto's radius is about $1190\unit{km}$, so the centre of mass lies in empty space between the two;
- the speeds are $24\unit{m/s}$ and $199\unit{m/s}$, adding up to the relative speed $2\pi a/T = 223\unit{m/s}$.

**Check.** Treating Pluto as fixed, with $m_1$ alone in the formula, would give $6.3872\sqrt{1.1218} = 6.77$ days, nine hours too long. Such an error could not go unnoticed.

## Limits and common mistakes

- **Heavy partner.** If $m_1 \gg m_2$, then $\mu \to m_2$, $M \to m_1$ and $\vec r_1 \to \vec R$: the heavy body is practically at rest, and the fixed-centre treatment is recovered.
- **Equal masses.** $\mu = m/2$, and each body moves on an orbit half the size of the relative one.
- **Confusing the three ellipses.** The $a$ in the period law belongs to the *relative* orbit, and equals the sum $a_1 + a_2$ of the two real ones.
- **Taking the frame of one body as inertial.** The axes attached to the Sun accelerate. The equation for $\vec r$ is valid there because it was derived in an inertial frame, and $\mu$ is what accounts for the acceleration.
- **Extended bodies.** Spheres attract as points, by the [shell theorem](shell-theorem.md). Flattened or tidally deformed bodies do not quite, and their orbits slowly change.
- **More than two bodies.** With a third body the separations no longer decouple, and the [three-body problem](three-body-problem.md) has no general solution of this kind.

## Connections

The method needs only Newton's laws and the [centre of mass](../newtonian-dynamics/center-of-mass.md). It justifies the use of a fixed centre in [Kepler's laws](keplers-laws.md) and [circular orbits](circular-orbits.md), and it is the starting point for [orbits](orbits.md) in general and for [Rutherford scattering](rutherford-scattering.md).
