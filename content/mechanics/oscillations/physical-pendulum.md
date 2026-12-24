---
id: mechanics/oscillations/physical-pendulum
title: "Physical pendulum"
summary: "Oscillations of a rigid body about a fixed axis, with the reduced length."
prerequisites: [mechanics/oscillations/simple-pendulum, mechanics/rigid-body/parallel-axis-theorem]
tags: [oscillations, pendulum, rigid-body]
aliases: [pendolo fisico, pendolo composto]
references:
  - title: "Kater's pendulum"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Kater%27s_pendulum"
    license: "CC-BY-SA-4.0"
    note: "History (Kater 1817, Bessel's 1826 simplification) and the principle of the reversible pendulum."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A simple pendulum is a point on a string, and its length is obvious. A swinging signboard, a baseball bat held by the handle or a leg in walking has its mass spread out: which length sets its period? A **physical pendulum** is any rigid body that swings under gravity about a fixed horizontal axis not passing through its center of mass. The picture to keep is that such a body behaves exactly like *some* simple pendulum, whose length is not the distance to the center of mass but always a little more, because the body must also turn as it swings. This page finds that length and shows a surprising symmetry of it, once used to measure gravity with great precision.

## Equation of motion

Let the body have mass $M$ (in $\mathrm{kg}$), let $d$ (in $\mathrm{m}$) be the distance from the pivot $O$ to the center of mass $G$, and let $I$ (in $\mathrm{kg\,m^2}$) be the [moment of inertia](../rigid-body/moment-of-inertia.md) about the pivot axis. Let $\theta$ be the angle between $OG$ and the downward vertical.

Gravity acts as if applied at $G$. Its lever arm about $O$ is $d\sin\theta$ and its torque $-Mgd\sin\theta$, the minus sign because it turns the body back towards $\theta = 0$. The force of the pivot has no torque about $O$. The equation of [rotation about a fixed axis](../rigid-body/fixed-axis-rotation.md) is then

$$
I\ddot\theta = -Mgd\sin\theta .
$$

For small angles, $\sin\theta \approx \theta$ with $\theta$ in radians, and this is the [harmonic oscillator](harmonic-oscillator.md) equation $\ddot\theta = -\omega_0^2\theta$ with

$$
\omega_0 = \sqrt{\frac{Mgd}{I}}, \qquad T = 2\pi\sqrt{\frac{I}{Mgd}} .
$$

## The equivalent length

A [simple pendulum](simple-pendulum.md) of length $L$ obeys $\ddot\theta = -(g/L)\sin\theta$. The equation above is the same, at *every* amplitude, if

$$
L_\text{eq} = \frac{I}{Md} .
$$

This is the **equivalent length**, or reduced length. The [parallel axis theorem](../rigid-body/parallel-axis-theorem.md) gives $I = I_\text{cm} + Md^2$, with $I_\text{cm}$ the moment of inertia about the parallel axis through $G$. Writing $I_\text{cm} = Mk^2$, where $k$ is the **radius of gyration** (a length, not a spring constant),

$$
L_\text{eq} = d + \frac{k^2}{d}, \qquad T = 2\pi\sqrt{\frac{d + k^2/d}{g}} .
$$

The mass has cancelled: only its distribution matters. The extra piece $k^2/d$ is the effect of the body's own rotation, and it is never negative, so $L_\text{eq} \ge d$. The point $C$ on the line $OG$ at distance $L_\text{eq}$ from $O$ is the **centre of oscillation**. It lies beyond $G$, and moves like the bob of the equivalent simple pendulum. It is also the [centre of percussion](../rigid-body/angular-impulse.md), where a blow gives no jolt at the pivot.

## Two pivots with the same period

![Left: a uniform rod 1 m long hung from O, 0.400 m above its center of mass G; the centre of oscillation C is 0.208 m below G. Right: period of the rod against the distance of the pivot from G. Pivots at O and at C give the same period; the shortest period is at $d = k$.](../../../figures/mechanics/oscillations/physical-pendulum-conjugate-pivots.svg)

Hang the body from $C$ instead. The new pivot is at distance $d' = L_\text{eq} - d = k^2/d$ from $G$, so the new equivalent length is

$$
L'_\text{eq} = d' + \frac{k^2}{d'} = \frac{k^2}{d} + d = L_\text{eq} .
$$

The period is the same, and $O$ is now the centre of oscillation. This reversibility was found by Huygens. In other words, for a given length $L$ the equation $d^2 - Ld + k^2 = 0$ has two roots, with sum $L$ and product $k^2$.

The two roots merge when $d = k$. The period is **shortest** there, as the derivative confirms: $\dd L_\text{eq}/\dd d = 1 - k^2/d^2$ vanishes at $d = k$, where $L_\text{eq} = 2k$. On either side it grows. Near $G$ it grows without limit, because gravity has almost no lever arm while the inertia stays finite. The next graph shows the same curve for any body, in units of $k$.

![Period of a physical pendulum as a function of the distance $d$ between pivot and center of mass: it diverges at $d \to 0$ and is minimum at $d = k$, the radius of gyration.](../../../figures/mechanics/oscillations/physical-pendulum-period.svg)

## Worked examples

**Uniform rod**, length $\ell = 1.00\unit{m}$, for which $k^2 = \ell^2/12 = 0.0833\unit{m^2}$, with $g = 9.81\unit{m/s^2}$.

- *Pivot at one end.* $d = \ell/2$, so $L_\text{eq} = \tfrac12\ell + \tfrac16\ell = \tfrac23\ell = 0.667\unit{m}$ and $T = 1.64\unit{s}$.
- *Pivot $0.400\unit{m}$ from the centre.* $k^2/d = 0.208\unit{m}$, $L_\text{eq} = 0.608\unit{m}$ and $T = 1.565\unit{s}$. A pivot $0.208\unit{m}$ from the centre gives the same, as in the figure.
- *Shortest period.* $d = k = 0.289\unit{m}$, $L_\text{eq} = 0.577\unit{m}$, $T = 1.524\unit{s}$.
- *Pivot $0.05\unit{m}$ from the centre.* $T = 2.63\unit{s}$: a short distance, but a slow swing.

**Hoop** of radius $R$ on a nail: $k = R$ and $d = R$, so $L_\text{eq} = 2R$. It swings like a simple pendulum as long as its diameter.

**Clock pendulum**: a rod of $0.30\unit{kg}$ and $1.00\unit{m}$, hung from its end, carrying a disc of $1.00\unit{kg}$ and radius $0.10\unit{m}$ centred $0.90\unit{m}$ below the pivot. Moments of inertia about the pivot add, and so do the products $Md$:

$$
I = \tfrac13(0.30)(1.00)^2 + (1.00)\left[\tfrac12(0.10)^2 + (0.90)^2\right] = 0.915\unit{kg\,m^2},
$$

$$
Md = (0.30)(0.50) + (1.00)(0.90) = 1.05\unit{kg\,m} .
$$

Hence $L_\text{eq} = 0.871\unit{m}$ and $T = 1.873\unit{s}$. Treating it as a point mass at $0.90\unit{m}$ would give $1.903\unit{s}$, wrong by $1.6\,\%$, or more than twenty minutes a day for a clock.

## Measuring gravity: Kater's pendulum

A simple pendulum measures $g$ only as well as its length is known, and the distance to the centre of a real bob is hard to measure. Henry Kater avoided the problem in 1817 with a bar carrying two knife edges facing each other, on opposite sides of the center of mass. It is swung from one, then turned over and swung from the other, and a sliding weight is adjusted until the periods agree. The distance between the edges is then $L_\text{eq}$ itself, and

$$
g = \frac{4\pi^2L_\text{eq}}{T^2},
$$

with no need to know the moment of inertia, or even where $G$ is.

Exact agreement is not necessary, as Bessel showed. For edges at distances $d_1$ and $d_2$ from $G$ the period formula reads $gT_1^2d_1 = 4\pi^2(d_1^2 + k^2)$, and likewise for $d_2$. Subtracting eliminates $k$:

$$
g = 4\pi^2\,\frac{d_1^2 - d_2^2}{T_1^2d_1 - T_2^2d_2} .
$$

For $T_1 = T_2$ and $d_1 \ne d_2$ this returns $4\pi^2(d_1 + d_2)/T^2$, as it should.

## Checks and common mistakes

- **Dimensions.** $I/(Md)$ is $[M][L]^2/([M][L]) = [L]$.
- **Point mass.** For $k \to 0$, $L_\text{eq} \to d$: the simple pendulum. For $d \gg k$ the shape hardly matters either.
- **Using $d$ as the length.** For the rod on its end this gives $1.42\unit{s}$ instead of $1.64\unit{s}$.
- **Using $I_\text{cm}$ in the period.** The body turns about the pivot, so $I$ refers to the pivot.
- **Equal periods by symmetry.** Two pivots at *equal* distances from $G$ always have equal periods, whatever $k$ is. They say nothing about $L_\text{eq}$; Kater's method needs unequal distances.
- **A swinging door is not an example.** Its hinges are vertical, so gravity has no torque about them.

## Limits and connections

The period formula assumes small swings. Since the full equation has the form of a simple pendulum's, the exact corrections of the [large-amplitude pendulum](large-amplitude-pendulum.md) apply unchanged, with $L_\text{eq}$ for the length. Friction at the pivot and air drag add [damping](damped-oscillator.md).

A leg swinging freely from the hip is a rough physical pendulum. Treated as a uniform rod of $0.90\unit{m}$ it has $T = 1.55\unit{s}$, so one forward swing takes about $0.8\unit{s}$, the right order for a step in slow walking. The model ignores the knee and the muscles, but explains why longer legs go with slower strides. If the restoring torque comes from a twisted wire instead of gravity, the body is a [torsion pendulum](torsion-pendulum.md).
