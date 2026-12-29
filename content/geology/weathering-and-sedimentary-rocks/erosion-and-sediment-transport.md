---
id: geology/weathering-and-sedimentary-rocks/erosion-and-sediment-transport
title: "Erosion and sediment transport"
summary: "Entrainment of grains by flowing water and air, the Shields criterion, settling velocity, bedload and suspended load."
prerequisites: [geology/weathering-and-sedimentary-rocks/mechanical-weathering, fluid-dynamics/viscous-fluids/stokes-flow, fluid-dynamics/viscous-fluids/boundary-layer]
tags: [sediment-transport, erosion, shields-parameter, settling-velocity, rivers]
aliases: ["erosione e trasporto dei sedimenti", "trasporto solido", "parametro di Shields"]
references:
  - title: "Sediment transport"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Sediment_transport
    license: CC-BY-SA-4.0
    note: "Checked: depth-slope product, critical values 0.03, 0.047 and 0.06, Ferguson-Church fall speed, Meyer-Peter and Mueller formula, armouring, bed load share of 5-10%."
  - title: "Shields parameter"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Shields_parameter
    license: CC-BY-SA-4.0
    note: "Checked: definition of the parameter, its meaning as force over weight, and the 1936 publication."
  - title: "Rouse number"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Rouse_number
    license: CC-BY-SA-4.0
    note: "Checked: definition and the ranges for bed load, suspended load and wash load."
  - title: "Hjulström curve"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Hjulstr%C3%B6m_curve
    license: CC-BY-SA-4.0
    note: "Checked: 1935 thesis, higher erosion velocity for cohesive mud, minimum near 0.1 mm, limits of the diagram."
  - title: "Erosion"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Erosion
    license: CC-BY-SA-4.0
    note: "Checked: splash, sheet, rill and gully erosion, splash distances, dominance of floods, erosion rods."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

On most days a mountain stream runs clear over a bed of motionless cobbles. Then a storm comes, the water turns brown and rises, and stones can be heard knocking against each other. The bed was not weak before: the flow was simply below a threshold. Two questions organise the whole subject. Is the flow strong enough to *start* a grain moving? And once it moves, does the grain stay near the bed or travel up in the water? The first compares the push of the flow with the weight of the grain, the second compares the turbulence of the flow with the speed at which the grain falls.

**Erosion** is the removal of rock and soil from a place; [weathering](mechanical-weathering.md) only loosens them. **Sediment transport** is what follows, until the grains settle in **deposition**.

## The force on the bed

A flow acts on its bed through the **bed shear stress** $\tau_b$, the friction force per unit area. In a wide river with steady, uniform flow it follows from a balance of forces. Take a column of water of depth $h$ over one square metre of bed, on a small slope $S$. The component of its weight along the slope is $\rho ghS$. Since the water does not accelerate, the bed must resist with the same force:

$$
\tau_b = \rho ghS .
$$

It is convenient to express this stress as a speed, the **friction velocity** $u_* = \sqrt{\tau_b/\rho}$, which is also the typical size of the turbulent velocity fluctuations near the bed. It measures the shear in the [boundary layer](../../fluid-dynamics/viscous-fluids/boundary-layer.md) and is much smaller than the mean speed.

**Example.** A river with $h = 2.0\unit{m}$ and $S = 5\times10^{-4}$ has $\tau_b = 1000\times9.81\times2.0\times5\times10^{-4} = 9.8\unit{Pa}$ and $u_* = 0.099\unit{m/s}$. With a roughness $n = 0.03$, [Manning's equation](../../structural-engineering/geotechnical-and-hydraulic-engineering/open-channel-flow.md) gives a mean speed of $1.2\unit{m/s}$, twelve times larger.

## The Shields criterion

A grain of diameter $D$ feels a drag proportional to the stress times its area, $\tau_bD^2$. What holds it down is its weight under water, proportional to $(\rho_s - \rho)gD^3$, where $\rho_s$ is the grain density. Their ratio is the **Shields parameter**

$$
\tau_* = \frac{\tau_b}{(\rho_s - \rho)gD}.
$$

It is a pure number. The grain moves when $\tau_*$ exceeds a critical value $\tau_{*c}$. Albert Shields showed in 1936 that $\tau_{*c}$ depends only on the Reynolds number of the grain, $u_*D/\nu$, with $\nu$ the kinematic viscosity. When this is large, as for gravel, $\tau_{*c}$ is nearly constant. Shields found about $0.06$. Later work suggests about $0.03$ for natural beds with mixed sizes, and $0.047$ is also widely used. The spread is real: "the first motion" is not a sharp event.

Solving for the diameter with $\rho_s = 2650\unit{kg/m^3}$, the example river can move grains up to

$$
D = \frac{\tau_b}{\tau_{*c}(\rho_s - \rho)g} = \frac{9.8}{0.03\times1650\times9.81}\unit{m} = 20\unit{mm}
$$

or $10\unit{mm}$ if $\tau_{*c} = 0.06$. The size grows in proportion to $hS$, so a flood twice as deep moves pebbles twice as large.

The same criterion holds in air. There $\rho$ is about 800 times smaller, a much faster flow is needed, and hopping grains knock others loose. These effects are treated in [wind as a geological agent](../geomorphology/aeolian-processes.md).

**Mud is different.** Clay and fine silt stick together, so once settled they resist erosion better than their size suggests. The diagram published by Filip Hjulström in 1935 shows this well: sand near $0.1\unit{mm}$ needs the slowest flow to be eroded, and both finer and coarser beds need more. It uses mean velocity without the depth, so for calculations the Shields criterion has replaced it.

## Settling velocity

A falling grain soon reaches a constant speed $w$. For fine grains [Stokes' law](../../fluid-dynamics/viscous-fluids/stokes-flow.md) gives $w = RgD^2/18\nu$, with $R = (\rho_s - \rho)/\rho = 1.65$. For large grains the drag is turbulent and $w \propto \sqrt{RgD}$. Ferguson and Church joined the two limits in one formula, here for natural sand grains:

$$
w = \frac{RgD^2}{18\nu + \sqrt{0.75\,RgD^3}} .
$$

If $D$ is small the first term below the line wins and Stokes' law returns; if $D$ is large, the second does. With $\nu = 10^{-6}\unit{m^2/s}$:

| Grain | $D$ | $w$ |
|---|---|---|
| clay | $2\unit{\mu m}$ | $3.6\unit{\mu m/s}$ |
| silt | $20\unit{\mu m}$ | $0.35\unit{mm/s}$ |
| fine sand | $0.2\unit{mm}$ | $23\unit{mm/s}$ |
| coarse sand | $1\unit{mm}$ | $0.13\unit{m/s}$ |

Stokes' law alone would give $36\unit{mm/s}$ for the fine sand and an absurd $0.90\unit{m/s}$ for the coarse sand.

## Bed load and suspended load

**Bed load** rolls, slides and hops, touching the bed often. **Suspended load** is held up by turbulence. **Wash load** is so fine that it is mixed through the whole depth and hardly meets the bed. Salts travel invisibly as *dissolved load*.

Suspension is a balance. Grains sink with a flux $wC$, where $C$ is their concentration. Eddies mix upwards from the richer water below with a flux $-K\,\dd C/\dd z$. In steady state

$$
wC + K\frac{\dd C}{\dd z} = 0,\qquad K = \kappa u_*z\left(1 - \frac zh\right),
$$

where $\kappa = 0.4$ is von Kármán's constant and $K$ is the eddy diffusivity implied by a logarithmic velocity profile. Separating variables and integrating from a reference height $a$ gives the **Rouse profile**

$$
\frac{C(z)}{C(a)} = \left(\frac{h - z}{z}\cdot\frac{a}{h - a}\right)^{P},\qquad P = \frac{w}{\kappa u_*}.
$$

The **Rouse number** $P$ decides the mode: roughly, bed load for $P > 2.5$, partly suspended between $1.2$ and $2.5$, fully suspended between $0.8$ and $1.2$, wash load below $0.8$. Note that $P = 2.5$ means simply $w = u_*$. In the example river silt has $P = 0.009$, fine sand $0.59$ and coarse sand $3.2$. The same water carries silt evenly, fine sand mostly in its lower half, and coarse sand along the bed. The limits are only rough: by its number this fine sand would count as wash load, yet it is far from evenly mixed.

![Left: calculated threshold of motion (solid) and settling velocity (dashed) for quartz grains in water, both scales logarithmic. Above the solid line loose grains move; above both lines they go into suspension. The threshold is a fit to laboratory data and ignores the cohesion of mud. The dotted line marks the river of the text. Right: concentration of three grain sizes at each height in that river, relative to the value at 5% of the depth](../../../figures/geology/weathering-and-sedimentary-rocks/threshold-of-motion-and-rouse-profiles.svg)

## How much is carried

For bed load of uniform gravel, the formula of Meyer-Peter and Müller (1948) gives the volume of grains per unit width and time as

$$
q = 8\,(\tau_* - 0.047)^{3/2}\,D\sqrt{RgD}.
$$

Let the bed of the example river be gravel of $10\unit{mm}$. At $h = 2\unit{m}$, $\tau_* = 0.061$ and $q = 5.1\times10^{-5}\unit{m^2/s}$, or $0.14\unit{kg/s}$ of rock for each metre of width. At $h = 3\unit{m}$, $\tau_* = 0.091$ and the load is $0.78\unit{kg/s}$, almost six times more for half as much depth again. Transport near the threshold is so sensitive that floods do most of the work. It also makes predictions poor: an error of a factor of two or more is normal.

Bed load is often quoted as only 5 to 10% of the sediment in a stream, but it builds the bars and shapes the channel, above all in gravel rivers.

## From slopes to streams, and how it is measured

Most grains start on hillsides. Raindrops throw soil particles up to $0.6\unit{m}$ high and $1.5\unit{m}$ sideways (**splash erosion**). Water running over the surface removes thin layers (**sheet erosion**), then gathers in small channels (**rills**) that may grow into **gullies**. Ice, [landslides](../geomorphology/mass-wasting.md) and waves add their share.

Rods driven into a bank show its retreat. Suspended load is found by filtering water samples taken at several depths. Bed load is caught in traps or followed with tagged stones. It is the hardest to measure, because it comes in pulses and mainly in floods.

## Common mistakes and limits

- **"Fast water erodes, slow water deposits."** A steady flow, however fast, can pass on exactly what it receives. Net erosion or deposition depends on whether transport increases or decreases *downstream*.
- **Using mean speed as the threshold.** The same speed gives a different bed stress in shallow and in deep water.
- **Forgetting mixtures.** Fine grains hide between large ones. When they are washed away, the coarse stones left on top form an **armour** that protects the bed.
- **Taking all of $\rho ghS$ as pushing on grains.** Bars and dunes take part of it.

## Connections

Moving sand builds [ripples and dunes](bedforms-and-sedimentary-structures.md), and the sorting described here is preserved in [clastic rocks](clastic-sedimentary-rocks.md). The same stress shapes [river channels](../geomorphology/river-channel-patterns.md), and, over millions of years, [landscapes](../geomorphology/landscape-evolution.md). When the grains are buried, [diagenesis](diagenesis-and-lithification.md) begins.
