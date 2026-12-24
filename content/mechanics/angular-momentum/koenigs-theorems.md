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
  - title: "König's theorem (kinetics)"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/K%C3%B6nig%27s_theorem_(kinetics)"
    license: "CC-BY-SA-4.0"
    note: "Origin of the name and statement of both parts, with the angular momentum listed first."
aliases: [teoremi di König]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A hammer thrown across a field flies and spins at the same time. How much of its kinetic energy belongs to the flight, and how much to the spin? In general such a question has no clean answer: the kinetic energy is quadratic in the velocities, and a sum of two motions gives mixed terms. **Koenig's theorems** (after Samuel König; also written König) say that one choice makes the mixed terms vanish. If the motion is split into that *of* the [center of mass](../newtonian-dynamics/center-of-mass.md) and that *about* it, then the kinetic energy and the angular momentum are both the plain sum of the two parts. Books differ on which of the two statements they call the first.

## Setting up

Take particles with masses $m_i$, in $\mathrm{kg}$, total mass $M$, at positions $\vec r_i$, in $\mathrm{m}$, from a fixed point $O$ and with velocities $\vec v_i$, in $\mathrm{m/s}$. Let $\vec r_\text{cm}$ and $\vec v_\text{cm}$ belong to the center of mass, and write

$$
\vec r_i = \vec r_\text{cm} + \vec r_i^{\,*}, \qquad \vec v_i = \vec v_\text{cm} + \vec v_i^{\,*} .
$$

The starred quantities are measured in the [center-of-mass frame](../newtonian-dynamics/center-of-mass-frame.md), which moves with the center of mass and does *not* rotate. By definition $M\vec r_\text{cm} = \sum_i m_i\vec r_i$. Hence

$$
\sum_i m_i\vec r_i^{\,*} = \sum_i m_i\vec r_i - M\vec r_\text{cm} = \vec 0, \qquad \sum_i m_i\vec v_i^{\,*} = \vec 0 ,
$$

where the second follows from the first by differentiation. These two sums do all the work below.

## First theorem: kinetic energy

Insert the velocities in $K = \sum_i\frac12m_iv_i^2$, in joules, and expand the square:

$$
K = \sum_i\tfrac12 m_i\,|\vec v_\text{cm} + \vec v_i^{\,*}|^2 = \tfrac12 Mv_\text{cm}^2 + \vec v_\text{cm}\cdot\sum_i m_i\vec v_i^{\,*} + \sum_i\tfrac12 m_iv_i^{*2} .
$$

The middle term contains the total momentum in the center-of-mass frame, which is zero. Therefore

$$
K = \tfrac12 M v_\text{cm}^2 + K^* , \qquad K^* = \sum_i\tfrac12m_iv_i^{*2} .
$$

**The kinetic energy is that of the whole mass moving with the center of mass, plus the kinetic energy measured in the center-of-mass frame.**

## Second theorem: angular momentum

Do the same with the [angular momentum](angular-momentum.md) about $O$, in $\mathrm{kg\,m^2/s}$:

$$
\vec L_O = \sum_i m_i(\vec r_\text{cm} + \vec r_i^{\,*})\times(\vec v_\text{cm} + \vec v_i^{\,*}) .
$$

There are four products. Factors that are the same for all particles can be taken out of the sums:

- $\sum_i m_i\,\vec r_\text{cm}\times\vec v_\text{cm} = \vec r_\text{cm}\times M\vec v_\text{cm}$;
- $\sum_i m_i\,\vec r_\text{cm}\times\vec v_i^{\,*} = \vec r_\text{cm}\times\sum_im_i\vec v_i^{\,*} = \vec 0$;
- $\sum_i m_i\,\vec r_i^{\,*}\times\vec v_\text{cm} = \left(\sum_im_i\vec r_i^{\,*}\right)\times\vec v_\text{cm} = \vec 0$;
- $\sum_i m_i\,\vec r_i^{\,*}\times\vec v_i^{\,*} = \vec L^*$.

What is left is

$$
\vec L_O = \vec r_\text{cm}\times M\vec v_\text{cm} + \vec L^* .
$$

**The angular momentum about $O$ is that of the whole mass concentrated at the center of mass, plus the angular momentum about the center of mass.** The first part, often called orbital, depends on the choice of $O$. The second, the *spin* of the system, does not.

## Worked example: a dumbbell in flight

Two balls of $1.0$ and $3.0\unit{kg}$ are joined by a light rod $0.80\unit{m}$ long. The center of mass divides the rod in inverse ratio to the masses: it is $0.60\unit{m}$ from the light ball and $0.20\unit{m}$ from the heavy one. The dumbbell flies horizontally with $v_\text{cm} = 4.0\unit{m/s}$ and turns counterclockwise at $\omega = 5.0\unit{rad/s}$. At a certain instant the rod is vertical, with the light ball on top, and the center of mass is $1.5\unit{m}$ above a point $O$ on the ground.

*Velocities.* In the center-of-mass frame the light ball moves backwards at $5.0\times0.60 = 3.0\unit{m/s}$ and the heavy one forwards at $5.0\times0.20 = 1.0\unit{m/s}$. Adding $4.0\unit{m/s}$, the actual velocities are $1.0$ and $5.0\unit{m/s}$.

*Energy.* Directly, $K = \frac12\times1.0\times1.0^2 + \frac12\times3.0\times5.0^2 = 0.5 + 37.5 = 38\unit{J}$. With the theorem, $\frac12\times4.0\times4.0^2 = 32\unit{J}$ for the center of mass and $K^* = \frac12\times1.0\times3.0^2 + \frac12\times3.0\times1.0^2 = 6\unit{J}$. The sum is $38\unit{J}$.

*Angular momentum.* The balls are at heights $2.1$ and $1.3\unit{m}$ and move to the right, which is clockwise about $O$ and counts as negative: $L_O = -(1.0\times2.1\times1.0 + 3.0\times1.3\times5.0) = -21.6\unit{kg\,m^2/s}$. The center of mass alone gives $-4.0\times1.5\times4.0 = -24.0$, and the spin is $L^* = 1.0\times0.60\times3.0 + 3.0\times0.20\times1.0 = +2.4\unit{kg\,m^2/s}$. The sum is $-21.6$ again.

![The dumbbell at the instant of the example (the height above $O$ is not to scale). Left: the actual velocities. Center: every particle moving with the center of mass. Right: the velocities about the center of mass. In each row below, the first number is the sum of the other two, for the kinetic energy and for the angular momentum about $O$.](../../../figures/mechanics/angular-momentum/koenig-decomposition.svg)

The energy of the light ball alone does not split this way: $0.5\unit{J}$ is not $8 + 4.5\unit{J}$. The theorem is about the total, in which the mixed terms of the two balls, $-12$ and $+12\unit{J}$, cancel.

## Only the center of mass will do

Repeat the first calculation with any other point $A$, moving at $\vec v_A$, and velocities $\vec v_i - \vec v_A$ relative to it. The mixed term is

$$
\vec v_A\cdot\sum_im_i(\vec v_i - \vec v_A) = M\,\vec v_A\cdot(\vec v_\text{cm} - \vec v_A) ,
$$

in general not zero. There are two useful consequences.

- **Smallest kinetic energy.** Since $\frac12Mv_\text{cm}^2\ge0$, no frame in uniform motion shows less kinetic energy than the center-of-mass frame.
- **Parallel axes.** If a [rigid body](../rigid-body/rigid-body-kinematics.md) turns at $\omega$ about a fixed axis at distance $d$ from its center of mass, then $v_\text{cm} = \omega d$ and $K = \frac12M\omega^2d^2 + \frac12I_\text{cm}\omega^2$. This must equal $\frac12I\omega^2$, so $I = I_\text{cm} + Md^2$: the [parallel axis theorem](../rigid-body/parallel-axis-theorem.md) is the energy theorem in disguise. Here $I$ and $I_\text{cm}$ are moments of inertia, in $\mathrm{kg\,m^2}$.

## Where they are used

- **Rolling.** A wheel of radius $R$ rolling at speed $v$ has $K = \frac12Mv^2 + \frac12I_\text{cm}\omega^2$ with $\omega = v/R$ ([rolling motion](../rigid-body/rolling-motion.md)).
- **Collisions.** In an isolated system $\frac12Mv_\text{cm}^2$ is fixed by the conservation of momentum, so only $K^*$ can become heat or deformation ([inelastic collisions](../newtonian-dynamics/inelastic-collisions.md)).
- **Two bodies.** With the [reduced mass](../gravitation-and-central-forces/reduced-mass.md) $\mu = m_1m_2/(m_1 + m_2)$, the internal parts are $K^* = \frac12\mu v_\text{rel}^2$ and $\vec L^* = \mu\,\vec r_\text{rel}\times\vec v_\text{rel}$. **Check** with the dumbbell: $\mu = 0.75\unit{kg}$ and $v_\text{rel} = 4.0\unit{m/s}$, so $K^* = 6\unit{J}$ and $L^* = 0.75\times0.80\times4.0 = 2.4\unit{kg\,m^2/s}$.
- **Gases.** The random motion of the molecules is $K^*$. A bottle of gas on a moving train has more kinetic energy, but it is no hotter.

## Common mistakes

- **Adding the rotation about a pivot to the translation.** Use $\frac12I\omega^2$ about a fixed axis, *or* $\frac12Mv_\text{cm}^2 + \frac12I_\text{cm}\omega^2$. Mixing them counts part of the energy twice.
- **Taking $K^*$ to be rotation only.** It includes every motion relative to the center of mass: vibration, expansion, random motion. It equals $\frac12I_\text{cm}\omega^2$ only for a rigid body.
- **Using a rotating frame.** The starred velocities refer to axes of fixed direction. In axes turning with the body they would all be zero.
- **"No rotation, no angular momentum."** When all particles have the same velocity, $\vec L^* = \vec 0$, but the orbital part of $\vec L_O$ need not be zero.

## Connections

The theorems rest only on the definition of the center of mass, not on any law of force, so they hold at every instant for any system in Newtonian mechanics. Together with the [angular momentum theorem for systems](angular-momentum-of-a-system.md) they separate the motion of any rigid body into a translation and a rotation. The rotational part is taken up in [rotational kinetic energy](../rigid-body/rotational-kinetic-energy.md) and in the [inertia tensor](../rigid-body/inertia-tensor.md).
