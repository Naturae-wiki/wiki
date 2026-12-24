---
id: mechanics/rigid-body/torque-free-rigid-body
title: "Torque-free rigid body"
summary: "Free rotation: stability about the principal axes, Poinsot's construction and the tennis racket theorem."
prerequisites: [mechanics/rigid-body/eulers-equations]
tags: [rigid-body, rotation, stability]
references:
  - title: "Explorer 1"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Explorer_1"
    license: "CC-BY-SA-4.0"
    note: "Mass, size, spin rate and the change of rotation axis through energy dissipation in flexible elements."
aliases: [corpo rigido libero, moto alla Poinsot]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Toss a book, let go, and watch it turn. Gravity pulls equally on every kilogram, so about the center of mass it exerts no torque: apart from the air, the book rotates as freely as a satellite. Two quantities are then conserved, the angular momentum and the rotational kinetic energy. One might expect a dull, steady spin, but the book may wobble or even flip over in mid-air. This page explains the free motion through geometry, without solving any differential equation. The two conservation laws confine the motion to certain curves, and the shape of those curves tells which spins are steady, which wobble and which tumble.

## The conservation laws as surfaces

Let $I_1 < I_2 < I_3$ be the principal moments about the center of mass, in $\mathrm{kg\,m^2}$, and $\omega_1, \omega_2, \omega_3$ the components of the angular velocity along the [principal axes](principal-axes-of-inertia.md), in $\mathrm{rad/s}$. The angular momentum has components $L_a = I_a\omega_a$ along these axes. Without torque,

$$
L_1^2 + L_2^2 + L_3^2 = L^2 = \text{const}, \qquad \frac{L_1^2}{I_1} + \frac{L_2^2}{I_2} + \frac{L_3^2}{I_3} = 2K = \text{const} ,
$$

where $K$ is the kinetic energy of rotation. The vector $\vec L$ is fixed in space, but its components along the *body* axes change as the body turns under it. In the space of $(L_1, L_2, L_3)$ the first equation is a sphere, the second an ellipsoid. The tip of $\vec L$ must stay on both, so it runs along a curve where they cross.

The two surfaces meet only if the energy lies in the range

$$
\frac{L^2}{2I_3}\le K\le\frac{L^2}{2I_1} .
$$

For given $L$, rotation about axis 3 has the least energy and rotation about axis 1 the most. At either end the curve shrinks to two opposite points, which are steady spins about that axis in the two senses.

## The intermediate axis theorem

Multiply the energy equation by $I_2$ and subtract it from the first. The second component drops out:

$$
L^2 - 2KI_2 = \frac{I_3 - I_2}{I_3}\,L_3^2 - \frac{I_2 - I_1}{I_1}\,L_1^2 .
$$

Both fractions are positive, so the sign of the left side sorts all the motions into three classes.

- **Positive:** $L_3$ can never be zero. The curve is a closed loop around axis 3.
- **Negative:** $L_1$ can never be zero. The curve is a closed loop around axis 1.
- **Zero:** $L_3 = \pm L_1\sqrt{I_3(I_2 - I_1)/[I_1(I_3 - I_2)]}$. These are two planes, which cut the sphere in two circles crossing at axis 2.

A spin close to axis 1 or axis 3 is on a small loop and stays close to it: these are **stable**. A spin close to axis 2 is on a long curve that leaves the neighbourhood of the axis and reaches the opposite side of the sphere. Rotation about the axis of **intermediate** moment is **unstable**. The rate at which a small error grows follows from [Euler's equations](eulers-equations.md).

![Constant-$L^2$ sphere and constant-energy curves on it: small closed loops around the axes of largest and smallest moment, crossing separatrices through the intermediate axis.](../../../figures/mechanics/rigid-body/intermediate-axis.svg)

This is also called the **tennis racket theorem**. Throw a racket, or a book held shut with a rubber band, spinning about each axis. Spins about the long axis and about the axis perpendicular to the face are steady. A spin about the third axis, in the plane of the face and across the handle, comes with a half twist about the handle. In orbit, where there is time to watch, a spinning wing nut flips over at regular intervals (the *Dzhanibekov effect*). Nothing external turns it, and $\vec L$ never changes.

## Poinsot's construction

The curves above describe $\vec L$ as seen from the body. Louis Poinsot found a picture of the motion as seen from space. Consider the surface made of all vectors $\vec w$, drawn from the center of mass and fixed in the body, that satisfy

$$
I_1w_1^2 + I_2w_2^2 + I_3w_3^2 = 2K .
$$

This is the **inertia ellipsoid**, which turns with the body, and the tip of $\vec\omega$ is always on it. Three facts give the construction.

1. **The tip stays in a fixed plane.** Since $2K = \vec\omega\cdot\vec L$, the component of $\vec\omega$ along the fixed vector $\vec L$ is $2K/L$, a constant. The tip of $\vec\omega$ therefore lies in the **invariable plane**, perpendicular to $\vec L$ at distance $2K/L$ from the center.
2. **The ellipsoid is tangent to that plane.** The normal to the ellipsoid at $\vec\omega$ is the gradient of its equation, with components $2I_a\omega_a = 2L_a$. It is parallel to $\vec L$.
3. **The point of contact is at rest.** It lies on the instantaneous axis of rotation, along $\vec\omega$, so its velocity $\vec\omega\times\vec\omega$ is zero.

Hence a free body moves as if its inertia ellipsoid **rolled without slipping on a fixed plane**, with its center held at a constant height. The contact point draws a curve on the ellipsoid, the *polhode*, and another on the plane, the *herpolhode*. The polhode closes, but the herpolhode in general does not: it winds for ever between two circles, as on the right of the figure.

![Poinsot's construction. Left: section of the inertia ellipsoid of a symmetric body, touching the invariable plane at the tip of the angular velocity $\omega$. The plane is perpendicular to the constant angular momentum $L$, at distance $2K/L$ from the center. Right: path of the contact point on the plane, seen along $L$, for a body with principal moments in the ratio 1:2:3; it stays between two circles (dashed).](../../../figures/mechanics/rigid-body/poinsot-construction.svg)

## Symmetric body: free precession

If $I_1 = I_2$ the ellipsoid is one of revolution. Both curves become circles, and the motion is regular. Seen from the body, $\vec\omega$ goes around the symmetry axis at the rate $\Omega = \omega_3(I_3 - I_1)/I_1$. Seen from space, the symmetry axis goes around $\vec L$ at the rate $L/I_1$, derived in [symmetric top](symmetric-top.md).

**Example: a wobbling plate.** For a thin disc $I_3 = 2I_1$. If the wobble is small, $L\approx I_3\omega_3$, and the axis goes around at $L/I_1\approx2\omega_3$. A plate thrown with a slight wobble at $3$ turns per second wobbles $6$ times per second. The slow rate $\Omega$, seen from the body, is the one observed on the Earth, which is only slightly flattened: a perfectly rigid Earth would give a period of about $305$ days, and the real one shows the Chandler wobble, of about $433$ days.

## Worked example: a satellite that would not stay on its axis

A real body is never perfectly rigid. When it wobbles, its parts flex and turn some rotational energy into heat. No external torque acts, so $L$ stays constant while $K$ decreases. The lowest energy for given $L$ is $L^2/(2I_3)$, so the body drifts towards rotation about the axis of **largest** moment.

Explorer 1, launched in 1958, was a slender body of $14\unit{kg}$, $2.03\unit{m}$ long and $0.152\unit{m}$ in diameter, set spinning at $750$ turns per minute about its long axis, the one of smallest moment. As a rough model, take a uniform cylinder:

$$
I_\text{long} = \tfrac12MR^2 = 0.040\unit{kg\,m^2}, \qquad I_\text{across} = \tfrac14MR^2 + \tfrac1{12}Mh^2 = 4.8\unit{kg\,m^2} ,
$$

a ratio of about $119$. When the spin has passed to a transverse axis at constant $L = I\omega$, the rate is $750/119\approx6.3$ turns per minute. The energy $L^2/(2I)$ has fallen by the same factor, so more than $99\%$ of it has become heat. The satellite did indeed leave its intended spin and begin to precess, because of its flexible parts. Later spin-stabilized satellites were designed with this in mind.

**Check.** For a sphere the ratio is $1$: no axis is preferred and no energy can be lost at constant $L$.

## Common mistakes and limits

- **Thinking that a change of rotation needs a torque.** A torque is needed to change $\vec L$. With $\vec L$ constant, $\vec\omega$ can still move.
- **Saying that the angular momentum flips with the racket.** The body turns over; $\vec L$ keeps its direction in space.
- **Calling the smallest-moment axis safe.** It is stable for a rigid body, but not in the long run for one that dissipates energy.
- **Ignoring the air.** A light, flat object such as a sheet of card feels strong aerodynamic torques, and the free theory fails.

The same geometry, closed loops around stable points separated by curves through an unstable one, appears in the [phase space](../nonlinear-dynamics-and-chaos/phase-space.md) of a pendulum.
