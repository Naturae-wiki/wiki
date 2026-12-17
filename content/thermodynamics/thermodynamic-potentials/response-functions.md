---
id: thermodynamics/thermodynamic-potentials/response-functions
title: "Response functions"
summary: "Heat capacities, compressibilities and the expansion coefficient, with C_p - C_V = T V alpha^2 / kappa_T."
prerequisites: [thermodynamics/thermodynamic-potentials/maxwell-relations]
tags: [thermodynamics, heat-capacity, compressibility]
aliases: [funzioni risposta, coefficienti termodinamici]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
**Response functions** measure how a system responds to small changes in its conditions. They are the measurable second derivatives of the thermodynamic potentials.

## The main response functions

$$
C_V = T\left(\frac{\partial S}{\partial T}\right)_V, \qquad C_p = T\left(\frac{\partial S}{\partial T}\right)_p
$$

$$
\beta = \frac1V\left(\frac{\partial V}{\partial T}\right)_p, \qquad \kappa_T = -\frac1V\left(\frac{\partial V}{\partial p}\right)_T, \qquad \kappa_S = -\frac1V\left(\frac{\partial V}{\partial p}\right)_S
$$

the heat capacities, the expansion coefficient and the isothermal and adiabatic compressibilities.

## Relations among them

Not all are independent. Using the [Maxwell relations](maxwell-relations.md) and the rules for changing variables in partial derivatives:

$$
C_p - C_V = \frac{TV\beta^2}{\kappa_T}
$$

$$
\frac{C_p}{C_V} = \frac{\kappa_T}{\kappa_S} = \gamma
$$

**Derivation of the first.** Write $S(T, p) = S(T, V(T, p))$: $(\partial S/\partial T)_p = (\partial S/\partial T)_V + (\partial S/\partial V)_T(\partial V/\partial T)_p$. With $(\partial S/\partial V)_T = (\partial p/\partial T)_V = \beta/\kappa_T$, multiply by $T$: $C_p - C_V = T(\beta/\kappa_T)V\beta$.

## Consequences

- Since $\kappa_T > 0$ ([stability](stability-conditions.md)), $C_p \ge C_V$ always, with equality where $\beta = 0$ (water at $4^\circ\mathrm{C}$).
- For an ideal gas, $\beta = 1/T$, $\kappa_T = 1/p$: $C_p - C_V = pV/T = nR$, Mayer's relation.
- For water at $25^\circ\mathrm{C}$: $\beta = 2.57\times10^{-4}\unit{K^{-1}}$, $\kappa_T = 4.52\times10^{-10}\unit{Pa^{-1}}$, molar volume $1.81\times10^{-5}\unit{m^3}$: $C_p - C_V \approx 0.79\unit{J/(mol\,K)}$, about $1\,\%$ of $C_p = 75.3\unit{J/(mol\,K)}$. For solids and liquids the difference is small, which is why tables usually give only $c_p$.
- The speed of sound is set by the adiabatic compressibility, $v = 1/\sqrt{\rho\kappa_S}$, not the isothermal one.

## Divergence at critical points

Near a critical point, response functions such as $\kappa_T$ and $C_p$ grow without bound: the system responds enormously to tiny perturbations. Critical opalescence, the milky appearance of a fluid near its critical point, is the optical sign of the diverging compressibility.
