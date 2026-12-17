---
id: thermodynamics/thermodynamic-phase-transitions/virial-equation-of-state
title: "Virial equation of state"
summary: "The expansion of pV/nRT in powers of density, with the second virial coefficient."
prerequisites: [thermodynamics/thermodynamic-phase-transitions/real-gases]
tags: [thermodynamics, real-gases, equation-of-state]
aliases: [equazione di stato del viriale, sviluppo del viriale]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
The **virial expansion** writes the equation of state of a real gas as a power series in the density, with the ideal gas law as the first term:

$$
\frac{pV}{nRT} = 1 + \frac{B(T)}{v} + \frac{C(T)}{v^2} + \dots
$$

where $v = V/n$ is the molar volume and $B(T)$, $C(T)$, … are the **second, third, … virial coefficients**, functions of temperature only.

## Meaning of the coefficients

Each coefficient accounts for interactions among a given number of molecules: $B$ for pairs, $C$ for triples. At low density, collisions of three or more molecules are rare, so $B$ gives the main correction. Statistical mechanics relates it exactly to the pair potential $u(r)$:

$$
B(T) = -2\pi N_\text{A}\int_0^\infty\left(e^{-u(r)/k_\text{B}T} - 1\right)r^2\,\dd r
$$

## Behaviour of B(T)

- At **low** temperature, attraction dominates: $B < 0$, the gas is more compressible than ideal ($Z < 1$).
- At **high** temperature, repulsion dominates: $B > 0$ ($Z > 1$).
- At the **Boyle temperature** $T_\text{B}$, $B = 0$ and the gas behaves ideally over a wide range of pressure. For nitrogen, $T_\text{B} \approx 327\unit{K}$.

![Second virial coefficient versus temperature: negative at low temperature (attraction), positive at high temperature (repulsion), zero at the Boyle temperature.](../../../figures/thermodynamics/thermodynamic-phase-transitions/second-virial.svg)

## From van der Waals

Expanding the van der Waals equation in powers of $1/v$:

$$
\frac{pv}{RT} = \frac{1}{1 - b/v} - \frac{a}{RTv} = 1 + \left(b - \frac{a}{RT}\right)\frac1v + \frac{b^2}{v^2} + \dots
$$

so $B = b - a/(RT)$ and $T_\text{B} = a/(Rb)$, equal to $\frac{27}{8}T_c$. The two contributions, excluded volume and attraction, appear separately.

## Use

The virial expansion converges well for gases at moderate density and is the standard way to tabulate precise gas properties. Measuring $B(T)$ gives information on intermolecular forces, and conversely $B(T)$ computed from a model potential tests the model.
