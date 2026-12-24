---
id: thermodynamics/irreversible-thermodynamics/thermoelectric-effects
title: "Thermoelectric effects"
summary: "Seebeck, Peltier and Thomson effects as coupled flows of heat and charge."
prerequisites: [thermodynamics/irreversible-thermodynamics/onsager-relations]
tags: [thermodynamics, non-equilibrium, thermoelectricity]
aliases: [effetti termoelettrici]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Heat one end of a wire and its electrons, livelier there, tend to drift to the cold end. They carry charge, so a voltage builds up. Drive a current through the wire instead, and the moving electrons carry energy along with their charge. In a conductor, heat and electricity travel on the same vehicle, and pushing one moves the other. These **thermoelectric effects** let a pair of wires measure the temperature of a furnace, a small tile cool a camera sensor, and a lump of hot plutonium power a spacecraft. They are also the classic example of coupled irreversible processes.

## Two equations

Let $\vec j$ be the electric current density, in $\mathrm{A/m^2}$, and $\vec q$ the heat flux, in $\mathrm{W/m^2}$. In an isotropic conductor

$$
\vec j = \sigma\,(\vec E - S\,\nabla T), \qquad \vec q = \Pi\,\vec j - k\,\nabla T .
$$

Here $\sigma$ is the electrical conductivity, in $\mathrm{S/m}$ (on this page $\sigma$ is *not* the entropy production), and $k$ the thermal conductivity, in $\mathrm{W/(m\,K)}$. The **Seebeck coefficient** $S$, in $\mathrm{V/K}$, tells how strong a field a temperature gradient creates. The **Peltier coefficient** $\Pi$, in volts, is the heat carried per unit charge. The field $\vec E$ is minus the gradient of the voltage that a voltmeter reads, which includes the chemical potential of the electrons. With $S = \Pi = 0$ the equations are the laws of Ohm and Fourier.

Metals have $|S|$ of a few microvolts per kelvin, up to some tens. In semiconductors it reaches hundreds, and there the sign shows which carriers dominate: negative in n-type material, where they are electrons, and positive in p-type, where they are holes. In metals the sign is a less simple guide: copper has a small positive $S$, although its carriers are electrons.

## The Seebeck effect

With no current, $\vec E = S\,\nabla T$: a temperature gradient alone maintains a field. A single wire cannot be used by itself, since the leads of the voltmeter feel the same gradient. So use two materials, A and B, as in the figure. Follow the circuit from one terminal of the voltmeter to the other, both at the same temperature: along B to the junction at $T_1$, along A to the junction at $T_2$, back along B. Adding $\int S\,\dd T$ over the three stretches, the two parts in B combine and the temperature of the voltmeter drops out:

$$
\mathcal E = \int_{T_1}^{T_2}(S_A - S_B)\,\dd T \approx (S_A - S_B)(T_2 - T_1) .
$$

In the figure this is the voltage of the terminal on the side of $T_1$ with respect to the other.

![A thermocouple: two different conductors joined at junctions at temperatures $T_1$ and $T_2$ produce a voltage roughly proportional to the temperature difference.](../../../figures/thermodynamics/irreversible-thermodynamics/thermocouple.svg)

This is the **thermocouple**, one of the most widely used industrial thermometers ([thermometry](../temperature-and-heat/thermometry.md)). Copper with constantan, a copper–nickel alloy, gives about $40\unit{\mu V/K}$ near room temperature, so $100\unit{K}$ produces about $4\unit{mV}$. It measures a temperature *difference*: one junction must be at a known temperature.

## The Peltier and Thomson effects

**Peltier.** Send a current $I$ from A to B through a junction at uniform temperature. It brings heat at the rate $\Pi_AI$ and takes away $\Pi_BI$. The difference is released at the junction:

$$
\dot Q = (\Pi_A - \Pi_B)\,I .
$$

If the result is negative, heat is absorbed. Reversing the current turns heating into cooling, unlike Joule heating, which goes as $I^2$.

**Thomson.** Even in one material, a current flowing along a temperature gradient absorbs or releases heat, at a rate per unit volume $\mu_T\,\vec j\cdot\nabla T$ (absorbed if positive). Here $\mu_T$, in $\mathrm{V/K}$, is the **Thomson coefficient**.

## Kelvin's relations

The three coefficients are not independent.

**First relation.** For heat and charge the entropy produced per unit volume and time is $\vec q\cdot\nabla(1/T) + \vec j\cdot\vec E/T$. The proper forces are therefore $\vec E/T$ and $\nabla(1/T) = -\nabla T/T^2$, and the linear laws of [fluxes and forces](fluxes-and-forces.md) read

$$
\vec j = L_{ee}\frac{\vec E}{T} + L_{eq}\nabla\left(\frac1T\right), \qquad \vec q = L_{qe}\frac{\vec E}{T} + L_{qq}\nabla\left(\frac1T\right) .
$$

- With $\vec j = 0$: $\vec E = \dfrac{L_{eq}}{TL_{ee}}\nabla T$, so $S = \dfrac{L_{eq}}{TL_{ee}}$.
- With $\nabla T = 0$: $\Pi = \dfrac qj = \dfrac{L_{qe}}{L_{ee}}$.

The [Onsager relation](onsager-relations.md) $L_{eq} = L_{qe}$ then gives

$$
\Pi = TS .
$$

**Second relation.** In a wire, energy accumulates at the rate $-\nabla\cdot\vec q + \vec j\cdot\vec E$ per unit volume. Put $\vec q = TS\,\vec j - k\nabla T$ and $\vec E = \vec j/\sigma + S\nabla T$, with $\nabla\cdot\vec j = 0$. Since $\nabla(TS) = S\,\nabla T + T\,(\dd S/\dd T)\,\nabla T$, the terms in $S\,\vec j\cdot\nabla T$ cancel and the rate is

$$
\nabla\cdot(k\nabla T) + \frac{j^2}{\sigma} - T\frac{\dd S}{\dd T}\,\vec j\cdot\nabla T .
$$

The terms are conduction, Joule heat and the Thomson heat absorbed. So $\mu_T = T\,\dd S/\dd T$. One function, $S(T)$, contains all three effects.

**Dimensional check.** $TS$ is in $\mathrm{K}\times\mathrm{V/K} = \mathrm{V} = \mathrm{J/C}$: heat per unit charge, as $\Pi$ must be.

## Worked example: a Peltier cooler

Join a p-type and an n-type leg at the cold side. The couple has $S = S_p - S_n = 400\unit{\mu V/K}$, total resistance $R = 20\unit{m\Omega}$ and thermal conductance $K = 3.0\unit{mW/K}$. These are realistic values for legs of bismuth telluride $1\unit{mm}$ long and $1\unit{mm^2}$ in section. Between a cold side at $T_c$ and a hot side at $T_h$ the heat removed from the cold side per second is

$$
\dot Q_c = ST_cI - \tfrac12I^2R - K(T_h - T_c) .
$$

The first term is Peltier pumping. The second is Joule heat, half of which flows back to each end. The third is heat leaking back by conduction.

At $T_h = 300\unit{K}$, $T_c = 280\unit{K}$ and $I = 2.0\unit{A}$ this gives $0.224 - 0.040 - 0.060 = 0.124\unit{W}$. The electrical power is $S(T_h - T_c)I + I^2R = 0.016 + 0.080 = 0.096\unit{W}$. The coefficient of performance is $0.124/0.096 = 1.3$. The Carnot limit for [refrigerators](../second-law/refrigerators-and-heat-pumps.md) is $280/20 = 14$.

More current helps only up to a point. Setting $\dd\dot Q_c/\dd I = 0$ gives $I = ST_c/R = 5.6\unit{A}$ and $\dot Q_c = 0.25\unit{W}$. Beyond that, Joule heat wins.

![Heat removed per second from the cold side of one Peltier couple against the current, with the hot side at 300 K, for a cold side at the same temperature (solid), 20 K colder (dashed) and 40 K colder (dotted). Dots mark the best current. Pumping grows as the current and Joule heating as its square, so each curve rises, peaks and falls.](../../../figures/thermodynamics/irreversible-thermodynamics/peltier-cooling-power.svg)

## The figure of merit

At the best current the greatest temperature difference, reached when $\dot Q_c = 0$, is $T_h - T_c = \tfrac12ZT_c^2$, with $Z = S^2/(RK)$. For our couple $Z = 2.7\times10^{-3}\unit{K^{-1}}$ and, with the hot side at $300\unit{K}$, the limit is $70\unit{K}$. For a single material the same combination is the dimensionless **figure of merit**

$$
ZT = \frac{S^2\sigma T}{k} .
$$

If the properties vary little with temperature, it also fixes the best efficiency $\eta$ of a generator, a [heat engine](../second-law/heat-engines.md) with electrons as its working fluid:

$$
\eta = \frac{T_h - T_c}{T_h}\,\frac{\sqrt{1 + ZT} - 1}{\sqrt{1 + ZT} + T_c/T_h} ,
$$

with $ZT$ taken at the mean temperature. As $ZT \to \infty$ this tends to the Carnot efficiency, and as $ZT \to 0$ to zero. Good materials have $ZT \approx 1$. Between $500$ and $300\unit{K}$ that gives $8\,\%$, against a Carnot limit of $40\,\%$. Improvement is hard, because good electrical conductors tend to conduct heat well too.

Low efficiency matters less where reliability is everything. In a *radioisotope thermoelectric generator* the heat comes from decaying plutonium-238, and nothing moves. The Voyager probes rely on such generators because they are far too distant from the Sun for solar panels. The Curiosity rover, on Mars, uses one for a different reason: it works regardless of sunlight, dust, season and night.

## Common mistakes

- **"The voltage is made at the junction."** The Seebeck voltage arises along the wires, wherever there is a gradient. The junctions only join them.
- **Confusing Peltier with Joule heat.** The first is linear in the current and changes sign with it.
- **"A Peltier cooler destroys heat."** The hot side gives out all the heat removed plus the electrical power, and must be cooled.

## Connections

The page applies the [Onsager relations](onsager-relations.md) and Fourier's law from [thermal conduction](../temperature-and-heat/thermal-conduction.md). The entropy created by the currents follows from [entropy production](entropy-production.md).
