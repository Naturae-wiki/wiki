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
In conductors, flows of heat and of electric charge are coupled: a temperature difference can produce a voltage, and an electric current can carry heat. These **thermoelectric effects** are the textbook example of coupled irreversible processes.

## Seebeck effect

Two different conductors A and B joined at two junctions held at different temperatures produce an electromotive force

$$
\mathcal E = \int_{T_1}^{T_2}(S_A - S_B)\,\dd T \approx (S_A - S_B)\,\Delta T
$$

where $S_A$, $S_B$ are the **Seebeck coefficients** (thermopowers) of the two materials, in $\mathrm{V/K}$. Metals have $S$ of a few $\mu\mathrm{V/K}$; semiconductors can reach hundreds of $\mu\mathrm{V/K}$. This is the principle of the **thermocouple**, the most common industrial thermometer.

![A thermocouple: two different conductors joined at junctions at temperatures $T_1$ and $T_2$ produce a voltage proportional to the temperature difference.](../../../figures/thermodynamics/irreversible-thermodynamics/thermocouple.svg)

## Peltier effect

An electric current $I$ through a junction of A and B absorbs or releases heat at the rate

$$
\dot Q = (\Pi_A - \Pi_B)\,I
$$

depending on the direction of the current. $\Pi$ is the **Peltier coefficient**. Peltier coolers, made of p- and n-type semiconductors, use it to cool electronic devices and small refrigerators without moving parts.

## Thomson effect

A current flowing through a single conductor along a temperature gradient absorbs or releases heat in proportion to $I\,\nabla T$, with the Thomson coefficient $\mu_T = T\,\dd S/\dd T$.

## Kelvin relations

The three coefficients are not independent:

$$
\Pi = TS, \qquad \mu_T = T\frac{\dd S}{\dd T}
$$

The first is a direct consequence of the [Onsager reciprocal relations](onsager-relations.md) applied to the coupled flows of heat and charge, with forces $\nabla(1/T)$ and $\vec E/T$.

## Efficiency of thermoelectric devices

A thermoelectric generator is a heat engine with electrons as the working fluid. Its efficiency is limited by the Carnot efficiency times a factor that depends on the dimensionless figure of merit

$$
ZT = \frac{S^2\sigma T}{k}
$$

where $\sigma$ is the electrical and $k$ the thermal conductivity. Good materials ($ZT \approx 1$ – $2$, such as bismuth telluride) are good electrical conductors but poor heat conductors, a difficult combination. Radioisotope thermoelectric generators power spacecraft far from the Sun, such as the Voyager and Curiosity missions.

**Example.** A copper–constantan thermocouple has a sensitivity of about $40\unit{\mu V/K}$: a $100\unit{K}$ difference gives about $4\unit{mV}$.
