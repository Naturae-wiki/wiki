---
id: thermodynamics/thermodynamic-potentials/enthalpy
title: "Enthalpy"
summary: "H = U + pV, heat at constant pressure and enthalpy of transformation."
prerequisites: [thermodynamics/thermodynamic-potentials/fundamental-thermodynamic-relation]
tags: [thermodynamics, potentials, enthalpy]
aliases: [entalpia]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
**Enthalpy** is the thermodynamic potential suited to processes at constant pressure, the usual condition in chemistry and in open-air experiments:

$$
H = U + pV
$$

## Differential

From $\dd U = T\,\dd S - p\,\dd V$,

$$
\dd H = T\,\dd S + V\,\dd p
$$

so $H$ is naturally a function of $S$ and $p$, with $T = (\partial H/\partial S)_p$ and $V = (\partial H/\partial p)_S$.

## Heat at constant pressure

At constant pressure, with only $p\,\dd V$ work, $\delta Q = \dd U + p\,\dd V = \dd H$:

$$
Q_p = \Delta H
$$

The heat absorbed at constant pressure is the change in enthalpy. Hence

$$
C_p = \left(\frac{\partial H}{\partial T}\right)_p
$$

**Example.** Boiling water at atmospheric pressure: the latent heat $2256\unit{kJ/kg}$ is the enthalpy of vaporization. Of it, $p\Delta V \approx 170\unit{kJ/kg}$ is work pushing back the atmosphere, and $\Delta U \approx 2086\unit{kJ/kg}$ goes into internal energy.

## Ideal gas

$H = U + nRT$ depends only on $T$: $H = nC_pT$ (with a suitable zero).

## Reaction enthalpies

In chemistry, $\Delta H$ of a reaction at constant pressure is the heat released ($\Delta H < 0$, exothermic) or absorbed ($\Delta H > 0$, endothermic). Since $H$ is a state function, reaction enthalpies add: the enthalpy change of a reaction is the same whether it happens in one step or several (Hess's law). Tables of standard enthalpies of formation allow any reaction enthalpy to be computed.

## Flow processes

For a fluid flowing steadily through a device (turbine, compressor, nozzle, throttle), the work done pushing fluid in and out of the device is $pV$ per unit of fluid. The energy balance per unit mass is then

$$
\Delta h + \Delta\left(\tfrac12v^2\right) + g\Delta z = q - w_s
$$

where $h$ is the specific enthalpy and $w_s$ the shaft work. Enthalpy, not internal energy, is the energy that a flowing fluid carries. For a throttling valve ($q = w_s = 0$, negligible kinetic energy change), $h$ is constant: the [Joule–Thomson process](joule-thomson-effect.md).
