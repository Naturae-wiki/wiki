---
id: thermodynamics/second-law/carnot-cycle
title: "Carnot cycle"
summary: "Two isotherms and two adiabats, and the efficiency 1 - T_c/T_h for an ideal gas."
prerequisites: [thermodynamics/second-law/heat-engines, thermodynamics/first-law/adiabatic-process, thermodynamics/first-law/isothermal-process]
tags: [thermodynamics, cycles, carnot]
references:
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 5, sections \"Heat engines\" and \"More about Heat Engines\"."
  - title: "Carnot cycle"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Carnot_cycle"
    license: "CC-BY-SA-4.0"
    note: "The four stages, the efficiency and Carnot's proposal of 1824."
aliases: [ciclo di Carnot]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
What would the best possible heat engine look like? Sadi Carnot asked this in 1824, when steam engines were being improved by trial and error. His answer rests on one observation: whenever heat drops from a hot body to a cooler one without doing anything, a chance to do work is lost for good. So the ideal engine must never let heat cross a temperature gap. It takes heat in while exactly as hot as the source, gives heat out while exactly as cold as the sink, and changes its own temperature in between without exchanging any heat at all. That recipe fixes the cycle completely: two steps at constant temperature, joined by two steps with no heat. This is the **Carnot cycle**. This page follows it for an ideal gas and computes its efficiency.

## The four steps

The working substance is $n$ moles of an ideal gas in a cylinder with a frictionless piston. There are two reservoirs, at absolute temperatures $T_h$ and $T_c < T_h$, in kelvins. Every step is carried out slowly enough to be reversible.

1. **Isothermal expansion**, $V_1 \to V_2$, touching the hot reservoir. The gas pushes the piston and absorbs heat $Q_h$ at $T_h$.
2. **Adiabatic expansion**, $V_2 \to V_3$, insulated. The gas goes on pushing, now at the expense of its internal energy, and cools to $T_c$.
3. **Isothermal compression**, $V_3 \to V_4$, touching the cold reservoir. The piston is pushed in and the gas releases heat $Q_c$ at $T_c$.
4. **Adiabatic compression**, $V_4 \to V_1$, insulated. The gas warms back to $T_h$ and the cycle closes.

![The four steps of a Carnot cycle, with volumes to scale for 1 mol of a monatomic gas between 600 K and 300 K. The dashed line marks the piston at the start of each step, the thick bar at the end. Heat enters only in step 1 and leaves only in step 3.](../../../figures/thermodynamics/second-law/carnot-cycle-four-steps.svg)

Why does this yield any net work, when the gas is expanded and then squeezed back to the same volume? Because it is squeezed while cold. At a given volume the pressure of a cold gas is lower, so the return trip costs less work than the outward trip delivered. In the figure the gas pushes the piston out from $10\unit{L}$ to $57\unit{L}$ while hot or cooling, and is pushed back over the same distance while cold or warming.

On the $p$–$V$ diagram the cycle is a thin, curved quadrilateral, traversed clockwise. Its area is the net work.

![The Carnot cycle on the $p$–$V$ diagram: two isotherms joined by two adiabats.](../../../figures/thermodynamics/second-law/carnot-cycle-pv.svg)

## Heat and work in each step

Let $R = 8.314\unit{J/(mol\,K)}$ be the gas constant and $C_V$ the molar heat capacity at constant volume. The internal energy of an ideal gas depends only on $T$, so on an [isotherm](../first-law/isothermal-process.md) $\Delta U = 0$ and heat equals work. On an [adiabat](../first-law/adiabatic-process.md) $Q = 0$ and the work done by the gas equals the drop in $U$. With $Q_h$ and $Q_c$ both taken as positive amounts:

| Step | Heat absorbed | Work done by the gas |
|---|---|---|
| 1 → 2 | $Q_h = nRT_h\ln(V_2/V_1)$ | $nRT_h\ln(V_2/V_1)$ |
| 2 → 3 | $0$ | $nC_V(T_h - T_c)$ |
| 3 → 4 | $-Q_c = -nRT_c\ln(V_3/V_4)$ | $-nRT_c\ln(V_3/V_4)$ |
| 4 → 1 | $0$ | $-nC_V(T_h - T_c)$ |

The two adiabatic works cancel, whatever the volumes. The net work is therefore

$$
W = nRT_h\ln\frac{V_2}{V_1} - nRT_c\ln\frac{V_3}{V_4} = Q_h - Q_c,
$$

as the first law requires for a cycle.

## Efficiency

The two logarithms turn out to be equal. On a reversible adiabat of a gas with constant heat capacities $TV^{\gamma-1}$ is constant, where $\gamma = C_p/C_V$ (the final result holds without this restriction). For steps 2 and 4,

$$
T_hV_2^{\gamma-1} = T_cV_3^{\gamma-1}, \qquad T_hV_1^{\gamma-1} = T_cV_4^{\gamma-1} .
$$

Divide the first equation by the second. The temperatures cancel:

$$
\left(\frac{V_2}{V_1}\right)^{\gamma-1} = \left(\frac{V_3}{V_4}\right)^{\gamma-1} \quad\Rightarrow\quad \frac{V_2}{V_1} = \frac{V_3}{V_4} .
$$

So the logarithms in $Q_h$ and $Q_c$ are the same and drop out of their ratio:

$$
\frac{Q_c}{Q_h} = \frac{T_c}{T_h} .
$$

The efficiency $\eta = W/Q_h = 1 - Q_c/Q_h$ of the Carnot cycle is then

$$
\eta_\text{C} = 1 - \frac{T_c}{T_h} .
$$

The amount of gas, its kind and the size of the expansion have all disappeared. Only the two temperatures remain. We found this for an ideal gas; [Carnot's theorem](carnot-theorem.md) shows that it holds for any working substance, and that no engine between the same two reservoirs can do better.

## Worked example

Take $1\unit{mol}$ of a monatomic gas, with $C_V = \tfrac32R$ and $\gamma = \tfrac53$, working between $600\unit{K}$ and $300\unit{K}$, with $V_1 = 10\unit{L}$ and $V_2 = 20\unit{L}$. These are the values drawn in the four-step figure.

- **Volumes.** $V_3 = V_2(T_h/T_c)^{1/(\gamma-1)} = 20\times2^{1.5} = 56.6\unit{L}$ and $V_4 = 10\times2^{1.5} = 28.3\unit{L}$.
- **Heat in.** $Q_h = 8.314\times600\times\ln2 = 3458\unit{J}$.
- **Heat out.** $Q_c = 8.314\times300\times\ln2 = 1729\unit{J}$.
- **Net work.** $W = 3458 - 1729 = 1729\unit{J}$, so $\eta = 1729/3458 = 0.50$, equal to $1 - 300/600$.
- **Adiabatic work.** $\tfrac32\times8.314\times300 = 3741\unit{J}$, given out in step 2 and taken back in step 4. It is more than twice the net work, so in a real machine even modest friction in these two strokes would eat up a large part of the gain.

For a more practical case, take steam at $550^\circ\mathrm{C}$ ($823\unit{K}$) and cooling water at $30^\circ\mathrm{C}$ ($303\unit{K}$): $\eta_\text{C} = 1 - 303/823 = 63\,\%$. Real steam plants reach about $40\,\%$.

## Checks and consequences

- **Equal temperatures.** If $T_c = T_h$ the efficiency is zero: with a single temperature there is no work to be had, in agreement with the [Kelvin–Planck statement](kelvin-planck-statement.md).
- **The limit of 100 %.** $\eta_\text{C} \to 1$ only if $T_c \to 0$ or $T_h \to \infty$. Neither can be reached.
- **Which temperature to change?** Starting from $600\unit{K}$ and $300\unit{K}$, lowering $T_c$ by $10\unit{K}$ gives $\eta_\text{C} = 0.517$, while raising $T_h$ by $10\unit{K}$ gives only $0.508$. Cooling the cold side helps more per kelvin, but the environment sets its temperature. That is why engineers push $T_h$ up to what materials can stand.
- **Running it backwards.** Every step is reversible, so the cycle can be traversed the other way. It then absorbs $Q_c$ at $T_c$, consumes $W$ and delivers $Q_h$ at $T_h$: an ideal [refrigerator or heat pump](refrigerators-and-heat-pumps.md).

## Common mistakes and limits

- **Using degrees Celsius.** The ratio $T_c/T_h$ makes sense only with absolute temperatures. With $550$ and $30$ the formula would give a nonsensical $95\,\%$.
- **Forgetting the adiabats.** They contribute no net work, but without them the gas, with only the two reservoirs to deal with, would have to change temperature while exchanging heat across a gap.
- **Taking $\eta_\text{C}$ as the efficiency of any reversible cycle.** It belongs to cycles that exchange heat at only two temperatures. A cycle such as the [Otto cycle](otto-cycle.md) takes in heat over a range of temperatures and does worse than a Carnot cycle between its extremes.
- **Trying to build one.** Heat crosses a vanishing temperature difference only infinitely slowly, so an exact Carnot engine delivers zero power. It is a yardstick, not a design.

## Connections

This page builds on [heat engines](heat-engines.md) and on the isothermal and adiabatic processes. On a [temperature–entropy diagram](temperature-entropy-diagrams.md) the cycle becomes a simple rectangle. The relation $Q_c/Q_h = T_c/T_h$ is the basis of the [thermodynamic temperature scale](thermodynamic-temperature-scale.md) and, written as $Q_h/T_h = Q_c/T_c$, the first hint of [entropy](entropy.md).
