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

Hold a long stick by its middle and twist it back and forth; then hold it by one end and try again. The stick is the same, its mass is the same, and yet the second case is much harder. What resists a change of rotation is not mass alone but mass weighted by its distance from the axis, and the distance counts squared. The **moment of inertia** is the number that measures this. It plays for rotation about an axis the part that mass plays for motion along a line, with one important difference: a body has one mass, but a different moment of inertia for every axis.

## Definition

Take a body made of particles of mass $m_i$, each at perpendicular distance $r_i$ from a chosen axis. The moment of inertia about that axis is

$$
I = \sum_i m_i r_i^2 \quad\longrightarrow\quad I = \int r^2 \,\dd m = \int \rho\, r^2 \,\dd V ,
$$

where, for a continuous body, $\rho$ is the mass density in $\mathrm{kg/m^3}$ and the integral runs over the whole volume. The dimensions are $[M][L]^2$ and the SI unit is $\mathrm{kg\,m^2}$.

Three properties follow at once from the definition.

- **It is never negative**, and it vanishes only if all the mass lies on the axis.
- **It is additive.** The moment of a body made of parts is the sum of the moments of the parts, all about the same axis. A hole can be treated as a part to subtract.
- **It ignores position along the axis.** Sliding mass parallel to the axis changes no $r_i$. A long cylinder and a flat disc with the same mass and radius have the same moment about their symmetry axis.

## Why it plays the role of mass

If the body rotates with angular velocity $\omega$ about the axis, particle $i$ moves on a circle with speed $v_i = \omega r_i$. The kinetic energy and the angular momentum along the axis are then

$$
K = \sum_i \tfrac12 m_i (\omega r_i)^2 = \tfrac12 I\omega^2, \qquad L = \sum_i m_i r_i (\omega r_i) = I\omega .
$$

These mirror $K = \tfrac12 mv^2$ and $p = mv$ with $m \to I$ and $v \to \omega$. The formulas also show where the square comes from. In $L$, one factor $r_i$ comes from the speed and the other from the lever arm of the momentum; in $K$, both come from the speed squared.

Differentiating $L = I\omega$ gives $\tau = I\alpha$, where $\tau$ is the torque about the axis in $\mathrm{N\,m}$ and $\alpha = \dot\omega$ is the angular acceleration ([rotation about a fixed axis](fixed-axis-rotation.md)). A large $I$ means that a given torque produces a small angular acceleration.

## Worked example: the same rod, two axes

Take a uniform thin rod of mass $M$ and length $L$, turning about an axis perpendicular to it. Its mass per unit length is $\lambda = M/L$, so a piece of length $\dd x$ at distance $r$ from the axis contributes $\lambda r^2\,\dd x$. With the axis through the centre,

$$
I = \int_{-L/2}^{L/2} \frac{M}{L}\,x^2\,\dd x = \frac{M}{L}\cdot\frac{2}{3}\left(\frac L2\right)^3 = \frac{1}{12}ML^2 ,
$$

and with the axis through one end,

$$
I = \int_0^L \frac{M}{L}\,x^2\,\dd x = \frac{1}{3}ML^2 ,
$$

four times as much. For $M = 2.0\unit{kg}$ and $L = 1.2\unit{m}$ the two values are $0.24\unit{kg\,m^2}$ and $0.96\unit{kg\,m^2}$. In the figure each is the area under the curve $\lambda r^2$. Moving the axis to the end puts half of the rod further away than any part of it was before, and the square makes that half dominate.

![Contribution of each piece of a uniform rod (2.0 kg, 1.2 m) to the moment of inertia, $\lambda r^2$, for an axis through the centre and for an axis through one end. The shaded area is the moment of inertia: 0.24 and 0.96 kg m² for the same rod.](../../../figures/mechanics/rigid-body/rod-inertia-as-area.svg)

What does the difference mean in practice? A torque of $0.48\unit{N\,m}$ gives the rod an angular acceleration of $0.48/0.24 = 2.0\unit{rad/s^2}$ about its centre, but only $0.50\unit{rad/s^2}$ about its end. Spinning at $5.0\unit{rad/s}$ about the end, the rod has kinetic energy $\tfrac12(0.96)(5.0)^2 = 12\unit{J}$; at the same rate about the centre, $3.0\unit{J}$.

## Building up from rings

In a thin ring of radius $R$ all the mass is at the same distance from the symmetry axis, so no integration is needed: $I = MR^2$. A disc or solid cylinder is a set of nested rings. With thickness $t$, the ring between $r$ and $r + \dd r$ has mass $\dd m = \rho\,t\,2\pi r\,\dd r$, and

$$
I = \int_0^R r^2\,\rho t\,2\pi r\,\dd r = \tfrac12\pi\rho t R^4 = \tfrac12MR^2, \qquad\text{since } M = \rho t\,\pi R^2 .
$$

Additivity then gives the thick ring with inner radius $R_1$ and outer radius $R_2$, as a disc minus a smaller disc:

$$
I = \tfrac12\pi\rho t\,(R_2^4 - R_1^4) = \tfrac12\pi\rho t\,(R_2^2 - R_1^2)(R_2^2 + R_1^2) = \tfrac12M(R_1^2 + R_2^2) .
$$

The *plus* sign often surprises. At fixed mass, a hole pushes the material outwards and the moment grows. With $M = 3.0\unit{kg}$, $R_1 = 0.10\unit{m}$ and $R_2 = 0.20\unit{m}$, it is $0.075\unit{kg\,m^2}$, against $0.060\unit{kg\,m^2}$ for a full disc of the same mass and outer radius. Other shapes, including the solid sphere with $\tfrac25MR^2$, are worked out in [moments of inertia of common bodies](moments-of-inertia-of-common-bodies.md).

## Checks

- **Dimensions.** $I\omega^2$ is $[M][L]^2[T]^{-2}$, an energy, as it must be.
- **Limits of the thick ring.** $R_1\to0$ gives the disc, $\tfrac12MR_2^2$; $R_1\to R_2$ gives the thin ring, $MR_2^2$.
- **Bounds.** If all the mass lies between distances $r_\text{min}$ and $r_\text{max}$ from the axis, then $Mr_\text{min}^2 \le I \le Mr_\text{max}^2$. This catches many slips: no body of mass $M$ that fits within $R$ of the axis can have $I > MR^2$.
- **Scaling.** Doubling every length of a solid body, at the same density, multiplies its mass by $8$ and its moment of inertia by $8\times4 = 32$.

## Common mistakes and limits

- **Quoting $I$ without its axis.** The number has no meaning alone.
- **Putting all the mass at the [centre of mass](../newtonian-dynamics/center-of-mass.md).** A wheel on its axle would then have $I = 0$. The contribution of the spread of mass about the centre of mass must be added, as the [parallel axis theorem](parallel-axis-theorem.md) says.
- **Using the distance from a point.** In $r_i^2$ the distance is measured perpendicular to the axis.
- **Adding moments about different axes.** Bring all parts to one axis first.
- **Expecting one number to be enough for free rotation.** When the direction of the axis can change, the single number is replaced by the [inertia tensor](inertia-tensor.md). The number for a given axis is one component of it.
- **Forgetting that $I$ is constant only for a rigid body** and an axis fixed in it. A diver who tucks in the legs reduces $I$ and spins faster.

## Connections

The definition arises in the study of [fixed-axis rotation](fixed-axis-rotation.md). Two theorems save integrals: the [parallel axis theorem](parallel-axis-theorem.md), for shifted axes, and the [perpendicular axis theorem](perpendicular-axis-theorem.md), for flat bodies. The moment of inertia then enters [rotational kinetic energy](rotational-kinetic-energy.md), [rolling motion](rolling-motion.md) and the period of the [physical pendulum](../oscillations/physical-pendulum.md).
