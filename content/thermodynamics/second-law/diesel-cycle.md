---
id: thermodynamics/second-law/diesel-cycle
title: "Diesel cycle"
summary: "The idealized compression-ignition cycle and its efficiency."
prerequisites: [thermodynamics/second-law/otto-cycle]
tags: [thermodynamics, cycles, engines]
aliases: [ciclo Diesel]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
The **Diesel cycle** is the idealized cycle of the compression-ignition engine, developed by Rudolf Diesel in the 1890s. Air alone is compressed until it is hot enough to ignite the fuel injected into it.

## The cycle

1. **Adiabatic compression** of air from $V_1$ to $V_2$, compression ratio $r = V_1/V_2$ (typically $15$ – $22$).
2. **Isobaric heating** from $V_2$ to $V_3$: fuel is injected and burns while the piston moves out, roughly at constant pressure. $r_c = V_3/V_2$ is the **cut-off ratio**.
3. **Adiabatic expansion** from $V_3$ to $V_1$.
4. **Isochoric cooling** at $V_1$ (exhaust).

![The Diesel cycle: heat is added at constant pressure (top horizontal segment) instead of constant volume.](../../../figures/thermodynamics/second-law/diesel-cycle.svg)

## Efficiency

With $Q_h = nC_p(T_3 - T_2)$ and $Q_c = nC_V(T_4 - T_1)$, and using the adiabats and the isobar to express all temperatures in terms of $T_1$:

$$
\eta_\text{Diesel} = 1 - \frac{1}{r^{\gamma-1}}\,\frac{r_c^\gamma - 1}{\gamma\,(r_c - 1)}
$$

The second factor is larger than 1 for $r_c > 1$, so at the **same** compression ratio a Diesel cycle is less efficient than an [Otto cycle](otto-cycle.md). It wins in practice because it can use much higher compression ratios without knocking.

**Example.** $r = 18$, $r_c = 2$, $\gamma = 1.4$: $r^{\gamma-1} = 18^{0.4} \approx 3.18$, the second factor is $(2^{1.4} - 1)/(1.4\cdot1) \approx 1.16$, so $\eta \approx 1 - 1.16/3.18 \approx 63\,\%$. An Otto cycle with $r = 10$ gives $60\,\%$.

## Ignition by compression

At $r = 18$, air at $300\unit{K}$ reaches $300\cdot18^{0.4} \approx 950\unit{K}$ at the end of compression, above the autoignition temperature of diesel fuel (about $500\unit{K}$): no spark plug is needed ([adiabatic process](../first-law/adiabatic-process.md)).

## Real engines

Real diesel engines reach $40$ – $50\,\%$ (large marine engines over $50\,\%$), more than petrol engines. Their higher pressures require heavier construction, and combustion at high temperature produces nitrogen oxides and soot that need after-treatment.
