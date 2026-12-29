---
id: structural-engineering/geotechnical-and-hydraulic-engineering/effective-stress
title: "Effective stress in soils"
summary: "Terzaghi's principle that grains carry what water pressure does not, and why quicksand forms."
prerequisites: [structural-engineering/geotechnical-and-hydraulic-engineering/soil-phase-relations, fluid-dynamics/fluid-statics/hydrostatic-pressure]
tags: [soil-mechanics, effective-stress, pore-pressure, quicksand]
aliases: [tensioni efficaci, principio delle tensioni efficaci, pressione efficace]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Effective stress"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Effective_stress
    license: CC-BY-SA-4.0
    note: "Checked in words: effective stress is the part carried by the skeleton, found from total stress and pore pressure; Terzaghi 1925; quicksand; limits in partly saturated soils."
---

Put a layer of sand in a tank and cover it with water. Now add another ten metres of water on top. The sand carries a much larger load, yet it does not compact and does not become stronger. Put a load of the same weight on the sand as steel plates with holes for the water, and it does compact. The difference is who carries the load. Extra water raises the pressure in the pores by as much as it raises the load, so the grains are pressed together no harder than before. The plates rest on the grains. A saturated soil shares its load between a **skeleton** of touching grains and the **pore water**, and it is the share of the skeleton that controls how the soil deforms and when it fails.

## Terzaghi's principle

On this page, as is usual in soil mechanics, **compression is positive**. Consider a plane inside a saturated soil.

- The **total stress** $\sigma$ is the whole normal force on the plane divided by its whole area, grains and pores together.
- The **pore pressure** $u$ is the pressure of the water in the voids, measured from atmospheric pressure.
- The **effective stress** $\sigma'$ is defined by

$$
\sigma' = \sigma - u .
$$

All three are in $\mathrm{kPa}$, that is $\mathrm{kN/m^2}$. The definition is only a subtraction. The physical content, proposed by Terzaghi in 1925, is the **principle of effective stress**: the changes of volume and the shear strength of a saturated soil depend on $\sigma'$, not on $\sigma$ and $u$ separately. Water at rest cannot carry shear, so shear stresses belong wholly to the skeleton: $\tau' = \tau$.

## Where the formula comes from

Draw a slightly wavy surface that runs through the contacts between grains and cuts no grain. Its projected area is $A$. The contacts occupy an area $A_c$, and the water presses on the rest, $A - A_c$. Let $N$ be the sum of the contact forces normal to the plane. Equilibrium requires

$$
\sigma A = N + u\,(A - A_c) .
$$

Divide by $A$ and write $a = A_c/A$ for the contact fraction:

$$
\sigma = \frac{N}{A} + u\,(1 - a) .
$$

Grains of sand or silt touch at very small areas, so $a \ll 1$ at ordinary engineering stresses, and $\sigma - u \approx N/A$. The effective stress is therefore close to the contact force per unit of **total** area. It is not the stress at a contact point, which is $N/A_c$ and is far larger. In clays, electrical forces act between particles that may not touch, and this picture is weaker. There the principle rests mainly on experiments.

## Stress at depth

Under level ground, a column of soil of unit area is held up by the plane at its base. The total vertical stress is the weight of everything above. For layers of thickness $h_k$ and [unit weight](soil-phase-relations.md) $\gamma_k$,

$$
\sigma_v = \sum_k \gamma_k h_k .
$$

If the water is at rest, the pore pressure at a depth $z_w$ below the water table is the [hydrostatic pressure](../../fluid-dynamics/fluid-statics/hydrostatic-pressure.md) $u = \gamma_w z_w$, with $\gamma_w = 9.81\unit{kN/m^3}$. It does not depend on the shape of the pores, provided they are connected.

Below the water table, one more metre of depth adds $\gamma_\text{sat}$ to $\sigma_v$ and $\gamma_w$ to $u$. So $\sigma'_v$ grows by the difference, the **buoyant unit weight**

$$
\gamma' = \gamma_\text{sat} - \gamma_w .
$$

**Worked example.** A sand has $\gamma = 17\unit{kN/m^3}$ above a water table at $3\unit{m}$ and $\gamma_\text{sat} = 20\unit{kN/m^3}$ below it. Capillary effects are neglected. At a depth of $8\unit{m}$:

$$
\sigma_v = 17 \times 3 + 20 \times 5 = 151\unit{kPa}, \qquad u = 9.81 \times 5 = 49.05\unit{kPa}, \qquad \sigma'_v = 101.95\unit{kPa} .
$$

The direct route agrees: $17 \times 3 + (20 - 9.81)\times 5 = 101.95\unit{kPa}$. The left panel of the figure shows the three profiles.

Now let pumping lower the water table by $2\unit{m}$, and suppose for simplicity that the drained sand keeps its $20\unit{kN/m^3}$. The total stress at $8\unit{m}$ is still $151\unit{kPa}$, but $u$ falls to $9.81 \times 3 = 29.4\unit{kPa}$, so $\sigma'_v$ rises by $19.6\unit{kPa}$ to $121.6\unit{kPa}$. Nothing was built on the ground, yet the skeleton is pressed harder and the soil settles. This is one way in which pumping groundwater causes subsidence.

![Left: total stress, pore pressure and effective stress in the worked example. Above the water table, total and effective stress coincide. Right: effective stress in 2 m of saturated sand with upward flow, for three hydraulic gradients i. Near i = 1 it almost vanishes at every depth.](../../../figures/structural-engineering/geotechnical-and-hydraulic-engineering/effective-stress-profiles.svg)

## Upward flow and quicksand

Take a layer of saturated sand of thickness $L$, with the water level kept at its surface. Feed water in from below, so that a standpipe at the base rises a height $h$ above the surface. The water flows upwards, and the **hydraulic gradient** is $i = h/L$, a pure number. The base now has pore pressure $\gamma_w(L + h)$. In a uniform sand the excess grows linearly with depth, so at a depth $z$

$$
\sigma_v = \gamma_\text{sat}\,z, \qquad u = \gamma_w z + i\,\gamma_w z, \qquad \sigma'_v = (\gamma' - i\,\gamma_w)\,z .
$$

The flowing water drags the grains upwards and takes over part of their weight. The effective stress vanishes at every depth at once when the gradient reaches the **critical gradient**

$$
i_c = \frac{\gamma'}{\gamma_w} = \frac{G_s - 1}{1 + e} .
$$

The second form follows from $\gamma_\text{sat} = (G_s + e)\gamma_w/(1+e)$, with $G_s$ the specific gravity of the grains and $e$ the void ratio: subtracting $\gamma_w$ leaves $(G_s + e - 1 - e)\gamma_w/(1+e)$. For $G_s = 2.68$ and $e = 0.70$ it gives $i_c = 0.99$. Values near 1 are typical, because the buoyant unit weight of many soils is close to $\gamma_w$.

In our sand $i_c = 10.19/9.81 = 1.04$. A layer with $L = 2\unit{m}$ has $\sigma'_v = 20.4\unit{kPa}$ at its base in still water. With $h = 1\unit{m}$ this drops to $10.6\unit{kPa}$, and with $h = 2\unit{m}$ to $0.8\unit{kPa}$. At $h = 2.08\unit{m}$ nothing is left.

Sand has little strength apart from friction between grains, and friction needs the grains to be pressed together. With $\sigma' = 0$ the sand behaves like a dense liquid. That is **quicksand**: a condition of the sand, not a special kind of sand. Strong shaking can produce a similar state without steady flow. Loose saturated sand tends to compact, the water cannot escape in time, $u$ rises towards $\sigma$, and the ground undergoes **liquefaction**.

## Checks, mistakes and limits

**Dimensions.** A unit weight times a depth is $\mathrm{kN/m^3 \times m = kN/m^2}$, a stress. The critical gradient is a ratio of unit weights, so it has no units.

**Limiting cases.** In dry soil $u = 0$ and $\sigma' = \sigma$. With no flow, $i = 0$ gives $\sigma'_v = \gamma' z$. If the water flows downwards, $i$ changes sign and the effective stress *increases*.

Mistakes to avoid:

- **Counting the buoyancy twice.** Use either $\gamma_\text{sat}$ and then subtract $u$, or $\gamma'$ without subtracting the hydrostatic $u$.
- **Thinking that deep water compresses the sea floor's skeleton.** A depth $H$ of still water adds $\gamma_w H$ to both $\sigma_v$ and $u$ in the bed, so $\sigma'_v$ does not change.
- **Assuming that a new load is effective at once.** In a saturated clay, a wide load of $50\unit{kPa}$ first raises $u$ by about $50\unit{kPa}$. The skeleton takes the load over only as the water drains.

The principle in this form is for saturated soils. When the pores also contain air, the air and water pressures differ, and a single stress $\sigma - u$ does not describe both volume change and strength well. In stiff porous rocks the compressibility of the grains matters too, and only a fraction of $u$ is subtracted when volume changes are computed.

The pore pressures under dams, and the piping that follows when the exit gradient approaches $i_c$, belong to [seepage through soils](seepage-through-soils.md). The slow transfer of load from water to grains is the [consolidation of clay](consolidation-of-clay.md), and the frictional strength that grows with $\sigma'$ is treated in [shear strength of soils](soil-shear-strength.md).
