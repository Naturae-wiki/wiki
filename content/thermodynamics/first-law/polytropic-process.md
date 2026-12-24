---
id: thermodynamics/first-law/polytropic-process
title: "Polytropic process"
summary: "Processes with p V^n = const, which include the four classical cases."
prerequisites: [thermodynamics/first-law/adiabatic-process, thermodynamics/first-law/isothermal-process]
tags: [thermodynamics, processes]
references:
  - title: "Polytropic process"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Polytropic_process"
    license: "CC-BY-SA-4.0"
    note: "Definition, special values of the index, and the band 1 < index < gamma, where work into the gas goes with heat out of it."
aliases: [trasformazione politropica, processo politropico]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Feel the cylinder of a working air compressor: it is hot, so heat is leaking out while the air is being squeezed. The compression is not adiabatic, because heat escapes, and not isothermal, because the air still warms up. Most real compressions and expansions lie somewhere in between. A **polytropic process** describes them with a single adjustable number. The picture to keep in mind is a dial, the index $k$: turn it and the path on the $p$–$V$ diagram swings from horizontal to vertical, passing through each of the basic processes on the way.

## Definition

A reversible process is polytropic if, all along it,

$$
pV^k = \text{const},
$$

where $p$ is the pressure in pascals, $V$ the volume in cubic metres, and $k$ a constant pure number, the **polytropic index**. Many books write $n$ for the index; here $n$ is the number of moles.

Taking logarithms, $\ln p + k\ln V = \text{const}$, so on a plot of $\ln p$ against $\ln V$ the path is a straight line of slope $-k$. Differentiating gives $\dd p/\dd V = -kp/V$: the larger $k$, the steeper the curve.

| $k$ | process |
|---|---|
| $0$ | isobaric ($p$ constant) |
| $1$ | [isothermal](isothermal-process.md) (ideal gas) |
| $\gamma$ | reversible [adiabatic](adiabatic-process.md) (ideal gas) |
| $\to\infty$ | isochoric ($V$ constant) |

The last row follows by writing the law as $p^{1/k}V = \text{const}$: when $k \to \infty$, $p^{1/k} \to 1$ and $V$ is constant.

![Polytropic curves through the same point for several values of the index $k$: from horizontal ($k = 0$) to vertical ($k \to \infty$).](../../../figures/thermodynamics/first-law/polytropes.svg)

For an ideal gas, substituting $p = nRT/V$ gives the temperature along the path:

$$
TV^{k-1} = \text{const}, \qquad \frac{T_2}{T_1} = \left(\frac{V_1}{V_2}\right)^{k-1} .
$$

## Work and heat

With $p = p_1V_1^k\,V^{-k}$ and $k \neq 1$, the work done by the gas is

$$
W = p_1V_1^k\int_{V_1}^{V_2}V^{-k}\,\dd V = \frac{p_1V_1^k\left(V_2^{1-k} - V_1^{1-k}\right)}{1 - k} .
$$

Since $p_1V_1^k = p_2V_2^k$, the first term in the numerator is $p_2V_2$ and the second is $p_1V_1$. Hence

$$
W = \frac{p_1V_1 - p_2V_2}{k - 1} = \frac{nR\,(T_1 - T_2)}{k - 1},
$$

where the last form is for an ideal gas with $R = 8.314\unit{J/(mol\,K)}$. The [first law](first-law-of-thermodynamics.md) then gives the heat absorbed, with $C_V$ the molar heat capacity at constant volume:

$$
Q = nC_V(T_2 - T_1) + W = n\left(C_V - \frac{R}{k - 1}\right)(T_2 - T_1) .
$$

Put $C_V = R/(\gamma - 1)$ and compare the two results. The heat is a fixed fraction of the work:

$$
Q = \frac{\gamma - k}{\gamma - 1}\,W .
$$

For $k = 1$ this says $Q = W$, as in an isothermal process; for $k = \gamma$ it says $Q = 0$.

## A constant heat capacity, sometimes negative

The heat is proportional to the temperature change, so the whole path has one molar heat capacity,

$$
C_k = C_V - \frac{R}{k - 1} = C_V\,\frac{k - \gamma}{k - 1} .
$$

![Molar heat capacity along a polytropic path of a diatomic ideal gas, in units of R, against the index k. It equals 7/2 for the isobar, diverges at the isotherm, is negative in the shaded band between the isotherm and the adiabat, vanishes at the adiabat and tends to 5/2 for large k.](../../../figures/thermodynamics/first-law/polytropic-heat-capacity.svg)

The figure shows a surprise: for $1 < k < \gamma$, $C_k$ is **negative**. In such an expansion the gas absorbs heat and yet cools. Nothing is wrong with the energy balance. The gas does more work than the heat it receives, and the difference comes out of its internal energy.

**Example.** One mole of a diatomic gas ($\gamma = 1.40$) at $300\unit{K}$ doubles its volume along $k = 1.20$, halfway between the isotherm and the adiabat. It cools to $300\times2^{-0.20} = 261\unit{K}$. The work is $W = R\times38.83/0.20 = 1614\unit{J}$ and the internal energy falls by $\frac52R\times38.83 = 807\unit{J}$, so the gas must absorb the remaining $Q = 1614 - 807 = 807\unit{J}$ from outside. Heat pays for half of the work and the gas's own energy for the other half. The heat capacity is $C_k = \frac52R - 5R = -\frac52R$.

The converse is also true: if an ideal gas changes with a constant molar heat capacity $C$, the process is polytropic. Set $nC\,\dd T = nC_V\,\dd T + p\,\dd V$ and use $nR\,\dd T = p\,\dd V + V\,\dd p$ to eliminate $\dd T$:

$$
(C - C_V)(p\,\dd V + V\,\dd p) = R\,p\,\dd V .
$$

Collect terms, with $C_V + R = C_p$, and divide by $pV$:

$$
(C - C_V)\frac{\dd p}{p} + (C - C_p)\frac{\dd V}{V} = 0 .
$$

This integrates to $pV^k = \text{const}$ with $k = (C - C_p)/(C - C_V)$. So the single index stands for a physical assumption: heat enters in a fixed proportion to the change of temperature.

## Worked example: finding k for a compressor

Air ($\gamma = 1.40$, $C_V = \frac52R$) at $1.00\unit{bar}$ and $300\unit{K}$ is compressed to one fifth of its volume. The gauge reads $8.1\unit{bar}$.

**The index.** From $p_1V_1^k = p_2V_2^k$,

$$
k = \frac{\ln(p_2/p_1)}{\ln(V_1/V_2)} = \frac{\ln8.1}{\ln5} = 1.30 .
$$

**The temperature.** $T_2 = 300\times5^{0.30} = 486\unit{K}$.

**The energies, per mole.** $W = R\,(300 - 486.2)/0.30 = -5160\unit{J}$, so $5160\unit{J}$ of work is done on the air. Its internal energy grows by $\frac52R\times186.2 = 3870\unit{J}$. The rest leaves as heat: $Q = 3870 - 5160 = -1290\unit{J}$.

**Checks.** The ratio $Q/W$ should be $(1.40 - 1.30)/0.40 = 0.25$, and $1290/5160 = 0.25$. The gas law requires $p_2/p_1 = 5\times486.2/300 = 8.10$, as measured. The work lies between that of an isothermal compression, $RT_1\ln5 = 4014\unit{J}$, and that of an adiabatic one, $5635\unit{J}$, which would end at $571\unit{K}$. Cooling the cylinder lowers $k$, and with it the work.

Two readings always give *some* value of $k$, whether or not the process is polytropic. To test the law, record pressure and volume at several points of the stroke and plot their logarithms: only if the points fall on a straight line does a single index describe the whole compression.

## Where it is used

- **Compressors and engines.** Measured cylinder pressures often follow a polytrope closely, with $k$ a little below $\gamma$; $k \approx 1.3$ is typical for air.
- **The atmosphere.** In a layer where the temperature falls linearly with height, pressure and density are related by $p \propto \rho^k$. For a fall of $6.5\unit{K/km}$, $k = 1.23$, between the isothermal value and the adiabatic $1.40$ ([atmospheric thermodynamics](../../geophysics/atmosphere-and-ocean/atmospheric-thermodynamics.md)).
- **Stars.** A star in which $p \propto \rho^{1 + 1/N}$ throughout is called a *polytrope* of index $N$. Such models describe [white dwarfs](../../astrophysics/compact-objects/white-dwarfs.md) and approximate the Sun ([stellar structure](../../astrophysics/stars/stellar-structure.md)).

In the last two cases the law compares different places at one moment. It is a relation between layers, not a process that a parcel of gas goes through.

## Limits and common mistakes

- **$k = 1$ in the work formula.** It gives $0/0$. In the limit $k \to 1$ the integral $\int V^{-k}\,\dd V$ becomes a logarithm, and $W = nRT\ln(V_2/V_1)$.
- **Confusing $k$ with $\gamma$.** $\gamma$ is a property of the gas; $k$ belongs to the process.
- **Reading a negative $C_k$ as instability.** It describes a controlled path, not the gas itself, whose $C_V$ and $C_p$ stay positive.
- **Expecting a law of nature.** The polytropic relation is a fit. In a real cylinder the heat flow changes direction during the stroke, and one $k$ is only an average.
- **Using it for sudden processes.** A [free expansion](free-expansion.md) has no path, so no index.

## Connections

This page builds on the [isothermal](isothermal-process.md) and [adiabatic](adiabatic-process.md) processes and gathers all the [ideal gas processes](ideal-gas-processes.md) into one formula. Replacing the adiabats of the [Diesel cycle](../second-law/diesel-cycle.md) and its relatives by polytropes with $k < \gamma$ is a first step from an ideal engine towards a real one.
