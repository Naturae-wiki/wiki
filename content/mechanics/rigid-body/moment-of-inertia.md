---
id: mechanics/rigid-body/moment-of-inertia
title: Moment of inertia
summary: The measure of a body's resistance to changes in rotation about a given axis.
prerequisites: [mechanics/rigid-body/fixed-axis-rotation]
tags: [rigid-body, rotation, inertia]
aliases: ["momento d'inerzia", momento di inerzia]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
references:
  - title: Light and Matter
    author: Benjamin Crowell
    url: https://www.lightandmatter.com/
    license: CC-BY-SA-3.0
    note: "Rotation chapter: moments of inertia of a thin rod (ML^2/12) and of a disk (Mb^2/2) checked."
---

When a rigid body turns about a fixed axis, every particle moves on a circle, and the quantity that plays the role of mass in the rotational laws is the moment of inertia. It depends not only on the total mass, but on how far from the axis that mass sits.

## Definition

Take a body made of particles of mass $m_i$, each at perpendicular distance $r_i$ from a chosen axis. The moment of inertia about that axis is

$$
I = \sum_i m_i r_i^2 \quad\longrightarrow\quad I = \int r^2 \,\dd m = \int \rho\, r^2 \,\dd V ,
$$

where $\rho$ is the mass density and the integral runs over the whole body. Its dimensions are $[M][L]^2$, and the SI unit is $\mathrm{kg\,m^2}$. The value of $I$ changes with the axis, so it must always be quoted together with the axis.

## Why it plays the role of mass

If the body rotates with angular velocity $\omega$ about the axis, particle $i$ has speed $v_i = \omega r_i$. The kinetic energy and the angular momentum component along the axis are then

$$
K = \sum_i \tfrac12 m_i (\omega r_i)^2 = \tfrac12 I\omega^2, \qquad L = \sum_i m_i r_i (\omega r_i) = I\omega .
$$

These mirror $K = \tfrac12 mv^2$ and $p = mv$ with $m \to I$ and $v \to \omega$. Differentiating $L = I\omega$ gives $\tau = I\alpha$, where $\tau$ is the torque about the axis and $\alpha = \dot\omega$. A large $I$ means that a given torque produces a small angular acceleration.

## Standard results and the parallel-axis theorem

For uniform bodies of total mass $M$ the integral can be done in closed form. For a thin rod of length $L$ about a perpendicular axis through its centre,

$$
I = \int_{-L/2}^{L/2} x^2\,\frac{M}{L}\,\dd x = \frac{1}{12}ML^2 ,
$$

and for a solid disk or cylinder of radius $R$ about its symmetry axis, $I = \tfrac12 MR^2$ (sum thin rings of mass $\dd m = \rho\, 2\pi r t\,\dd r$, with $t$ the thickness). A thin ring has $I = MR^2$ and a solid sphere about a diameter has $\tfrac25 MR^2$.

If $I_\text{cm}$ is the moment about an axis through the [centre of mass](../newtonian-dynamics/center-of-mass.md), the moment about a parallel axis at distance $d$ is

$$
I = I_\text{cm} + Md^2 .
$$

This follows by writing each position as the centre-of-mass position plus a displacement from it: the cross term is proportional to $\sum m_i \vec r_i'$, which vanishes by the definition of the centre of mass. The theorem also shows that $I_\text{cm}$ is the smallest moment among all parallel axes.

**Example.** A uniform rod has $M = 2\unit{kg}$ and $L = 1.2\unit{m}$. About its centre, $I_\text{cm} = 2(1.2)^2/12 = 0.24\unit{kg\,m^2}$. About one end, $d = 0.6\unit{m}$, so $I = 0.24 + 2(0.6)^2 = 0.96\unit{kg\,m^2}$, which agrees with the direct integral $\tfrac13 ML^2 = 0.96\unit{kg\,m^2}$. If the rod spins about its end at $\omega = 5\unit{rad/s}$, its kinetic energy is $\tfrac12(0.96)(25) = 12\unit{J}$.

**Check.** Dimensionally, $I\omega^2$ is $[M][L]^2[T]^{-2}$, an energy, as it must be. Limiting case: shrinking the rod to a point ($L \to 0$ at fixed $M$) gives $I_\text{cm} \to 0$, as expected for a point mass on its own axis.
