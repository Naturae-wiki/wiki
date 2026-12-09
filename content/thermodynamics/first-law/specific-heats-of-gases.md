---
id: thermodynamics/first-law/specific-heats-of-gases
title: "Specific heats of gases"
summary: "C_V and C_p of an ideal gas, Mayer's relation and the ratio gamma."
prerequisites: [thermodynamics/first-law/first-law-of-thermodynamics, thermodynamics/first-law/free-expansion, thermodynamics/temperature-and-heat/heat-capacity]
tags: [thermodynamics, ideal-gas, heat-capacity]
references:
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 5, section \"Equipartition\"."
aliases: [calori specifici dei gas]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
For gases the heat needed to raise the temperature depends strongly on whether the volume or the pressure is held fixed. For an ideal gas the two molar heat capacities differ exactly by $R$.

## C_V and the internal energy

At constant volume no work is done, so by the first law $\delta Q = \dd U$:

$$
C_V = \frac1n\left(\frac{\partial U}{\partial T}\right)_V
$$

For an ideal gas $U$ depends only on $T$ ([free expansion](free-expansion.md)), so $\dd U = nC_V\,\dd T$ for **any** process, not only isochoric ones.

## Mayer's relation

At constant pressure, $\delta Q = \dd U + p\,\dd V$. For an ideal gas $p\,\dd V = nR\,\dd T$ at constant $p$, so

$$
C_p = C_V + R
$$

**Mayer's relation** (1842). The extra $R$ is the work done by the gas as it expands. Mayer used it, with measured $C_p$ and $C_V$ of air, to obtain one of the first values of the mechanical equivalent of heat.

## The ratio γ

$$
\gamma = \frac{C_p}{C_V}
$$

| Gas | $C_V$ | $C_p$ | $\gamma$ |
|---|---|---|---|
| monatomic (He, Ar) | $\frac32R$ | $\frac52R$ | $5/3 \approx 1.67$ |
| diatomic (N₂, O₂, air) at room $T$ | $\frac52R$ | $\frac72R$ | $7/5 = 1.40$ |
| polyatomic (CO₂, H₂O vapour) | about $3R$ – $3.5R$ | about $4R$ – $4.5R$ | about $1.3$ |

The values of $C_V$ come from [equipartition](../kinetic-theory-of-gases/equipartition-of-energy.md). $\gamma$ fixes the shape of [adiabats](adiabatic-process.md) and the [speed of sound](../../mechanics/mechanical-waves/longitudinal-waves-in-solids-and-fluids.md), $v = \sqrt{\gamma RT/M}$, which provides an accurate way to measure it.

**Example.** Heating $2.0\unit{mol}$ of air from $20$ to $80^\circ\mathrm{C}$: at constant volume $Q = 2.0\cdot\frac52\cdot8.314\cdot60 \approx 2.49\unit{kJ}$; at constant pressure $Q = 2.0\cdot\frac72\cdot8.314\cdot60 \approx 3.49\unit{kJ}$, of which $1.0\unit{kJ}$ goes into work of expansion.

## General substances

For any substance, thermodynamics gives $C_p - C_V = TV\beta^2/\kappa_T$ ([response functions](../thermodynamic-potentials/response-functions.md)), which reduces to $nR$ for an ideal gas and is small for solids and liquids.
