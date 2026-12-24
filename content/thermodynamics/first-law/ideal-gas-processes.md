---
id: thermodynamics/first-law/ideal-gas-processes
title: "Ideal gas processes"
summary: "Overview of isochoric, isobaric, isothermal and adiabatic processes with heat, work and energy change for each."
prerequisites: [thermodynamics/first-law/specific-heats-of-gases]
tags: [thermodynamics, ideal-gas, processes]
references:
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 12.2 \"First law of Thermodynamics: Thermal Energy and Work\": isobaric, isochoric, isothermal and adiabatic processes."
aliases: [trasformazioni dei gas ideali, trasformazioni dei gas perfetti]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Heat a gas in a sealed bottle, heat it under a loose piston, let it push slowly in a warm bath, or let it push inside a thermos. The same gas, starting from the same state, does something different each time. In each case one thing is held fixed: the volume, the pressure, the temperature, or the heat exchanged, which is kept at zero. These are the four basic **ideal gas processes**, and most engine cycles are built from them. The picture to keep in mind is a fork in the road. Heat that enters a gas can stay as internal energy or leave as work, and the kind of process decides how it is shared.

## The tools

Three relations are enough. Take $n$ moles of an ideal gas at pressure $p$ (in pascals), volume $V$ (in cubic metres) and absolute temperature $T$ (in kelvins).

1. **The gas law**, $pV = nRT$, with $R = 8.314\unit{J/(mol\,K)}$.
2. **The [first law](first-law-of-thermodynamics.md)**, $\Delta U = Q - W$, where $Q$ is the heat absorbed by the gas and $W$ the work it does.
3. **The internal energy** depends only on temperature. For a constant molar heat capacity $C_V$,

$$
\Delta U = nC_V\,\Delta T .
$$

The third relation holds in *every* process of an ideal gas, not only at constant volume. $U$ is a function of the state, so its change depends only on the two end temperatures ([free expansion](free-expansion.md) shows why the volume does not enter).

We assume the processes are reversible. Then $p$ is defined all along the way and

$$
W = \int_{V_1}^{V_2}p\,\dd V .
$$

The recipe is always the same: use the constraint to do the integral, find $\Delta U$ from the temperatures, and get $Q$ from the first law.

## The four processes

**Isochoric, $V$ constant.** Nothing moves, so $W = 0$ and $Q = \Delta U = nC_V\,\Delta T$. The gas law gives $p_2/p_1 = T_2/T_1$.

**Isobaric, $p$ constant.** The pressure comes out of the integral, and $p\,\Delta V = nR\,\Delta T$ by the gas law:

$$
W = p\,(V_2 - V_1) = nR\,\Delta T, \qquad Q = \Delta U + W = n(C_V + R)\,\Delta T = nC_p\,\Delta T .
$$

Here $C_p = C_V + R$ is the molar heat capacity at constant pressure ([specific heats of gases](specific-heats-of-gases.md)). The volume follows $V_2/V_1 = T_2/T_1$.

**[Isothermal](isothermal-process.md), $T$ constant.** Now $\Delta U = 0$, and with $p = nRT/V$,

$$
Q = W = nRT\int_{V_1}^{V_2}\frac{\dd V}{V} = nRT\ln\frac{V_2}{V_1} .
$$

**[Adiabatic](adiabatic-process.md), $Q = 0$.** The first law alone gives $W = -\Delta U = -nC_V\,\Delta T$. The path is $pV^\gamma = \text{const}$ with $\gamma = C_p/C_V$, or equivalently $TV^{\gamma-1} = \text{const}$.

## Summary

| Process | Constant | Path on $p$–$V$ | $W$ | $Q$ | $\Delta U$ |
|---|---|---|---|---|---|
| isochoric | $V$ | vertical line | $0$ | $nC_V\Delta T$ | $nC_V\Delta T$ |
| isobaric | $p$ | horizontal line | $p\,\Delta V = nR\Delta T$ | $nC_p\Delta T$ | $nC_V\Delta T$ |
| isothermal | $T$ | hyperbola $pV = \text{const}$ | $nRT\ln(V_2/V_1)$ | $= W$ | $0$ |
| adiabatic | $pV^\gamma$ | steeper than the hyperbola | $-nC_V\Delta T$ | $0$ | $nC_V\Delta T$ |

![The four basic processes of an ideal gas on the $p$–$V$ diagram, starting from the same state: the adiabat is steeper than the isotherm.](../../../figures/thermodynamics/first-law/four-processes.svg)

The diagram shows the work at a glance, as the area under each path. For the same expansion the isobar has the most area under it, then the isotherm, then the adiabat. The adiabat lies below the isotherm because the gas cools as it expands.

## Recognizing the process

A problem rarely names the process. Look at what the apparatus holds fixed.

- **Rigid closed vessel:** isochoric. A sealed can thrown in a fire is an example, and its rising pressure is the danger.
- **Cylinder with a freely sliding piston:** isobaric. The gas pressure balances the atmosphere plus the weight of the piston, and neither changes.
- **Thin metal walls, a large bath and a slow piston:** isothermal, because heat has time to flow.
- **Good insulation, or a stroke too quick for heat to flow:** adiabatic. If the pressure also stays nearly uniform in the gas, the process is close to reversible and $pV^\gamma = \text{const}$ applies.

These are idealizations. A real stroke loses some heat and a real piston has some friction, but the ideal case gives a first estimate and a standard to judge the machine by.

## Worked example: one gas, four processes

Take $1.0\unit{mol}$ of a monatomic gas ($C_V = \frac32R$, $\gamma = \frac53$) at $300\unit{K}$ and $100\unit{kPa}$. Its volume is $nRT/p = 24.9\unit{L}$. Heat it to $450\unit{K}$ in the first two processes, and let it expand to $1.5$ times its volume in the last two.

- **Isochoric.** $Q = \Delta U = \frac32R\times150 = 1.87\unit{kJ}$; the pressure rises to $150\unit{kPa}$.
- **Isobaric.** $W = R\times150 = 1.25\unit{kJ}$ and $\Delta U = 1.87\unit{kJ}$, so $Q = 3.12\unit{kJ}$. The volume grows by the factor $1.5$.
- **Isothermal.** $Q = W = R\times300\times\ln1.5 = 1.01\unit{kJ}$; the pressure falls to $66.7\unit{kPa}$.
- **Adiabatic.** $T_2 = 300\times1.5^{-2/3} = 229\unit{K}$, so $W = \frac32R\times71.1 = 0.89\unit{kJ}$ and $\Delta U = -0.89\unit{kJ}$. The pressure falls to $50.9\unit{kPa}$.

![Heat Q, change of internal energy ΔU and work W, in kilojoules, in the four processes of the example. In each group the first bar is the sum of the other two. The isochoric process has no work, the isothermal one no change of internal energy, the adiabatic one no heat.](../../../figures/thermodynamics/first-law/four-processes-ledger.svg)

In every group of the figure, $Q = \Delta U + W$. In the isobaric process the fraction of the heat that becomes work is $W/Q = R/C_p$, whatever the temperatures: $\frac25$ for a monatomic gas and $\frac27$ for a diatomic one near room temperature.

## Closing a loop

The processes can be joined into a [cycle](cyclic-processes.md), which gives a strong check. Heat the gas at constant volume to $450\unit{K}$, let it expand isothermally until the pressure is back to $100\unit{kPa}$, then cool it at constant pressure to $300\unit{K}$.

| Step | $Q$ (J) | $W$ (J) | $\Delta U$ (J) |
|---|---|---|---|
| isochoric | $+1871$ | $0$ | $+1871$ |
| isothermal at $450\unit{K}$ | $+1517$ | $+1517$ | $0$ |
| isobaric | $-3118$ | $-1247$ | $-1871$ |
| whole cycle | $+270$ | $+270$ | $0$ |

The internal energy returns to its starting value, and the net work equals the net heat, as they must. Of the $3388\unit{J}$ taken in, only $270\unit{J}$, or $8\%$, become work.

## Checks and common mistakes

- **Dimensions.** $nR\,\Delta T$ is in $\mathrm{mol\cdot J/(mol\,K)\cdot K} = \mathrm J$, like every entry of the table.
- **Small steps.** For $V_2 = V_1 + \Delta V$ with tiny $\Delta V$, the logarithm becomes $\Delta V/V_1$ and the isothermal work reduces to $p\,\Delta V$. All paths agree when they are short enough for $p$ not to change.
- **"$\Delta U = nC_V\Delta T$ is only for constant volume."** For an ideal gas it is general. What is special at constant volume is that $Q$ equals it.
- **Using $Q = nC_p\Delta T$ everywhere.** It needs constant pressure. In an adiabatic process $\Delta T \neq 0$ and $Q = 0$.
- **Forgetting signs.** In a compression $W < 0$; on cooling at constant volume $Q < 0$.
- **Applying the table to sudden processes.** The expression for $\Delta U$ survives, but the work integrals need a path. A free expansion has $W = 0$, not $nRT\ln(V_2/V_1)$.

The model assumes an ideal gas with constant heat capacities. Near condensation or at high pressure the gas law fails, and over hundreds of kelvins $C_V$ itself changes.

## Connections

This page builds on [specific heats of gases](specific-heats-of-gases.md). All four cases are members of one family, the [polytropic process](polytropic-process.md) $pV^k = \text{const}$, with $k = \infty$, $0$, $1$ and $\gamma$ in the order of the table. Two isotherms and two adiabats make the [Carnot cycle](../second-law/carnot-cycle.md); two isochores and two adiabats make the [Otto cycle](../second-law/otto-cycle.md). The matching entropy changes are on the page about the [entropy of an ideal gas](../second-law/entropy-of-an-ideal-gas.md).
