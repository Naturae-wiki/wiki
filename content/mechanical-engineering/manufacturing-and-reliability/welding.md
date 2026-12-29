---
id: mechanical-engineering/manufacturing-and-reliability/welding
title: "Welding"
summary: "Heat input and the heat-affected zone, the main fusion processes, residual stresses, distortion and defects."
prerequisites: [materials-engineering/microstructure-and-metals/heat-treatment-of-steel]
tags: [welding, heat-affected-zone, heat-input, residual-stress, joining]
aliases: ["saldatura", "zona termicamente alterata", "apporto termico"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Heat-affected zone"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Heat-affected_zone
    license: CC-BY-SA-4.0
    note: "Checked: definition of the zone; larger for high heat input and low diffusivity; heat input from V, I and speed S; efficiencies 0.6 (GTAW), 0.8 (SMAW, GMAW), 1.0 (SAW)."
---

To weld two steel plates, an arc melts their edges, usually together with some added metal, and the common pool solidifies into one piece. The joint is a small casting made in place. The metal beside it never melts, but it is heated to a high temperature and cooled within seconds, a [heat treatment](../../materials-engineering/microstructure-and-metals/heat-treatment-of-steel.md) that nobody asked for. Most of the problems of **fusion welding** come from these two facts: a local thermal cycle that changes the metal, and a local expansion that the cold surroundings resist.

## Heat input

An arc with voltage $V$ and current $I$ (rms for alternating current, with $V$ and $I$ nearly in phase) moves along the joint at speed $v$. A fraction $\eta$ of its power enters the metal; the rest goes to radiation, fumes and spatter. The **heat input** is the energy given to a unit length of weld:

$$
q = \frac{\eta VI}{v} .
$$

With $v$ in $\mathrm{mm/s}$ it comes out in $\mathrm{J/mm}$, and it is usually quoted in $\mathrm{kJ/mm}$. Representative values of $\eta$ are given below.

| Process | Electrode and protection | $\eta$ |
|---|---|---|
| Shielded metal arc | consumable rod whose coating gives gas and slag | $0.8$ |
| Gas metal arc (MIG/MAG) | continuous wire, gas from a nozzle | $0.8$ |
| Gas tungsten arc (TIG) | tungsten that does not melt, inert gas, optional filler | $0.6$ |
| Submerged arc | continuous wire under a layer of granular flux | $1.0$ |

The gas or slag protects the pool from the air, which would cause pores and brittle compounds. Laser and electron beams concentrate their power on a very small spot, so they can make deep, narrow welds with little heat. Resistance spot welding needs no arc: a current melts a nugget between two sheets.

## Thermal cycle around the weld

How far does the heat reach? Assume a thick plate, a fast-moving source, constant properties and no latent heat. The heat then spreads mainly sideways from the weld line, as if $q$ had been released at once along a line on the surface. The solution of the [heat equation](../../differential-equations/partial-differential-equations/heat-equation.md) for an instantaneous line source in an infinite solid is $\frac{q}{4\pi kt}e^{-\rho^2/(4\kappa t)}$. At the surface of a half-space the same heat goes into half the volume, so the temperature rise doubles:

$$
T - T_0 = \frac{q}{2\pi k\,t}\;e^{-\rho^2/(4\kappa t)} .
$$

Here $T_0$ is the initial temperature of the plate, $\rho$ the distance from the weld line, $t$ the time since the arc passed, $k$ the thermal conductivity and $\kappa = k/C_v$ the diffusivity, with $C_v$ the heat capacity per unit volume.

**Peak temperature.** The logarithm of the right side is $-\ln t - \rho^2/(4\kappa t)$ plus a constant. Its derivative, $-1/t + \rho^2/(4\kappa t^2)$, vanishes at $t = \rho^2/(4\kappa)$. Substituting,

$$
T_p - T_0 = \frac{2q}{\pi e\,C_v\,\rho^2} .
$$

The peak comes later and is lower further away. The radius heated above a given temperature grows as $\sqrt q$. The part that melts is the **fusion zone**. Around it lies the **heat-affected zone** (HAZ), which did not melt but was hot enough to change its microstructure. In a plain carbon steel we can take its outer limit near $730\unit{°C}$, where austenite starts to form (see the [iron-carbon diagram](../../materials-engineering/microstructure-and-metals/iron-carbon-phase-diagram.md)).

**Cooling time.** Near the weld line the exponential soon approaches $1$, and $t \approx q/[2\pi k(T - T_0)]$. The time spent between $800$ and $500\unit{°C}$, when austenite transforms, is

$$
t_{8/5} = \frac{q}{2\pi k}\left(\frac1{500 - T_0} - \frac1{800 - T_0}\right) ,
$$

with temperatures in $\mathrm{°C}$. A short $t_{8/5}$ means fast cooling and a risk of hard, brittle martensite.

![Left: cross-section of the bead of the worked example, to scale, with the melted zone and the heat-affected zone around it. Right: calculated temperature at three distances from the weld line. At 5.3 mm the peak reaches 1500 °C, at 7.7 mm it reaches 730 °C, and at 12 mm the metal stays near 300 °C or below.](../../../figures/mechanical-engineering/manufacturing-and-reliability/weld-thermal-cycle.svg)

## Worked example

A gas metal arc weld on thick steel uses $V = 25\unit{V}$, $I = 200\unit{A}$ and $v = 5\unit{mm/s}$, with $\eta = 0.8$. Take $T_0 = 20\unit{°C}$, average properties $k = 41\unit{W/(m\,K)}$ and $C_v = 4.5\unit{MJ/(m^3\,K)}$, and melting at $1500\unit{°C}$.

- **Heat input.** $q = 0.8\cdot25\cdot200/5 = 800\unit{J/mm} = 0.80\unit{kJ/mm}$.
- **Fusion zone.** With $q = 8.0\times10^5\unit{J/m}$ and a rise of $1480\unit{K}$, $\rho = 5.3\unit{mm}$.
- **HAZ.** With a rise of $710\unit{K}$, $\rho = 7.7\unit{mm}$. The zone is about $2.4\unit{mm}$ wide.
- **Cooling.** $t_{8/5} = \frac{8.0\times10^5}{2\pi\cdot41}\left(\frac1{480} - \frac1{780}\right) = 2.5\unit{s}$. This is a severe quench, carried out by the cold plate without any water.
- **Preheating to $150\unit{°C}$.** Now $t_{8/5} = 4.1\unit{s}$, about $65\%$ longer. The HAZ widens to $2.9\unit{mm}$.

**Checks.** The units of $q/(C_v\rho^2)$ are $\mathrm{(J/m)/(J\,m^{-3}\,K^{-1}\,m^2) = K}$. For $\kappa \to 0$ the time of the peak goes to infinity, since heat no longer travels.

Whether martensite forms depends also on the composition. A common index is the **carbon equivalent**, in mass per cent:

$$
\mathrm{CE} = \mathrm C + \frac{\mathrm{Mn}}6 + \frac{\mathrm{Cr + Mo + V}}5 + \frac{\mathrm{Ni + Cu}}{15} .
$$

A steel with $0.18\%$ C and $1.4\%$ Mn has $\mathrm{CE} = 0.41\%$. The higher the value, the more a steel needs preheating or more heat input.

## Residual stress and distortion

Heat a strip in the middle of a wide cold plate. It wants to expand by $\alpha\,\Delta T$, with $\alpha$ the [thermal expansion](../../thermodynamics/temperature-and-heat/thermal-expansion.md) coefficient, but the plate prevents it. If the restraint is complete, the strip yields in compression once $E\alpha\,\Delta T = \sigma_Y$. For $E = 210\unit{GPa}$, $\alpha = 12\times10^{-6}\unit{K^{-1}}$ and $\sigma_Y = 355\unit{MPa}$, this happens at $\Delta T = 141\unit{K}$, very little compared with a weld. The hot strip is squeezed plastically and, on cooling, is too short. The plate now stretches it. The result is a **residual stress**: tension along the weld, often close to the yield stress, balanced by compression further away, with no external load.

If the parts are free to move, the same shrinkage appears as **distortion**. Plates shorten, and a weld on one side only pulls them into a V. Clamping reduces distortion but leaves more residual stress. Symmetrical welds, a balanced sequence and no more weld metal than needed reduce the shrinkage itself. Heating the finished part to several hundred degrees relaxes the stress, because the hot metal yields and creeps.

## Defects, mistakes and limits

The main defects are gas **porosity**, trapped **slag**, **lack of fusion** (the pool covered the edge without melting it), **undercut** (a groove at the weld toe), and cracks. *Hot cracks* open during solidification. *Hydrogen cracks* can appear in the HAZ hours or days later, when hydrogen, martensite and tensile stress occur together. That is why electrodes are kept dry, and why inspection may have to wait.

- **"Less heat is always better."** Low heat input gives a narrow HAZ but fast cooling and a higher risk of lack of fusion. Too much heat coarsens the grains and lowers toughness.
- **"The weld metal is the weak point."** Often it is as strong as the plate or stronger. Failure can start in the HAZ or at the toe, where the shape raises the stress.
- **Ignoring residual stress in fatigue.** Tension left at the toe keeps cracks open. Together with the notch at the toe, this makes the [fatigue](../../materials-engineering/mechanical-behaviour/fatigue-of-materials.md) strength much lower than for the plain plate.
- **Using the thick-plate formula for a thin sheet.** When heat reaches the back face, cooling is slower than calculated and depends on the thickness.

The model also ignores latent heat, convection in the pool and the change of properties with temperature, and its semicircular pool is only an average shape. It is reliable for trends more than for tenths of a millimetre. Sizing a joint for a load belongs to [bolted and welded joints](../machine-elements/bolted-and-welded-joints.md), and finding hidden defects to [nondestructive testing](../../materials-engineering/mechanical-behaviour/nondestructive-testing.md). Repeating a tiny weld thousands of times builds a whole part, as in [additive manufacturing](additive-manufacturing.md).
