---
id: thermodynamics/second-law/stirling-and-brayton-cycles
title: "Stirling and Brayton cycles"
summary: "Regenerative Stirling and gas-turbine Brayton cycles."
prerequisites: [thermodynamics/second-law/otto-cycle]
tags: [thermodynamics, cycles, engines]
aliases: [cicli Stirling e Brayton, ciclo Stirling, ciclo Brayton]
references:
  - title: "Stirling engine"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Stirling_engine"
    license: "CC-BY-SA-4.0"
    note: "Patent of 1816, role of the regenerator, sealed working gas, low power for the weight, use in submarines, solar power and cryocoolers."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
The [Otto](otto-cycle.md) and [Diesel](diesel-cycle.md) cycles describe engines that burn fuel inside a cylinder. Two other ideal cycles start from different ideas. The **Stirling cycle** keeps the same gas sealed inside for good, heats it through a wall, and saves heat from one part of the cycle to use in another. The **Brayton cycle** gives up the cylinder altogether: gas streams without pause through a compressor, a burner and a turbine, each doing a single job. The first shows how a cycle can match the Carnot efficiency without looking like a Carnot cycle. The second is the model for jet engines and gas-fired power stations, and shows why large machines can deliver less than their ideal cycle suggests.

## The Stirling cycle

Robert Stirling patented his air engine in 1816. In its ideal form, $n$ moles of an ideal gas pass between two volumes, $V_1 > V_2$, and two temperatures, $T_h > T_c$, in kelvins:

1. **1 → 2, isothermal compression** at $T_c$, giving out heat $Q_c$.
2. **2 → 3, heating at constant volume** $V_2$, from $T_c$ to $T_h$.
3. **3 → 4, isothermal expansion** at $T_h$, taking in heat $Q_h$.
4. **4 → 1, cooling at constant volume** $V_1$, from $T_h$ back to $T_c$.

No work is done at constant volume. On the isotherms the internal energy of an ideal gas does not change, so heat equals work:

$$
Q_h = nRT_h\ln\frac{V_1}{V_2}, \qquad Q_c = nRT_c\ln\frac{V_1}{V_2}, \qquad W = nR(T_h - T_c)\ln\frac{V_1}{V_2} ,
$$

with $R = 8.314\unit{J/(mol\,K)}$. Steps 2 and 4 exchange heat too, $Q_r = nC_V(T_h - T_c)$ in each, where $C_V$ is the molar heat capacity at constant volume. The two amounts are equal, because $C_V$ does not depend on volume.

## The regenerator

What the cold gas needs in step 2 is just what the hot gas gives up in step 4. Stirling's key device, the **regenerator**, exploits this. It is a porous mass of metal through which the gas passes on its way between the hot and the cold space. It stores heat in one direction and returns it in the other. One end stays hot and the other cold, so at each place the gas meets metal of almost its own temperature.

If the regenerator were perfect, the outside would supply only $Q_h$, and

$$
\eta = \frac{W}{Q_h} = \frac{T_h - T_c}{T_h} = 1 - \frac{T_c}{T_h},
$$

the Carnot value. This does not contradict [Carnot's theorem](carnot-theorem.md): seen from outside, heat is exchanged at only two temperatures, and every step is reversible. If the regenerator returns only a fraction $e$ of $Q_r$, the source must supply the rest:

$$
\eta = \frac{W}{Q_h + (1 - e)\,Q_r} .
$$

![Ideal Stirling cycle of 1 mol of helium between 300 K and 900 K. Left: pressure against volume, with two isotherms (solid) and two steps at constant volume (dashed). Right: temperature against entropy. The two dashed curves are the same curve shifted sideways, so the shaded heat taken in from 2 to 3 equals the heat given up from 4 to 1. The regenerator stores it in between.](../../../figures/thermodynamics/second-law/stirling-cycle-regenerator.svg)

**Worked example.** One mole of helium, $C_V = \frac32R$, works between $300$ and $900\unit{K}$ with $V_1/V_2 = 2$, as in the figure.

- Heat from the source: $Q_h = 8.314\times900\times\ln2 = 5187\unit{J}$. Work: $W = 8.314\times600\times\ln2 = 3458\unit{J}$.
- Heat through the regenerator: $Q_r = 1.5\times8.314\times600 = 7483\unit{J}$, more than comes from the source.
- With $e = 1$, $\eta = 3458/5187 = 66.7\,\%$. With $e = 0.95$ it is $62.2\,\%$. Without a regenerator it is $27.3\,\%$.

More than half of the ideal engine's efficiency rests on this one component.

## Stirling engines in practice

Because the heat comes through a wall, any source hot enough will do: a burner, focused sunlight, the decay of a radioactive material. The sealed gas can be chosen freely, and helium and hydrogen, which carry heat well, are favourites. No exhaust valves are needed and nothing burns in the cylinder, so the engine is quiet; some submarines use it. Driven backwards by a motor, the cycle pumps heat and serves as a *cryocooler*.

Real engines fall well short of the ideal. Heat needs a temperature difference and time to pass through the walls, and the pistons move continuously, which rounds off the corners of the cycle. The result is low power for the weight, which is one reason why the engine has not replaced petrol and diesel engines in ordinary cars.

## The Brayton cycle

In a gas turbine the steps happen at the same time in different places, and a fixed portion of air passes through them in turn:

1. **1 → 2, adiabatic compression** in the compressor, from pressure $p_1$ to $p_2$. The **pressure ratio** is $r_p = p_2/p_1$.
2. **2 → 3, heating at constant pressure** in the combustion chamber.
3. **3 → 4, adiabatic expansion** through the turbine back to $p_1$. The turbine drives the compressor, and what is left is the useful output.
4. **4 → 1, cooling at constant pressure.** In an open engine the exhaust simply leaves and fresh air comes in.

![The Brayton cycle: two adiabats joined by two isobars.](../../../figures/thermodynamics/second-law/brayton-cycle.svg)

Both heats are exchanged at constant pressure, so $Q_h = nC_p(T_3 - T_2)$ and $Q_c = nC_p(T_4 - T_1)$. On a reversible [adiabat](../first-law/adiabatic-process.md) $T$ is proportional to $p^{(\gamma-1)/\gamma}$, with $\gamma = C_p/C_V$. Both adiabats join the same two pressures, so with $a = r_p^{(\gamma-1)/\gamma}$ we have $T_2 = aT_1$ and $T_3 = aT_4$. Then $T_3 - T_2 = a(T_4 - T_1)$, and

$$
\eta_\text{Brayton} = 1 - \frac{Q_c}{Q_h} = 1 - \frac1a = 1 - \frac{1}{r_p^{(\gamma-1)/\gamma}} .
$$

**Check.** For $r_p = 1$ the efficiency is zero. Since $p \propto V^{-\gamma}$ along the compression, $a$ equals $(V_1/V_2)^{\gamma-1}$: this is the Otto formula written with pressures.

**Worked example.** Take $r_p = 20$, $\gamma = 1.4$, $c_p = 1005\unit{J/(kg\,K)}$, air at $T_1 = 300\unit{K}$ and turbine inlet at $T_3 = 1600\unit{K}$. Then $a = 20^{0.2857} = 2.354$, $T_2 = 706\unit{K}$ and $T_4 = 680\unit{K}$. The turbine gives $1005\times920 = 925\unit{kJ/kg}$ and the compressor takes $1005\times406 = 408\unit{kJ/kg}$. The net work is $517$ and the heat supplied $898\unit{kJ/kg}$, so $\eta = 57.5\,\%$, equal to $1 - 1/2.354$.

## Why losses hurt a gas turbine

In the example the compressor swallows $44\,\%$ of the turbine's work. The output is a difference between two large numbers, and a modest loss in each becomes a large loss in the result. Suppose compressor and turbine are each $88\,\%$ efficient. The compressor now needs $408/0.88 = 464\unit{kJ/kg}$, the turbine gives only $0.88\times925 = 814$, and the net work drops to $350\unit{kJ/kg}$. The air leaves the compressor warmer, at $761\unit{K}$, so only $843\unit{kJ/kg}$ of heat is needed. The efficiency is $350/843 = 41.5\,\%$.

![Brayton cycle with air entering at 300 K and the turbine at 1600 K. Left: efficiency against pressure ratio; right: net work per kilogram of air. Solid curves are ideal; dashed curves have a compressor and a turbine that are each 88 % efficient. Dots mark a pressure ratio of 20. The ideal efficiency keeps rising, but the work has a maximum, and with losses the efficiency levels off too.](../../../figures/thermodynamics/second-law/brayton-efficiency-and-work.svg)

The figure shows another limit. The ideal efficiency depends on $r_p$ but not on $T_3$, yet the *work* per kilogram has a maximum, here near $r_p = 19$. At very high ratios compression alone brings the air close to $T_3$, and little heat can be added. A hotter turbine inlet allows more work and higher useful ratios, hence the effort spent on cooled turbine blades.

The exhaust in the example with losses is still at $790\unit{K}$. Letting it raise steam for a second turbine gives a *combined cycle*, treated as engines in series in [heat engines](heat-engines.md), with an efficiency of about $60\,\%$.

## Common mistakes

- **Expecting the Carnot efficiency without a regenerator.** Two isotherms alone do not suffice; the heat of steps 2 and 4 must be recycled.
- **Confusing pressure ratio with compression ratio.** A pressure ratio of $20$ is a volume ratio of $20^{1/1.4} = 8.5$.
- **Reading efficiency as power.** The most efficient $r_p$ is not the one with the greatest work per kilogram.

## Connections

This page builds on the Otto cycle. Both cycles are easiest to compare on a [temperature–entropy diagram](temperature-entropy-diagrams.md), and the [Carnot cycle](carnot-cycle.md) is the yardstick for both.
