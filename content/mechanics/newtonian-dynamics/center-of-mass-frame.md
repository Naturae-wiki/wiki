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
  - title: "Gravity assist"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Gravity_assist"
    license: "CC-BY-SA-4.0"
    note: "Flybys used by Cassini (Venus twice, Earth, Jupiter) and the exchange of momentum with the planet."
aliases: [sistema del centro di massa, sistema di riferimento del centro di massa]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Film a collision from a car driving alongside, and the same event looks different: velocities shift, one body may seem to stand still, the angles change. Among all the cars you could film from, one gives the simplest film. It is the one that keeps pace with the [center of mass](center-of-mass.md). Seen from there, two bodies come together with equal and opposite momenta and leave in the same way. This is the **center-of-mass frame** (CM frame), and the picture to keep in mind is that **the two momenta always balance, so a collision can only turn them and change their common size**. The usual strategy is to step into this frame, solve the easy problem, and step back.

## Definition

Take a system of particles with masses $m_i$, in $\mathrm{kg}$, and velocities $\vec v_i$, in $\mathrm{m/s}$, measured in the laboratory. Its total mass is $M$, its total [momentum](momentum.md) is $\vec P = \sum_i m_i\vec v_i$, and its center of mass moves with

$$
\vec v_\text{cm} = \frac{\vec P}{M} .
$$

The CM frame moves with this velocity relative to the laboratory, without rotating. By a [Galilean transformation](../kinematics/galilean-transformations.md), velocities measured in it, marked with a star, are

$$
\vec v_i^{\,*} = \vec v_i - \vec v_\text{cm} .
$$

The total momentum in the new frame is

$$
\sum_i m_i\vec v_i^{\,*} = \sum_i m_i\vec v_i - M\vec v_\text{cm} = \vec P - \vec P = \vec 0 ,
$$

which is why it is also called the *zero-momentum frame*. If no net external force acts, $\vec v_\text{cm}$ is constant and the CM frame is inertial. Otherwise it accelerates, and a [fictitious force](../kinematics/fictitious-forces.md) appears on every particle.

## Two bodies

For two bodies the zero total means $\vec p_2^{\,*} = -\vec p_1^{\,*}$. To find the common size, subtract the velocity of the center of mass from $\vec v_1$:

$$
\vec v_1^{\,*} = \vec v_1 - \frac{m_1\vec v_1 + m_2\vec v_2}{m_1 + m_2} = \frac{m_2}{m_1 + m_2}\,(\vec v_1 - \vec v_2) .
$$

Multiplying by $m_1$,

$$
\vec p_1^{\,*} = -\vec p_2^{\,*} = \mu\,(\vec v_1 - \vec v_2), \qquad \mu = \frac{m_1m_2}{m_1 + m_2} ,
$$

where $\mu$, in $\mathrm{kg}$, is the [reduced mass](../gravitation-and-central-forces/reduced-mass.md). Everything depends on the relative velocity alone, which is the same in all inertial frames. The lighter body is the faster one: the speeds are in inverse ratio to the masses.

## Kinetic energy

Insert $\vec v_i = \vec v_\text{cm} + \vec v_i^{\,*}$ in the kinetic energy $K$, in joules, and expand the square:

$$
K = \sum_i\tfrac12m_i\,|\vec v_\text{cm} + \vec v_i^{\,*}|^2 = \tfrac12Mv_\text{cm}^2 + \vec v_\text{cm}\cdot\sum_im_i\vec v_i^{\,*} + \sum_i\tfrac12m_iv_i^{*2} .
$$

The middle term vanishes, because the sum in it is the total momentum in the CM frame. What remains is the first of [Koenig's theorems](../angular-momentum/koenigs-theorems.md):

$$
K = \tfrac12Mv_\text{cm}^2 + K^* , \qquad K^* = \sum_i\tfrac12m_iv_i^{*2} .
$$

Since $\frac12Mv_\text{cm}^2$ is never negative, **the CM frame is the frame in which the kinetic energy is smallest**. In an isolated system $\vec v_\text{cm}$ is constant, so only $K^*$ can be turned into heat, deformation or new particles. For two bodies with relative speed $v_\text{rel}$,

$$
K^* = \frac{p^{*2}}{2m_1} + \frac{p^{*2}}{2m_2} = \frac{p^{*2}}{2\mu} = \tfrac12\mu v_\text{rel}^2 .
$$

## Collisions in the CM frame

The momenta are opposite before a [collision](collisions.md) and opposite after it. If the collision is [elastic](elastic-collisions.md), $K^* = p^{*2}/2\mu$ is unchanged, and so is the size $p^*$: **each body keeps its speed, and only the common direction turns**. In an [inelastic](inelastic-collisions.md) collision $p^*$ shrinks, to zero if the bodies stick together.

On a line the only new direction is backwards, so $v_i^{*\prime} = -v_i^*$. Adding $v_\text{cm}$ gives the laboratory result without a quadratic equation:

$$
v_i' = v_\text{cm} - (v_i - v_\text{cm}) = 2v_\text{cm} - v_i .
$$

**Worked example.** A $2\unit{kg}$ body at $3\unit{m/s}$ meets a $1\unit{kg}$ body at rest, off-center and elastically. In the CM frame the bodies turn by $90^\circ$. What happens in the laboratory?

1. *Step in.* $v_\text{cm} = 2\times3/3 = 2\unit{m/s}$ along $x$. The bodies move along $x$ with $v_1^* = 3 - 2 = +1$ and $v_2^* = 0 - 2 = -2\unit{m/s}$.
2. *Collide.* Keep the speeds and turn the velocities: $\vec v_1^{\,*\prime} = (0, 1)$ and $\vec v_2^{\,*\prime} = (0, -2)\unit{m/s}$.
3. *Step back.* Add $(2, 0)$: $\vec v_1' = (2, 1)$ and $\vec v_2' = (2, -2)\unit{m/s}$.

In the laboratory the first body is deflected by only $\arctan\frac12 = 26.6^\circ$, at $\sqrt5 = 2.24\unit{m/s}$, and the second leaves at $45^\circ$, at $\sqrt8 = 2.83\unit{m/s}$.

**Check.** The momentum is $2(2, 1) + 1(2, -2) = (6, 0)\unit{kg\,m/s}$, as before. The kinetic energy is $\frac12\times2\times5 + \frac12\times1\times8 = 9\unit{J}$, equal to $\frac12\times2\times3^2$. Of this, $\frac12\times3\times2^2 = 6\unit{J}$ belongs to the center of mass and $K^* = 3\unit{J}$. The figure shows both views.

![The collision of the worked example in two frames, with positions marked every 0.5 s. Left, laboratory: the 2 kg body (blue, solid) hits the 1 kg body (red, dashed) at rest, and they leave at different angles while the center of mass (crosses) moves on steadily. Right, center-of-mass frame: the bodies approach along one line and leave back to back along another, each with its speed unchanged.](../../../figures/mechanics/newtonian-dynamics/center-of-mass-frame-tracks.svg)

## Slingshots and colliders

**Gravitational slingshot.** A probe passing a planet is so light that the CM frame is practically the planet's own. There the encounter is elastic: the probe arrives and leaves with the same speed. In the Sun's frame the planet moves at $U$, and turning the velocity in the planet's frame changes the speed. In the ideal case the probe meets the planet head-on at speed $v$ and is turned straight back. The relative speed is $v + U$ before and after, and adding the planet's motion gives $v + 2U$. For Jupiter, $U \approx 13\unit{km/s}$. Real flybys turn the probe by less and gain less. Cassini used Venus twice, then the Earth and Jupiter, on its way to Saturn.

**Colliders.** Only $K^*$ is available for creating new particles. When a body hits an equal one at rest, $K^*/K = \mu/m_1 = \frac12$: half the energy is locked in the motion of the center of mass. For particles near the speed of light [special relativity](../../relativity/special-relativity/postulates-of-special-relativity.md) must be used, and the loss is far worse. A proton of $6500\unit{GeV}$ striking a proton at rest has only about $110\unit{GeV}$ available, rest energies included, while two such protons meeting head-on have $13\,000\unit{GeV}$. This is why the highest energies are reached with two opposing beams.

## Common mistakes

- **"The CM frame is where the bodies are at rest."** It is their *total momentum* that is zero. Each body generally moves.
- **Using laboratory angles in the CM frame.** Angles differ between frames. In the example $90^\circ$ became $26.6^\circ$.
- **Forgetting to transform the target.** A target at rest in the laboratory moves at $-\vec v_\text{cm}$ in the CM frame.
- **"The physics depends on the frame."** Kinetic energy does, but the energy *lost* in a collision between two bodies does not, because it depends only on relative velocities.

## Connections

This page builds on the [center of mass](center-of-mass.md) and on [Galilean transformations](../kinematics/galilean-transformations.md). The same separation solves the [two-body problem](../gravitation-and-central-forces/two-body-problem.md), and it simplifies [Rutherford scattering](../gravitation-and-central-forces/rutherford-scattering.md) when the target can recoil.
