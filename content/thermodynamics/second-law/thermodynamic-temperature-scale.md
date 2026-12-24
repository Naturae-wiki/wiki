---
id: thermodynamics/second-law/thermodynamic-temperature-scale
title: "Thermodynamic temperature scale"
summary: "Kelvin's absolute scale defined from Carnot efficiencies, independent of any substance."
prerequisites: [thermodynamics/second-law/carnot-theorem]
tags: [thermodynamics, temperature, second-law]
references:
  - title: "Thermodynamic temperature"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Thermodynamic_temperature"
    license: "CC-BY-SA-4.0"
    note: "Engines in series and the ratio of heats; Kelvin's 1848 proposal; triple point fixed in 1954; 2019 redefinition."
aliases: [scala termodinamica delle temperature, scala assoluta delle temperature]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A mercury thermometer defines temperature by the expansion of mercury, a platinum one by the resistance of platinum. Calibrate both at the freezing and the boiling point of water and they still disagree a little in between. Which one is right? Neither has a special claim: each reports a property of its own material. The second law offers a way out. The efficiency of a reversible engine depends only on how hot its two reservoirs are, and not on what the engine is made of. So let the engine be the thermometer. The picture to keep in mind is a ladder of ideal engines, each running on the heat rejected by the one above. If all of them do the same amount of work, the rungs are equally spaced, and the bottom of the ladder, where no heat is left, is absolute zero.

## Definition

Let a reversible engine work in cycles between two bodies, absorbing heat $Q_1$ from the hotter and rejecting $Q_2$ to the colder, both positive and in joules. The **thermodynamic temperatures** $T_1$ and $T_2$ of the two bodies are defined by

$$
\frac{T_1}{T_2} = \left(\frac{Q_1}{Q_2}\right)_\text{rev} .
$$

This fixes only *ratios*. To obtain numbers, one temperature must be given a value, or the size of the unit must be fixed in some other way. From 1954 the triple point of water was exactly $273.16\unit{K}$. Since 2019 the kelvin, the unit of the scale, is defined by an exact value of the Boltzmann constant, $k_\text{B} = 1.380649\times10^{-23}\unit{J/K}$, and the triple point has become a measured quantity ([thermometry](../temperature-and-heat/thermometry.md)).

## Why the definition is consistent

One could define anything; the question is whether the definition can contradict itself. Label bodies by any provisional thermometer whatever, with readings $\theta$. By [Carnot's theorem](carnot-theorem.md) all reversible engines between the same two bodies have the same ratio of heats, so there is a function $g$, the same for all engines, with

$$
\frac{Q_1}{Q_2} = g(\theta_1, \theta_2) .
$$

Take three bodies, $\theta_1 > \theta_2 > \theta_3$. Let one reversible engine work between 1 and 2, and a second between 2 and 3, absorbing exactly the heat $Q_2$ rejected by the first. Body 2 is left unchanged, so the pair is a reversible engine between 1 and 3. Since $Q_1/Q_3 = (Q_1/Q_2)(Q_2/Q_3)$,

$$
g(\theta_1, \theta_3) = g(\theta_1, \theta_2)\,g(\theta_2, \theta_3) .
$$

The left side does not contain $\theta_2$, so it must drop out on the right. Divide by the second factor and hold $\theta_3$ at a fixed reference value $\theta_0$:

$$
g(\theta_1, \theta_2) = \frac{g(\theta_1, \theta_0)}{g(\theta_2, \theta_0)} = \frac{f(\theta_1)}{f(\theta_2)}, \qquad f(\theta) = g(\theta, \theta_0) .
$$

(If a body is colder than the reference, the engine runs the other way and the same relation holds.) The ratio of heats is always a ratio of two values of one function, each belonging to one body. That is all the definition needs: call $f(\theta)$, up to a constant factor, the temperature $T$. Since a reversible engine rejects less heat than it absorbs, $Q_1 > Q_2$, the hotter body has the larger $T$.

**A choice remains.** Any increasing function of $f$ would order bodies equally well. William Thomson, later Lord Kelvin, first proposed in 1848 a scale on which a given heat falling by one degree always yields the same work. In modern terms that scale is proportional to $\ln T$, and it puts the limit of cold at minus infinity. After heat was recognized as convertible into work, he changed in the early 1850s to the simple form used today.

## The ladder of engines

With $T = f$, a reversible engine that absorbs $Q_1$ at $T_1$ and rejects $Q_2$ at $T_2$ does the work

$$
W = Q_1 - Q_2 = Q_1\left(1 - \frac{T_2}{T_1}\right) = \frac{Q_1}{T_1}\,(T_1 - T_2) .
$$

In a series of engines, each fed by the last, the factor $Q/T$ is the same for all of them. So the work of each is proportional to its temperature step alone. Equal work means equal degrees.

![A ladder of five reversible engines, marked R. The first absorbs 600 J at 600 K and does 100 J of work; each of the others absorbs the heat rejected by the one above and also does 100 J. The band widths, proportional to the heat, shrink evenly with temperature and point to zero heat at 0 K.](../../../figures/thermodynamics/second-law/kelvin-scale-engine-ladder.svg)

In the figure $Q/T = 1\unit{J/K}$ all the way down. The first engine has efficiency $1/6$, the last $1/2$, although all do the same $100\unit{J}$: each gets less heat than the one before. A sixth engine would have to turn its whole $100\unit{J}$ into work, rejecting nothing.

## Equality with the ideal-gas scale

Nobody measures temperature by building Carnot engines. What makes the scale practical is that it coincides with the scale of the ideal gas.

Let $\Theta$ be the temperature defined by an ideal gas, $pV = nR\Theta$, whose internal energy depends on $\Theta$ only, and carry that gas around a [Carnot cycle](carnot-cycle.md) between $\Theta_h$ and $\Theta_c$, with volumes $V_1 \to V_2$ on the hot isotherm and $V_3 \to V_4$ on the cold one. The heats are

$$
Q_h = nR\Theta_h\ln\frac{V_2}{V_1}, \qquad Q_c = nR\Theta_c\ln\frac{V_3}{V_4} .
$$

On a reversible adiabat $nC_V\,\dd\Theta = -p\,\dd V$, so $(C_V/R)\,\dd\Theta/\Theta = -\dd V/V$. Integrate this between $\Theta_h$ and $\Theta_c$. The left side is the same for both adiabats, even if $C_V$ depends on temperature. Hence $V_3/V_2 = V_4/V_1$, or $V_2/V_1 = V_3/V_4$, and the logarithms are equal. Therefore

$$
\frac{T_h}{T_c} = \frac{Q_h}{Q_c} = \frac{\Theta_h}{\Theta_c} .
$$

The two scales are proportional, and identical once they share one reference value. A gas thermometer, extrapolated to low density, thus measures thermodynamic temperature.

## Worked example: temperature from heat

Suppose we had a reversible engine and could measure heats. Run it between a bath of unknown temperature and water at its triple point, $273.16\unit{K}$.

- **A hot bath.** The engine absorbs $1366\unit{J}$ from the bath and rejects $1000\unit{J}$ at the triple point. Then $T = 273.16\times1366/1000 = 373.1\unit{K}$, close to boiling water.
- **A cold bath.** It absorbs $1000\unit{J}$ at the triple point and rejects only $15.45\unit{J}$ to the bath. Then $T = 273.16\times0.01545 = 4.22\unit{K}$, the boiling point of helium.

No property of the engine's working substance was used. **Check on dimensions:** the ratio of heats is a pure number, so $T$ has the unit of the reference temperature.

## Absolute zero and below

Heats $Q_1$ and $Q_2$ are positive, so all temperatures defined in this way have the same sign, taken as positive. The value $T = 0$ is the limit in which the engine rejects no heat, with efficiency 1. The [Kelvin–Planck statement](kelvin-planck-statement.md) excludes such an engine, and the [third law](../thermodynamic-potentials/third-law.md) adds that no finite series of steps reaches that temperature.

Physicists nevertheless speak of *negative* absolute temperatures. Some systems, such as nuclear spins in a magnetic field, have a highest possible energy. When more than half of the spins are in the upper state, adding energy lowers the entropy, and the general formula $1/T = \partial S/\partial U$ gives $T < 0$. Such a system is not colder than zero. It is hotter than any body at positive temperature, since heat flows from it to all of them. Ordinary matter, whose kinetic energy has no upper bound, cannot do this in equilibrium.

## Common mistakes

- **Using the definition for real engines.** For an irreversible engine $Q_1/Q_2$ is *smaller* than $T_1/T_2$. Only reversible heats define the scale.
- **Thinking the scale depends on ideal gases.** The definition does not mention them; the gas is only a convenient way to realize it.
- **Taking ratios in degrees Celsius.** Water at $80^\circ\mathrm{C}$ is not twice as hot as at $40^\circ\mathrm{C}$; the ratio is $353/313 = 1.13$.
- **"The second law fixes the size of the kelvin."** It fixes the ratios. The unit is a convention.

## Connections

This page builds on [Carnot's theorem](carnot-theorem.md). The constancy of $Q/T$ down the ladder is the seed of the [Clausius inequality](clausius-inequality.md) and of [entropy](entropy.md). From here on, the $T$ in every formula of this section is the thermodynamic temperature.
