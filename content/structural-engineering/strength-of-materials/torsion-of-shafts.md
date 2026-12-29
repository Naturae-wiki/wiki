---
id: structural-engineering/strength-of-materials/torsion-of-shafts
title: Torsion of shafts
summary: Shear stress and twist of circular shafts, power transmission, and why thin open sections twist so easily.
prerequisites: [structural-engineering/strength-of-materials/axial-loading, continuum-mechanics/stress-and-constitutive-laws/elastic-moduli]
tags: [torsion, shear-stress, shafts, strength-of-materials]
aliases: [torsione, torsione degli alberi circolari, momento torcente]
references:
  - title: Torsion (mechanics)
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Torsion_(mechanics)
    license: CC-BY-SA-4.0
    note: "Checked: torsion constants of solid and hollow circles, thin rectangles, open sections and closed cells, and the maximum stress of a thin rectangle."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Wring a wet towel: your hands turn in opposite directions, and every slice of the towel turns a little relative to the next. A shaft that carries a motor's torque to a pump is loaded in the same way. Each cross-section tries to slide round on its neighbour, and the material resists by **shear stress**. Two questions matter to the designer: how large is the stress, and how far does one end turn relative to the other? For a circular shaft both answers are simple, and they show at once why drive shafts are often hollow. For other shapes the answers can be very different: cutting a narrow slit along a thin tube barely changes its weight, yet destroys most of its resistance to twisting.

## Twist and shear strain

Take a straight circular shaft along the $x$ axis, of length $L$ and outer radius $R$, with equal and opposite torques $T$ (in $\mathrm{N\,m}$) at its ends. Let $\varphi(x)$ be the angle, in radians, through which the section at $x$ has turned. The rate of twist is $\theta' = \dd\varphi/\dd x$, in $\mathrm{rad/m}$.

A circular shaft looks the same after any rotation about its axis, and also when it is turned end for end with its torques. A section cannot bulge towards one end, because the end-for-end turn would make it bulge the other way under identical loading. For small twist, sections therefore stay plane and turn as rigid discs, and their radii stay straight.

Consider two sections a distance $\dd x$ apart. A point at distance $r$ from the axis moves by $r\,\dd\varphi$ relative to the matching point on the other section. A line that was parallel to the axis is now tilted by the shear strain

$$
\gamma(r) = \frac{r\,\dd\varphi}{\dd x} = r\,\theta' .
$$

This is pure geometry: it holds whatever the material does. The strain is zero on the axis and largest at the surface.

## Stress and torque

Now assume a linear elastic, isotropic material with shear modulus $G$ (in $\mathrm{Pa}$), one of the [elastic moduli](../../continuum-mechanics/stress-and-constitutive-laws/elastic-moduli.md). Then $\tau = G\gamma = Gr\theta'$. The stress on the section points along the circumference, and on a small area $\dd A$ it gives a force $\tau\,\dd A$ with lever arm $r$. The sum of these moments must equal the torque:

$$
T = \int r\,\tau\,\dd A = G\theta'\int r^2\,\dd A = GJ\theta', \qquad J = \int r^2\,\dd A .
$$

Here $J$ (in $\mathrm{m^4}$) is the **polar second moment of area**. Using rings of area $2\pi r\,\dd r$ between the inner radius $R_\text{i}$ and the outer radius $R$,

$$
J = \int_{R_\text{i}}^{R} 2\pi r^3\,\dd r = \frac{\pi}{2}\left(R^4 - R_\text{i}^4\right) .
$$

A solid shaft has $R_\text{i} = 0$. Eliminating $\theta'$, and integrating it along a shaft with constant $T$, $G$ and $J$, gives the two working formulas:

$$
\tau(r) = \frac{T\,r}{J}, \qquad \varphi = \frac{TL}{GJ} .
$$

The second has the same form as the extension $FL/(EA)$ of a bar under [axial loading](axial-loading.md), with torque in place of force and $GJ$, the torsional stiffness of the section, in place of $EA$. For a solid shaft of diameter $d$ the largest stress is $\tau_\text{max} = 16T/(\pi d^3)$.

**Checks.** $Tr/J$ has units $\mathrm{N\,m\cdot m/m^4} = \mathrm{N/m^2}$, a stress. $TL/(GJ)$ has units $\mathrm{N\,m^2/(N\,m^{-2}\,m^4)} = 1$, an angle in radians. For a thin wall of thickness $t$ and mean radius $r_\text{m}$, $J \to 2\pi r_\text{m}^3t$ and $\tau \to T/(2\pi r_\text{m}^2t)$: the force $2\pi r_\text{m}t\,\tau$ acting at the lever arm $r_\text{m}$, as expected.

## Worked example: a drive shaft

A torque turning at angular speed $\omega$ (in $\mathrm{rad/s}$) transmits the power $P = T\omega$. A motor delivers $30\unit{kW}$ at $1500$ revolutions per minute, so $\omega = 2\pi\times 1500/60 = 157.1\unit{rad/s}$ and

$$
T = \frac{P}{\omega} = \frac{30\,000\unit{W}}{157.1\unit{rad/s}} = 191\unit{N\,m} .
$$

The shaft is steel, $L = 1.5\unit{m}$ long, with $G = 80\unit{GPa}$. Compare a solid shaft with a hollow one.

| | Solid, 40 mm | Hollow, 50 mm outside, 40 mm inside |
|---|---|---|
| Area | $1257\unit{mm^2}$ | $707\unit{mm^2}$ |
| $J$ | $2.51\times10^{-7}\unit{m^4}$ | $3.62\times10^{-7}\unit{m^4}$ |
| $\tau_\text{max}$ | $15.2\unit{MPa}$ | $13.2\unit{MPa}$ |
| $\varphi$ | $0.0142\unit{rad} = 0.82^\circ$ | $0.0099\unit{rad} = 0.57^\circ$ |

The hollow shaft uses 56% of the material, yet has a lower peak stress and twists less. The top of the figure shows why: material near the axis carries little stress on a short lever arm, so it contributes little torque.

![Top: shear stress along a vertical diameter of the two shafts of the example, drawn to a common scale. The stress grows in proportion to the distance from the axis. Bottom: shear stress in a closed thin tube and in the same tube with a slit along its length. In the closed tube the stress runs round in one direction; in the slit tube it runs one way in the outer half of the wall and back in the inner half.](../../../figures/structural-engineering/strength-of-materials/shaft-shear-stress-and-slit-tube.svg)

## Why thin open sections twist so easily

A section that is not circular generally **warps**: its points also move along $x$, and $T = GJ\theta'$ with the polar $J$ no longer holds. Take a thin strip of width $b$ along $z$ and thickness $t \ll b$ along $y$. When the section turns by $\varphi = \theta'x$, its points move sideways by $u_y = -\theta'xz$ and $u_z = \theta'xy$, plus an unknown warping $w(y,z)$ along $x$. The two shear stresses on the section are

$$
\tau_{xy} = G\left(\frac{\partial w}{\partial y} - \theta'z\right), \qquad
\tau_{xz} = G\left(\frac{\partial w}{\partial z} + \theta'y\right) .
$$

The broad faces $y = \pm t/2$ are free, so $\tau_{xy} = 0$ there. Since the strip is thin, $\tau_{xy}$ is negligible through the thickness, except near the two narrow edges. Then $\partial w/\partial y = \theta'z$, so $w = \theta'yz$ and

$$
\tau_{xz} = 2G\theta'y .
$$

The stress is opposite on the two sides of the mid-line. To find the torque, equate the work done per unit length, $\tfrac12T\theta'$, to the elastic energy per unit length:

$$
\tfrac12\,T\theta' = \int\frac{\tau_{xz}^2}{2G}\,\dd A = 2G\theta'^2\,b\int_{-t/2}^{t/2}y^2\,\dd y = \frac{G\theta'^2\,b\,t^3}{6} .
$$

Hence

$$
T = G J_\text{t}\,\theta', \quad J_\text{t} = \frac{bt^3}{3}, \qquad
\tau_\text{max} = G\theta't = \frac{3T}{bt^2} .
$$

The **torsion constant** $J_\text{t}$ replaces $J$. For an open section made of thin strips, such as an I-beam or a channel, the values $bt^3/3$ add up approximately.

A tube slit along its length is a bent strip with $b = 2\pi r_\text{m}$. Comparing it with the closed tube,

$$
\frac{J_\text{closed}}{J_\text{open}} = \frac{2\pi r_\text{m}^3t}{\tfrac23\pi r_\text{m}t^3} = 3\left(\frac{r_\text{m}}{t}\right)^2, \qquad
\frac{\tau_\text{open}}{\tau_\text{closed}} = 3\,\frac{r_\text{m}}{t} .
$$

For $r_\text{m} = 24\unit{mm}$ and $t = 2\unit{mm}$ the slit makes the tube **432 times** more flexible, and the stress 36 times larger. In steel, a torque of only $20\unit{N\,m}$ twists the closed tube by $0.082^\circ$ per metre with a stress of $2.8\unit{MPa}$, but the slit one by about $36^\circ$ per metre with $99\unit{MPa}$. The bottom of the figure gives the reason. In the closed tube the shear forces act at the lever arm $r_\text{m}$. In the open one they nearly cancel across the wall, and what remains works with a lever arm of the order of $t$.

## Common mistakes and limits

- **Mixing radius and diameter.** $J = \pi R^4/2 = \pi d^4/32$. For a solid shaft at fixed torque, doubling the diameter divides the stress by 8 and the twist by 16.
- **Degrees in the formula.** $\varphi = TL/(GJ)$ gives radians.
- **Using the polar $J$ for every shape.** It gives the torsional stiffness of circular sections, solid or hollow. For an I-beam it is far too large.
- **Forgetting that power is not torque.** At the same power, a slower shaft carries a larger torque and needs a larger diameter.
- **Ignoring the limits.** The stress formulas assume a linear elastic material. They also fail close to keyways, shoulders and points where the torque is applied, where there are [stress concentrations](stress-concentrations.md). An open section that is prevented from warping, for example by a rigid end plate, is stiffer than $GJ_\text{t}$ suggests.

## Where it leads

Torsion produces shear on the cross-section, but tension and compression on planes at $45^\circ$ to the axis, as [Mohr's circle](mohrs-circle.md) shows. Real shafts usually bend as well as twist, so [shaft design](../../mechanical-engineering/machine-elements/shaft-design.md) combines this stress with the [bending stress](stresses-in-beams.md) through a [yield criterion](yield-criteria.md). A coil [spring](../../mechanical-engineering/machine-elements/helical-springs.md) is mostly a long wire in torsion. The stiffness of closed thin sections is also essential in [aircraft structures](../../aerospace-engineering/flight-mechanics/aircraft-structures-and-flutter.md).
