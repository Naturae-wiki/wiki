---
id: thermodynamics/first-law/adiabatic-process
title: "Adiabatic process"
summary: "Reversible adiabatic process of an ideal gas: p V^gamma = const and the work done."
prerequisites: [thermodynamics/first-law/ideal-gas-processes]
tags: [thermodynamics, ideal-gas, processes]
references:
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 12.2 \"First law of Thermodynamics: Thermal Energy and Work\": adiabatic process."
aliases: [trasformazione adiabatica, processo adiabatico]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
In an **adiabatic process** no heat is exchanged with the surroundings: $Q = 0$. All work done by the gas comes from its internal energy, so an expanding gas cools and a compressed gas warms.

## Poisson's law

For a reversible adiabatic process of an ideal gas, the first law gives $nC_V\,\dd T = -p\,\dd V$. Differentiating $pV = nRT$, $p\,\dd V + V\,\dd p = nR\,\dd T$. Eliminating $\dd T$ with $R = C_p - C_V$:

$$
C_V\,V\,\dd p + C_p\,p\,\dd V = 0 \quad\Rightarrow\quad \frac{\dd p}{p} + \gamma\frac{\dd V}{V} = 0
$$

Integrating,

$$
pV^\gamma = \text{const}, \qquad TV^{\gamma-1} = \text{const}, \qquad T^\gamma p^{1-\gamma} = \text{const}
$$

## Steeper than isotherms

On the $p$–$V$ diagram, an adiabat through a point has slope $-\gamma p/V$, steeper by the factor $\gamma$ than the isotherm's $-p/V$. Expanding along an adiabat, the gas cools and crosses to lower isotherms.

![An adiabat and an isotherm through the same point: the adiabat is steeper, because the gas cools as it expands.](../../../figures/thermodynamics/first-law/adiabat-vs-isotherm.svg)

## Work

$$
W = -\Delta U = nC_V(T_1 - T_2) = \frac{p_1V_1 - p_2V_2}{\gamma - 1}
$$

**Example: diesel ignition.** Air ($\gamma = 1.40$) at $300\unit{K}$ is compressed adiabatically to $1/20$ of its volume. $T_2 = 300\cdot20^{0.4} \approx 994\unit{K}$, about $720^\circ\mathrm{C}$: hot enough to ignite injected fuel without a spark ([Diesel cycle](../second-law/diesel-cycle.md)).

## Adiabatic does not mean isothermal

Adiabatic ($Q = 0$) and isothermal ($\Delta T = 0$) are opposite idealizations. A process is close to adiabatic when it is fast compared with heat exchange, or when the system is well insulated: sound waves, the compression stroke of an engine, rising air in the atmosphere. Rising air expands and cools adiabatically by about $9.8\unit{K}$ per kilometre (the dry adiabatic lapse rate, $g/c_p$), which is why mountain tops are cold and why clouds form as moist air rises.

## Irreversible adiabatic processes

[Free expansion](free-expansion.md) is adiabatic but not reversible, and does not follow $pV^\gamma = \text{const}$. A reversible adiabatic process has $\Delta S = 0$: it is **isentropic**.
