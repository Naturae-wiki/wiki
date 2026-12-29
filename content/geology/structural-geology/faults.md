---
id: geology/structural-geology/faults
title: "Faults and Anderson's theory of faulting"
summary: "Normal, reverse, thrust and strike-slip faults, fault rocks and slip indicators, and why the stress state sets the fault type."
prerequisites: [geology/structural-geology/rock-failure-criteria, geology/structural-geology/orientation-of-planes-and-lines]
tags: [structural-geology, faults, stress, rock-friction]
aliases: ["faglie", "teoria di Anderson", "faglia normale, inversa e trascorrente"]
references:
  - title: "Fault (geology)"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Fault_(geology)
    license: CC-BY-SA-4.0
    note: "Checked: hanging wall and footwall, slip, throw and heave, fault types, listric and detachment faults, ramps and flats, classes of fault rock, the 45 degree limit for thrusts."
  - title: "Anderson's theory of faulting"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Anderson%27s_theory_of_faulting
    license: CC-BY-SA-4.0
    note: "Checked: the 1905 date, absence of shear stress at the surface, the three stress regimes, predicted dips of 60, 30 and 90 degrees, oblique faults outside the theory."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A **fault** is a fracture along which the rocks on the two sides have moved past each other. If there has been no noticeable sliding, the fracture is a [joint](joints-and-fractures.md). Faults range from hairlines that shift a pebble by a millimetre to the boundaries between plates. Their great variety hides a simple pattern: most are of three types, each with a preferred slope. In 1905 Ernest Anderson explained why. The ground surface can carry almost no shear stress, so one principal stress must be close to vertical, and there are only three choices for which one it is.

## Describing a fault

The orientation of the fault surface is given by its [strike and dip](orientation-of-planes-and-lines.md). If it is not vertical, the block above it is the **hanging wall** and the block below is the **footwall**. The names come from miners, who walked on one while the other hung over their heads.

The **slip** is the vector that separates two points that were once in contact. Its horizontal and vertical parts have names of their own. For slip $s$ straight down a surface of dip $\delta$,

$$
\text{throw} = s\sin\delta,\qquad \text{heave} = s\cos\delta .
$$

With $s = 100\unit{m}$ and $\delta = 60^\circ$, the throw is $87\unit{m}$ and the heave $50\unit{m}$. If the upper block went down, the crust has become $50\unit{m}$ longer; if it went up, $50\unit{m}$ shorter.

- **Dip-slip faults** move up or down the dip. In a **normal fault** the hanging wall goes down, and the crust is lengthened. In a **reverse fault** it goes up, and the crust is shortened. A reverse fault that dips less than $45^\circ$ is called a **thrust**.
- **Strike-slip faults** move horizontally, usually on steep surfaces. Stand on one side and look across: if the far block moved to the right the fault is *right-lateral* or *dextral*, if to the left *left-lateral* or *sinistral*. The answer is the same from both sides.
- **Oblique-slip faults** combine the two.

Normal faults often come in pairs dipping towards each other, with a sunken block, or *graben*, between them; the raised block between two grabens is a *horst*. Some normal faults flatten with depth and are called *listric*. Thrusts commonly run along a weak layer (a *flat*) and then cut up to a higher one (a *ramp*), carrying old rocks over young ones.

## Anderson's argument

Take compression as positive and call the principal stresses $\sigma_1 \ge \sigma_2 \ge \sigma_3$ ([stress in the crust](stress-in-the-crust.md)). Air and water exert almost no shear force on the ground. A plane without shear stress is a principal plane, so near level ground one principal stress is vertical and the other two are horizontal.

Next, how does a new fault lie with respect to these axes? The Mohr-Coulomb criterion for [rock failure](rock-failure-criteria.md) says that sliding begins on the planes where shear stress $\tau$ first reaches cohesion plus $\mu\sigma_n'$, with $\mu = \tan\varphi$ and $\sigma_n'$ the effective normal stress. Those planes contain $\sigma_2$ and make an angle

$$
\theta = 45^\circ - \frac\varphi2
$$

with $\sigma_1$. The shear stress alone is largest at $45^\circ$, but a plane closer to $\sigma_1$ is pressed together less, and the compromise lies in between. For a typical $\mu = 0.6$, $\varphi = 31.0^\circ$ and $\theta = 29.5^\circ$. Two such *conjugate* planes exist, one on each side of $\sigma_1$. Now combine this with the three choices.

| Vertical stress | Fault type | Predicted dip | Horizontal strain |
|---|---|---|---|
| $\sigma_1$ | normal | $90^\circ - 29.5^\circ \approx 60^\circ$ | extension |
| $\sigma_3$ | reverse (thrust) | $29.5^\circ \approx 30^\circ$ | shortening |
| $\sigma_2$ | strike-slip | $90^\circ$ | one of each |

![Anderson's three cases, drawn for a friction coefficient of 0.6; thick bands are marker layers, or fences on the map, cut by the fault. Left: normal fault, with the largest stress vertical. Centre: thrust, with the smallest stress vertical. Right: map of a right-lateral strike-slip fault at 30 degrees to the largest stress; here the intermediate stress is vertical. The mirror-image fault is equally likely in every case](../../../figures/geology/structural-geology/anderson-fault-types.svg)

## How much stress each type needs

Suppose that the crust is already cracked, so that cohesion can be ignored and it slides when the ratio of effective stresses reaches

$$
q = \frac{\sigma_1'}{\sigma_3'} = \left(\sqrt{\mu^2+1}+\mu\right)^2 = 3.12\qquad(\mu = 0.6).
$$

At a depth of $10\unit{km}$, with rock density $2700\unit{kg/m^3}$, the vertical stress is $\sigma_v = \rho gz = 265\unit{MPa}$. Water connected to the surface has a pressure of $98\unit{MPa}$, which leaves $\sigma_v' = 167\unit{MPa}$. The differential stress $\sigma_1 - \sigma_3$ at slip is then:

- **normal**, $\sigma_1' = \sigma_v'$: $\ \sigma_v'(1 - 1/q) = 113\unit{MPa}$;
- **reverse**, $\sigma_3' = \sigma_v'$: $\ \sigma_v'(q - 1) = 353\unit{MPa}$;
- **strike-slip**, with $\sigma_v'$ halfway between the other two: $\ 2\sigma_v'(q-1)/(q+1) = 172\unit{MPa}$.

The crust is thus about three times easier to pull apart than to push together, exactly by the factor $q$. If the fluid pressure rises, $\sigma_v'$ falls, and all three values fall in proportion. This is one explanation of how thin, wide thrust sheets can move without being crushed.

## Old faults and awkward angles

Most slip uses faults that exist already, and these need not have the ideal angle. Let a cohesionless plane contain $\sigma_2$ and make an angle $\theta$ with $\sigma_1$. Resolving the stresses gives $\sigma_n' = \sigma_1'\sin^2\theta + \sigma_3'\cos^2\theta$ and $\tau = (\sigma_1' - \sigma_3')\sin\theta\cos\theta$. Set $\tau = \mu\sigma_n'$, collect terms and divide by $\sin\theta\cos\theta$:

$$
\frac{\sigma_1'}{\sigma_3'} = \frac{1 + \mu\cot\theta}{1 - \mu\tan\theta} .
$$

![Ratio of the largest to the smallest effective stress needed for slip on an existing fault, against the angle between the fault and the largest stress, for a friction coefficient of 0.6. The curve is flat around its minimum at 29.5 degrees and rises without limit towards 59 degrees](../../../figures/geology/structural-geology/fault-reactivation-ratio.svg)

The minimum, $3.12$, is at $29.5^\circ$, but the curve is flat: at $45^\circ$ the ratio is only $4.0$. So old faults are often reactivated, even in the opposite sense when stretching gives way to shortening. The denominator vanishes at $\tan\theta = 1/\mu$, that is $\theta = 59^\circ$. Beyond this angle friction locks the fault, unless fluid pressure exceeds $\sigma_3$.

This leads to a real puzzle. With $\sigma_1$ vertical, a normal fault dipping $30^\circ$ has $\theta = 60^\circ$ and should be locked. Yet large, gently dipping normal faults, called *detachments*, are found in strongly stretched regions. They may contain weak clay minerals, have had high fluid pressure, have rotated after forming steeply, or have moved in a rotated stress field. The question is not settled, and different faults may have different answers.

## Fault rocks and the sense of slip

Movement grinds and changes the rock along the fault. The product depends largely on depth and temperature, that is, on [brittle or ductile](brittle-and-ductile-deformation.md) behaviour.

- **Fault breccia**: angular fragments, with more than $30\%$ of the rock in pieces visible to the eye.
- **Fault gouge**: fine, loose, clay-rich powder with fewer visible fragments.
- **Cataclasite**: crushed but cohesive rock with little or no layering.
- **Mylonite**: cohesive, fine-grained and strongly layered, formed by ductile flow at depth.
- **Pseudotachylyte**: dark, glassy veins, probably formed only at the speed of earthquakes, when friction melts the rock.

To find the direction of movement, geologists look for grooves and scratches (*slickenlines*) on polished surfaces, mineral fibres grown in small steps, and beds bent by drag. Grooves show the line of the latest slip. The full vector requires a *piercing point*: a line, such as the edge of a channel, cut by the fault and found on both sides.

## Common mistakes and limits

- **Confusing separation with slip.** Beds displaced on a [map](../field-methods/geological-maps.md) may look shifted sideways although the movement was vertical.
- **Judging the type from the dip.** A dip of $60^\circ$ suggests a normal fault, but only the relative movement proves it. Beds and faults can also be tilted later.
- **"Normal means usual."** The name comes from English coal mines, where such faults were common.
- **"Normal faults need tension."** In the example, $\sigma_3'$ is $53\unit{MPa}$ of compression. The horizontal push is merely smaller than the vertical one.
- **Applying Anderson everywhere.** He assumes uniform rock, new faults and level ground. Layering, old weaknesses, topography and changing stress at depth all break these conditions, and oblique slip lies outside the theory.

## Connections

[Earthquake seismology](../../geophysics/solid-earth/earthquake-seismology.md) measures slip during sudden movement and recognises the three types from the first motion of the ground. Normal faults build [continental rifts](../tectonics-and-mountain-building/continental-rifting.md), thrusts build [mountain belts](../tectonics-and-mountain-building/orogeny.md), and thrust ramps bend the layers above them into [folds](folds.md).
