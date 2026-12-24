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
  - title: "Adiabatic process"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Adiabatic_process"
    license: "CC-BY-SA-4.0"
    note: "Ideal-gas relations, work taken from internal energy, compression-ratio example (10:1 from 300 K gives 753 K), rising air, free expansion."
aliases: [trasformazione adiabatica, processo adiabatico]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Pump up a bicycle tyre quickly and the end of the pump gets hot. No flame was involved: the work of your arm went into the air, and there was no time for the energy to escape as heat. The reverse happens when the valve of a full tyre is opened: the air expands as it rushes out, and it feels cool. An **adiabatic process** is one in which the system exchanges no heat with its surroundings. The picture to keep in mind is a gas living off its own savings: whatever work it does is paid out of its internal energy, so it cools as it expands, and it warms when work is done on it.

## Definition and first consequence

A process is adiabatic if $Q = 0$ throughout. The [first law](first-law-of-thermodynamics.md), $\Delta U = Q - W$, then reads

$$
\Delta U = -W ,
$$

where $W$ is the work done by the system and $U$ its internal energy, both in joules.

Two situations come close to this ideal: a well-insulated system, or a process too fast for heat to flow. Fast compared with heat flow does not mean fast for everything. In an engine cylinder the piston is slow compared with sound, so the pressure stays nearly uniform, but quick compared with heat conduction. The compression can then be both adiabatic and nearly [quasi-static](quasi-static-processes.md).

## Poisson's law

Take $n$ moles of an ideal gas at pressure $p$, volume $V$ and temperature $T$, with molar heat capacities $C_V$ and $C_p = C_V + R$ ([specific heats of gases](specific-heats-of-gases.md)), and suppose the process is reversible. For a small step $\dd U = nC_V\,\dd T$ and the work is $p\,\dd V$, so

$$
nC_V\,\dd T = -p\,\dd V .
$$

Differentiating the gas law $pV = nRT$ gives a second relation,

$$
p\,\dd V + V\,\dd p = nR\,\dd T .
$$

From the first, $n\,\dd T = -p\,\dd V/C_V$. Substitute this in the second and multiply by $C_V$:

$$
C_V\,p\,\dd V + C_V\,V\,\dd p = -R\,p\,\dd V .
$$

Collect the terms in $\dd V$, using $C_V + R = C_p$, and divide by $C_V\,pV$. With $\gamma = C_p/C_V$,

$$
\frac{\dd p}{p} + \gamma\,\frac{\dd V}{V} = 0 .
$$

If $\gamma$ is constant this integrates to $\ln p + \gamma\ln V = \text{const}$, that is, to **Poisson's law**

$$
pV^\gamma = \text{const}.
$$

Replacing $p$ by $nRT/V$, or $V$ by $nRT/p$, gives two equivalent forms:

$$
TV^{\gamma - 1} = \text{const}, \qquad T^\gamma p^{1 - \gamma} = \text{const}.
$$

## Steeper than an isotherm

From $\dd p/p = -\gamma\,\dd V/V$, the slope of an adiabat on the $p$–$V$ diagram is $-\gamma p/V$. That of an [isotherm](isothermal-process.md) through the same point is $-p/V$. Since $\gamma > 1$, the adiabat is steeper. In an adiabatic expansion the pressure falls for two reasons, the larger volume *and* the lower temperature.

![An adiabat and an isotherm through the same point: the adiabat is steeper, because the gas cools as it expands.](../../../figures/thermodynamics/first-law/adiabat-vs-isotherm.svg)

Gas is therefore stiffer when squeezed without heat exchange: its compressibility is $1/(\gamma p)$ instead of $1/p$. Sound is the best-known consequence. Its compressions are nearly adiabatic, and with $\gamma = 1.40$ the [speed of sound](../../mechanics/mechanical-waves/longitudinal-waves-in-solids-and-fluids.md) in air at $20^\circ\mathrm{C}$ comes out as $343\unit{m/s}$. The isothermal formula gives $290\unit{m/s}$, which is wrong.

## Work and a worked example

Because $W = -\Delta U$, no integral is needed. For a constant $C_V$,

$$
W = nC_V(T_1 - T_2) = \frac{nR(T_1 - T_2)}{\gamma - 1} = \frac{p_1V_1 - p_2V_2}{\gamma - 1},
$$

where the middle step uses $C_V = R/(\gamma - 1)$ and the last $nRT = pV$.

**Compression in a diesel engine.** Air with $\gamma = 1.40$ at $300\unit{K}$ and $1.0\unit{bar}$ is compressed to $1/20$ of its volume. From $TV^{\gamma-1} = \text{const}$,

$$
T_2 = 300\times20^{0.40} = 994\unit{K} \approx 720^\circ\mathrm{C},
\qquad
p_2 = 1.0\times20^{1.40} = 66\unit{bar}.
$$

This is hot enough to ignite the injected fuel without a spark, the principle of the [Diesel cycle](../second-law/diesel-cycle.md). The work done on the gas is $\frac52R\times694 = 14.4\unit{kJ}$ per mole, all of it stored as internal energy. **Check:** the gas law requires $p_2/p_1 = 20\times994/300 = 66$, in agreement.

The next figure shows how the result depends on the gas. In argon, whose atoms can store energy only as flight, the same compression raises the temperature much more. A gas with $\gamma$ near $1$ spreads the energy over many internal motions and warms less.

![Temperature of a gas compressed reversibly and adiabatically from 300 K against the compression ratio, for heat capacity ratios 5/3 (dashed), 1.40 (solid) and 1.30 (dotted); the dash-dotted line is an isothermal compression. Dots mark air at ratios typical of petrol engines (10, reaching 754 K) and diesel engines (20, reaching 994 K).](../../../figures/thermodynamics/first-law/adiabatic-compression-temperature.svg)

## Rising air

A mass of air that rises in the atmosphere expands as the pressure drops. Air conducts heat badly, so the process is nearly adiabatic and the air cools. For unit mass the first law can be written $\delta Q = c_p\,\dd T - \dd p/\rho$, so without heat $c_p\,\dd T = \dd p/\rho$, with $\rho$ the density and $c_p$ the specific heat at constant pressure. In hydrostatic balance $\dd p = -\rho g\,\dd z$, where $z$ is the height and $g$ the gravitational acceleration. Hence

$$
\frac{\dd T}{\dd z} = -\frac{g}{c_p} = -\frac{9.81\unit{m/s^2}}{1004\unit{J/(kg\,K)}} = -9.8\unit{K/km}.
$$

This is the *dry adiabatic lapse rate*. When the air has cooled enough, its water vapour condenses into cloud and releases latent heat, which slows further cooling. [Atmospheric thermodynamics](../../geophysics/atmosphere-and-ocean/atmospheric-thermodynamics.md) takes up the story.

## Irreversible adiabatic processes

$Q = 0$ alone does not give Poisson's law; reversibility is needed too. Compare three insulated expansions of a mole of diatomic gas from $300\unit{K}$ and $2\unit{bar}$ to a final pressure of $1\unit{bar}$.

- **Reversible.** $T_2 = 300\times2^{-2/7} = 246\unit{K}$, and $W = \frac52R\times53.9 = 1120\unit{J}$.
- **Sudden, against a constant $1\unit{bar}$.** The work is $p_2(V_2 - V_1) = R(T_2 - \frac12T_1)$. Setting it equal to $\frac52R(T_1 - T_2)$ gives $T_2 = \frac67T_1 = 257\unit{K}$ and $W = 891\unit{J}$.
- **[Free expansion](free-expansion.md) into a vacuum.** $W = 0$ and $T_2 = 300\unit{K}$.

All three have $\Delta U = -W$, but only the first follows $pV^\gamma = \text{const}$. In a reversible adiabatic process the [entropy](../second-law/entropy.md) is unchanged, since $\delta Q/T = 0$ at each step, and the process is called **isentropic**. In the other two, entropy grows although no heat flows.

## Limits and common mistakes

- **Limiting case.** As $\gamma \to 1$ the heat capacity becomes infinite, $T_2 \to T_1$, and $pV^\gamma = \text{const}$ turns into Boyle's law.
- **Dimensions.** $\gamma$ is a pure number, so in $T_2/T_1 = (V_1/V_2)^{\gamma - 1}$ both sides are pure numbers too. The constant in $pV^\gamma = \text{const}$, by contrast, has odd units that depend on $\gamma$; in practice, always work with ratios.
- **Constant $\gamma$ is an approximation.** For air $\gamma$ drops from $1.40$ at room temperature to about $1.32$ at $1000^\circ\mathrm{C}$, so the diesel figure is some $60\unit{K}$ too high even before heat losses.
- **"Adiabatic means constant temperature."** The opposite is usual: with no heat to compensate, work changes the temperature.
- **Using Celsius in $TV^{\gamma - 1}$.** The law needs absolute temperatures.
- **Applying Poisson's law to a sudden expansion.** Check first that the process is reversible.

## Connections

The page builds on the [first law](first-law-of-thermodynamics.md) and belongs to the four basic [ideal gas processes](ideal-gas-processes.md). It is the case $k = \gamma$ of the [polytropic process](polytropic-process.md). Adiabats link the isotherms of the [Carnot cycle](../second-law/carnot-cycle.md) and form the compression and power strokes of the [Otto cycle](../second-law/otto-cycle.md).
