---
id: thermodynamics/second-law/thermodynamic-temperature-scale
title: "Thermodynamic temperature scale"
summary: "Kelvin's absolute scale defined from Carnot efficiencies, independent of any substance."
prerequisites: [thermodynamics/second-law/carnot-theorem]
tags: [thermodynamics, temperature, second-law]
aliases: [scala termodinamica delle temperature, scala assoluta delle temperature]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
[Carnot's theorem](carnot-theorem.md) makes it possible to define temperature without reference to any particular substance. This **thermodynamic** (or absolute, or Kelvin) **temperature scale** was proposed by William Thomson, Lord Kelvin, in 1848.

## Definition

For a reversible engine operating between two reservoirs, the ratio of heats exchanged depends only on the reservoirs. Define the ratio of their thermodynamic temperatures by

$$
\frac{T_1}{T_2} = \left(\frac{Q_1}{Q_2}\right)_\text{rev}
$$

This fixes temperatures up to a common factor, which is set by assigning a value to one reference state. Historically the triple point of water was set to $273.16\unit{K}$; since 2019 the kelvin is defined through the Boltzmann constant ([thermometry](../temperature-and-heat/thermometry.md)).

## Consistency

Consider three reservoirs at $T_1 > T_2 > T_3$ and reversible engines between 1–2 and 2–3, the second absorbing exactly the heat rejected by the first. Together they form a reversible engine between 1 and 3, so

$$
\frac{Q_1}{Q_3} = \frac{Q_1}{Q_2}\cdot\frac{Q_2}{Q_3}
$$

The ratio must therefore factorize as $f(T_1)/f(T_3)$, which justifies the definition.

## Equality with the ideal-gas scale

For a [Carnot cycle](carnot-cycle.md) with an ideal gas, the heats are $Q_h = nRT_h\ln(V_2/V_1)$ and $Q_c = nRT_c\ln(V_3/V_4)$ with $T$ measured on the ideal-gas scale, and their ratio is $T_c/T_h$. Hence the thermodynamic scale and the ideal-gas scale agree, once the same reference point is used. This is why gas thermometers, extrapolated to zero density, measure thermodynamic temperature.

## Absolute zero

Since $Q_c \ge 0$ for a reversible engine, the thermodynamic temperature cannot be negative: $T = 0$ is a lower bound. A reversible engine rejecting no heat would have its cold reservoir at $T = 0$; the [third law](../thermodynamic-potentials/third-law.md) states that this temperature cannot be reached in a finite number of steps.

## Negative temperatures?

Some systems with an upper bound on their energy, such as nuclear spins in a magnetic field, can be prepared in states described by negative absolute temperatures. These are not "colder than zero" but hotter than any positive temperature: heat flows from them to any positive-temperature body. They do not contradict the scale above, which applies to systems whose energy is unbounded above.
