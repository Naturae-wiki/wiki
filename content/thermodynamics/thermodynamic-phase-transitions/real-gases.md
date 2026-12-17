---
id: thermodynamics/thermodynamic-phase-transitions/real-gases
title: "Real gases"
summary: "Deviations from ideal behaviour, the compressibility factor and the isotherms of a real gas."
prerequisites: [thermodynamics/temperature-and-heat/ideal-gas-law]
tags: [thermodynamics, real-gases, equation-of-state]
aliases: [gas reali]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Real gases obey the [ideal gas law](../temperature-and-heat/ideal-gas-law.md) only at low density. At high pressure or low temperature the size of the molecules and the forces between them matter, and eventually the gas condenses into a liquid.

## Compressibility factor

The deviation from ideal behaviour is measured by the **compressibility factor**

$$
Z = \frac{pV}{nRT}
$$

$Z = 1$ for an ideal gas. For real gases:

- $Z < 1$ at moderate pressures and low temperatures: **attractive** forces pull molecules together and reduce the pressure on the walls;
- $Z > 1$ at high pressures: the **repulsive** core makes the molecules occupy a finite volume, and the gas is harder to compress.

![Compressibility factor $Z = pV/(nRT)$ versus pressure at several temperatures, computed with the van der Waals model for nitrogen: below 1 where attraction dominates, above 1 at high pressure.](../../../figures/thermodynamics/thermodynamic-phase-transitions/compressibility-factor.svg)

## Intermolecular forces

The interaction between two neutral molecules is well described by a potential with a steep repulsive wall at short distance (overlap of electron clouds) and a weak attraction at longer distance (van der Waals forces, varying as $-1/r^6$). A common model is the Lennard-Jones potential,

$$
u(r) = 4\varepsilon\left[\left(\frac\sigma r\right)^{12} - \left(\frac\sigma r\right)^6\right]
$$

with a well depth $\varepsilon$ and a size $\sigma$. For argon, $\varepsilon/k_\text{B} \approx 120\unit{K}$ and $\sigma \approx 0.34\unit{nm}$.

## Real-gas isotherms

Above the critical temperature, isotherms in the $p$–$V$ plane look like distorted hyperbolas. Below it, compressing the gas eventually makes it condense: the isotherm becomes flat while liquid and vapour coexist at the vapour pressure, then rises steeply in the liquid region. The flat parts form a dome whose top is the critical point ([phase diagrams](phase-diagrams.md)).

## Equations of state for real gases

- the [van der Waals equation](van-der-waals-equation.md): two parameters, qualitatively correct including condensation;
- the [virial expansion](virial-equation-of-state.md): systematic corrections in powers of density, linked to the intermolecular potential;
- empirical equations (Redlich–Kwong, Peng–Robinson) used in engineering.

## Consequences

Real-gas effects explain the cooling in a [Joule–Thomson expansion](../thermodynamic-potentials/joule-thomson-effect.md) and the small cooling in [free expansion](../first-law/free-expansion.md), and are what makes gas liquefaction possible.
