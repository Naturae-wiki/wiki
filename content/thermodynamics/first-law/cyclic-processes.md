---
id: thermodynamics/first-law/cyclic-processes
title: "Cyclic processes"
summary: "Cycles on the p-V diagram, net work as enclosed area, and zero change of state functions."
prerequisites: [thermodynamics/first-law/first-law-of-thermodynamics, thermodynamics/first-law/thermodynamic-work]
tags: [thermodynamics, cycles]
references:
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 12.4 \"Applications of Thermodynamics: Heat Engines, Heat Pumps, and Refrigerators\"."
  - title: "Thermodynamic cycle"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Thermodynamic_cycle"
    license: "CC-BY-SA-4.0"
    note: "Net work as enclosed area, equal to net heat; clockwise power cycles and counterclockwise heat pump cycles; zero net change of state functions."
aliases: [trasformazioni cicliche, cicli termodinamici]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A gas that pushes a piston once does some work and stops. To run a car or a power station the push must be repeated thousands of times, and that means bringing the gas back to where it began. A **cyclic process**, or cycle, is a sequence of changes that returns a system to its initial state. Think of a hiker on a round trip: at the end the altitude is what it was at the start, but the legs know the difference. In the same way every property of the gas comes back to its first value, while heat and work, which record the journey, need not add up to zero. This page shows what the first law says about cycles and how to read them on a diagram.

## The first law for a cycle

The [internal energy](internal-energy.md) $U$ is a function of the state. The final state of a cycle is the initial one, so $\Delta U = 0$, or in symbols

$$
\oint\dd U = 0,
$$

where the circle on the integral means "once round a closed path". The [first law](first-law-of-thermodynamics.md), $\Delta U = Q - W$, becomes

$$
Q_\text{net} = W_\text{net} .
$$

Here $Q_\text{net}$ is the heat absorbed minus the heat given up, and $W_\text{net}$ the work done by the system minus the work done on it, all in joules. This holds for any substance and any cycle, reversible or not. The same argument applies to the temperature, the pressure, the volume and the [entropy](../second-law/entropy.md): each has zero net change.

It is useful to separate the heat into the total $Q_\text{in} > 0$ absorbed and the total $Q_\text{out} > 0$ given up. Then

$$
W_\text{net} = Q_\text{in} - Q_\text{out} .
$$

## Net work is the enclosed area

Suppose the cycle is [quasi-static](quasi-static-processes.md), so that it can be drawn as a closed curve on the $p$–$V$ diagram, with $p$ the pressure and $V$ the volume. Split the curve at its smallest volume $V_a$ and its largest volume $V_b$. Take the simple case of a loop run clockwise, with one upper branch $p_\text{up}(V)$ and one lower branch $p_\text{low}(V)$. The gas expands along the upper branch and is compressed along the lower one:

$$
W_\text{net} = \int_{V_a}^{V_b}p_\text{up}\,\dd V + \int_{V_b}^{V_a}p_\text{low}\,\dd V
= \int_{V_a}^{V_b}\left(p_\text{up} - p_\text{low}\right)\dd V .
$$

The second integral is negative, because it runs towards smaller volume. The result is the area between the branches, the **area enclosed by the loop**.

![A cycle on the $p$–$V$ plane: the work done in expansion (upper path) exceeds that absorbed in compression (lower path) by the enclosed area.](../../../figures/thermodynamics/first-law/cycle-area.svg)

The direction of travel decides the sign:

- **Clockwise**, $W_\text{net} > 0$. The gas expands at high pressure and is compressed at low pressure. The cycle turns heat into work: a [heat engine](../second-law/heat-engines.md).
- **Counterclockwise**, $W_\text{net} < 0$. Work must be supplied, and it can be used to carry heat from a cold body to a warm one: a [refrigerator or heat pump](../second-law/refrigerators-and-heat-pumps.md).

To get work out, then, the gas must be hotter on its way out than on its way back. At equal volume a higher pressure means a higher temperature, so for an ideal gas there is no other way of opening up a loop. If a loop crosses itself like a figure of eight, one part counts as positive and the other as negative.

## Worked example: a rectangular cycle

A monatomic ideal gas follows a rectangle: from state 1 ($200\unit{kPa}$, $10\unit{L}$) it expands at constant pressure to state 2 ($20\unit{L}$), cools at constant volume to state 3 ($100\unit{kPa}$), is compressed at constant pressure to state 4 ($10\unit{L}$), and is heated at constant volume back to state 1.

We need $U = \frac32nRT = \frac32pV$ for this gas, and $1\unit{kPa}\times1\unit{L} = 1\unit{J}$. On each side, $W$ is $p\,\Delta V$, $\Delta U$ is $\frac32\Delta(pV)$, and $Q = \Delta U + W$.

| Side | $\Delta U$ (J) | $W$ (J) | $Q$ (J) |
|---|---|---|---|
| 1 → 2 | $+3000$ | $+2000$ | $+5000$ |
| 2 → 3 | $-3000$ | $0$ | $-3000$ |
| 3 → 4 | $-1500$ | $-1000$ | $-2500$ |
| 4 → 1 | $+1500$ | $0$ | $+1500$ |
| whole cycle | $0$ | $+1000$ | $+1000$ |

The net work is $1000\unit{J}$, equal to the area of the rectangle, $100\unit{kPa}\times10\unit{L}$. The heat absorbed is $Q_\text{in} = 5000 + 1500 = 6500\unit{J}$, and the heat given up is $Q_\text{out} = 3000 + 2500 = 5500\unit{J}$.

![Left: the rectangular cycle, run clockwise, with heat entering on the top and left sides and leaving on the right and bottom sides. Right: heat (solid dark), work (hatched) and change of internal energy (pale) for each side and for the whole cycle. The changes of internal energy cancel, and the net heat equals the net work, 1000 J.](../../../figures/thermodynamics/first-law/rectangular-cycle-ledger.svg)

## Efficiency and power

The **efficiency** of an engine cycle is the fraction of the absorbed heat that becomes net work:

$$
\eta = \frac{W_\text{net}}{Q_\text{in}} = 1 - \frac{Q_\text{out}}{Q_\text{in}} .
$$

In the example $\eta = 1000/6500 = 15.4\%$. More than five sixths of the heat goes straight through the engine.

**Comparison with the ideal.** The temperature is proportional to $pV$, so state 2 is four times as hot as state 4. A [Carnot cycle](../second-law/carnot-cycle.md) between these extreme temperatures would reach $1 - \frac14 = 75\%$. The rectangle does much worse because it takes in much of its heat, and rejects much of its heat, at intermediate temperatures.

The **power** is the net work per cycle times the number of cycles per second. A four-stroke engine completes one cycle every two turns of the shaft. At $3000$ revolutions per minute that is $25$ cycles per second, and $1000\unit{J}$ per cycle would give $25\unit{kW}$.

## Checks

- **Dimensions.** An area on the diagram is pressure times volume, $\mathrm{Pa\cdot m^3 = J}$.
- **Limiting case.** Shrink the rectangle until its two pressures are equal. The gas goes out and back along one line, the area vanishes, and so does the net work.
- **Entropy.** The temperature doubles along 1 → 2, halves along 2 → 3, halves again along 3 → 4 and doubles along 4 → 1. The molar heat capacity is $\frac52R$ on the constant-pressure sides and $\frac32R$ on the others. The entropy changes are $+\frac52$, $-\frac32$, $-\frac52$ and $+\frac32$ times $nR\ln2$, which add up to zero, although the net heat does not.

## Why heat must be rejected

A single process can turn heat entirely into work. An [isothermal expansion](isothermal-process.md) of an ideal gas does so, but it leaves the gas spread out, and it cannot go on for ever. Closing the cycle means compressing the gas, and to do that for less work than was gained the gas must first be cooled. The first law alone would allow $Q_\text{out} = 0$. That it can never be zero is the content of the [Kelvin–Planck statement](../second-law/kelvin-planck-statement.md) of the second law.

## Common mistakes

- **Dividing by the net heat.** The efficiency uses $Q_\text{in}$. Dividing by $Q_\text{net}$ gives $100\%$ for every cycle.
- **"$\Delta U = 0$, so nothing happened."** The gas is unchanged, but energy has moved between the bodies around it.
- **"$\Delta U = 0$ on each side."** Only the sum around the loop vanishes.
- **Treating a real engine as a closed cycle.** A car engine throws out its gas and takes in fresh air. The closed cycle with a fixed gas is a model that replaces combustion and exhaust with heating and cooling.
- **Reading the area for a violent process.** Enclosed area equals work only for quasi-static cycles; $Q_\text{net} = W_\text{net}$ always holds.

## Connections

This page builds on [thermodynamic work](thermodynamic-work.md) and the [first law](first-law-of-thermodynamics.md). The sides of common cycles are the [ideal gas processes](ideal-gas-processes.md). Practical cycles are treated in [Otto](../second-law/otto-cycle.md), [Diesel](../second-law/diesel-cycle.md) and [Stirling and Brayton](../second-law/stirling-and-brayton-cycles.md). [Temperature–entropy diagrams](../second-law/temperature-entropy-diagrams.md) give a second picture of a cycle, in which the enclosed area is the net heat.
