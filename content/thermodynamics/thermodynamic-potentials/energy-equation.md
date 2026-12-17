---
id: thermodynamics/thermodynamic-potentials/energy-equation
title: "Energy equation"
summary: "(dU/dV)_T = T (dp/dT)_V - p and its consequences for ideal and van der Waals gases."
prerequisites: [thermodynamics/thermodynamic-potentials/maxwell-relations]
tags: [thermodynamics, internal-energy, maxwell-relations]
aliases: ["equazione dell'energia"]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
The **energy equation** gives how the internal energy of a substance changes with volume at constant temperature, in terms of its equation of state alone:

$$
\left(\frac{\partial U}{\partial V}\right)_T = T\left(\frac{\partial p}{\partial T}\right)_V - p
$$

## Derivation

From $\dd U = T\,\dd S - p\,\dd V$, at constant $T$:

$$
\left(\frac{\partial U}{\partial V}\right)_T = T\left(\frac{\partial S}{\partial V}\right)_T - p
$$

and the [Maxwell relation](maxwell-relations.md) $(\partial S/\partial V)_T = (\partial p/\partial T)_V$ gives the result.

## Ideal gas

$p = nRT/V$ gives $T(\partial p/\partial T)_V = p$, so $(\partial U/\partial V)_T = 0$. The second law therefore **proves** what [free expansion](../first-law/free-expansion.md) suggested experimentally: the internal energy of a gas obeying $pV = nRT$ depends only on $T$.

## Van der Waals gas

For $\left(p + an^2/V^2\right)(V - nb) = nRT$,

$$
\left(\frac{\partial U}{\partial V}\right)_T = \frac{an^2}{V^2} > 0
$$

Integrating, $U = nC_VT - an^2/V$ (+ const): the attraction between molecules lowers the energy, more so the denser the gas. In a free expansion ($\Delta U = 0$) a van der Waals gas therefore **cools**:

$$
\Delta T = -\frac{an^2}{nC_V}\left(\frac1{V_1} - \frac1{V_2}\right)
$$

**Example.** $1\unit{mol}$ of CO₂ ($a = 0.364\unit{Pa\,m^6/mol^2}$, $C_V \approx 28.5\unit{J/(mol\,K)}$) expanding freely from $1\unit{L}$ to $2\unit{L}$: $\Delta T = -(0.364/28.5)(1000 - 500) \approx -6.4\unit{K}$.

## Companion: the enthalpy equation

Similarly, from $\dd H = T\,\dd S + V\,\dd p$ and $(\partial S/\partial p)_T = -(\partial V/\partial T)_p$:

$$
\left(\frac{\partial H}{\partial p}\right)_T = V - T\left(\frac{\partial V}{\partial T}\right)_p = V(1 - T\beta)
$$

which is the starting point for the [Joule–Thomson coefficient](joule-thomson-effect.md).
