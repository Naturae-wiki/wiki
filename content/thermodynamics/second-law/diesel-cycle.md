---
id: thermodynamics/second-law/diesel-cycle
title: "Diesel cycle"
summary: "The idealized compression-ignition cycle and its efficiency."
prerequisites: [thermodynamics/second-law/otto-cycle]
tags: [thermodynamics, cycles, engines]
references:
  - title: "Diesel engine"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Diesel_engine"
    license: "CC-BY-SA-4.0"
    note: "Compression ratios, efficiencies of car, lorry and large two-stroke ship engines, and dates of Diesel's work."
aliases: [ciclo Diesel]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A petrol engine cannot squeeze its charge as hard as its designer would like, because the fuel is already mixed with the air and would ignite too early. Leave the fuel out, and this limit disappears. A diesel engine compresses air alone, so strongly that it becomes hot enough to light the fuel, and only then sprays the fuel in. The **Diesel cycle**, named after Rudolf Diesel, who developed the engine in the 1890s, is the ideal model of this. It differs from the [Otto cycle](otto-cycle.md) in one step: the fuel burns as it is injected, while the piston is already moving out, so the heat arrives at roughly constant *pressure* instead of constant volume. The picture to keep in mind is a piston that starts its power stroke while still being fed.

## The four steps

As in the Otto model, the working substance is a fixed amount of air, treated as an ideal gas with constant heat capacities. Burning is replaced by heat $Q_h$ from outside, and the exchange of exhaust for fresh air by cooling at constant volume, with heat $Q_c$ given out. All steps are reversible.

1. **1 → 2, adiabatic compression** from the largest volume $V_1$ to the smallest, $V_2$.
2. **2 → 3, heating at constant pressure** from $V_2$ to $V_3$. Fuel is injected and burns while the piston moves out.
3. **3 → 4, adiabatic expansion** from $V_3$ to $V_1$. This is the rest of the power stroke.
4. **4 → 1, cooling at constant volume** $V_1$.

Two pure numbers describe the cycle: the **compression ratio** $r = V_1/V_2$, typically $15$ to $22$, and the **cut-off ratio** $r_c = V_3/V_2$, which says how far the piston has moved when the supply of heat is cut off. It lies between $1$ and $r$, and grows with the amount of fuel injected.

![The Diesel cycle: heat is added at constant pressure (top horizontal segment) instead of constant volume.](../../../figures/thermodynamics/second-law/diesel-cycle.svg)

## Efficiency

Let there be $n$ moles of gas with molar heat capacities $C_V$ and $C_p$ and ratio $\gamma = C_p/C_V$, and let $T_1, \dots, T_4$ be the temperatures at the corners, in kelvins. The heat enters at constant pressure and leaves at constant volume:

$$
Q_h = nC_p(T_3 - T_2), \qquad Q_c = nC_V(T_4 - T_1) .
$$

Express every temperature through $T_1$. On a reversible [adiabat](../first-law/adiabatic-process.md) $TV^{\gamma-1}$ is constant, and at constant pressure $T$ is proportional to $V$, so

$$
T_2 = T_1r^{\gamma-1}, \qquad T_3 = r_cT_2 = r_c\,r^{\gamma-1}\,T_1 .
$$

The expansion from $V_3$ to $V_1$ has the volume ratio $V_3/V_1 = r_c/r$, hence

$$
T_4 = T_3\left(\frac{r_c}{r}\right)^{\gamma-1} = r_c\,r^{\gamma-1}\,\frac{r_c^{\gamma-1}}{r^{\gamma-1}}\,T_1 = r_c^\gamma\,T_1 .
$$

Insert these in $\eta = 1 - Q_c/Q_h$:

$$
\eta_\text{Diesel} = 1 - \frac{T_4 - T_1}{\gamma(T_3 - T_2)} = 1 - \frac{1}{r^{\gamma-1}}\,\frac{r_c^\gamma - 1}{\gamma\,(r_c - 1)} .
$$

**Check.** As $r_c \to 1$, the fraction $(r_c^\gamma - 1)/(r_c - 1)$ tends to the derivative of $x^\gamma$ at $x = 1$, which is $\gamma$. The last factor becomes $1$ and the Otto efficiency $1 - 1/r^{\gamma-1}$ returns, as it should when the heat arrives before the piston has moved.

## Why late heat is worth less

The last factor in the formula has a simple meaning. Since $x^\gamma/\gamma$ is an antiderivative of $x^{\gamma-1}$,

$$
\frac{r_c^\gamma - 1}{\gamma\,(r_c - 1)} = \frac{1}{r_c - 1}\int_1^{r_c}x^{\gamma-1}\,\dd x .
$$

It is the average of $x^{\gamma-1}$ over the injection, where $x = V/V_2$ is the position of the piston. A portion of heat added at position $x$ can expand only by the factor $r/x$ afterwards, and is converted with efficiency $1 - (x/r)^{\gamma-1}$. Heat added later has less expansion left. Because $x^{\gamma-1} > 1$ for $x > 1$, the average exceeds $1$ whenever $r_c > 1$. So **at the same compression ratio** the Diesel cycle is less efficient than the Otto cycle.

It also follows that the ideal efficiency *falls* as more fuel is burned per cycle, unlike that of the Otto cycle, which does not depend on the heat supplied.

![Left: ideal efficiency against compression ratio for cut-off ratios 1, which is the Otto cycle (solid), 2 (dashed) and 4 (dotted). Dots: Otto at ratio 10, 60 %, and Diesel at ratio 18, 63 %. Right: temperature against entropy for an Otto (solid) and a Diesel (dashed) cycle with compression ratio 18 and the same heat supplied. The Diesel cycle ends at a higher entropy and rejects the extra heat shown by the shaded strip.](../../../figures/thermodynamics/second-law/diesel-efficiency-and-heat-rejected.svg)

The right-hand panel shows the same thing on a [temperature–entropy diagram](temperature-entropy-diagrams.md), where heat is the area under a curve. The Diesel cycle takes in the same heat at lower temperatures, so it needs a wider span of entropy, and it must reject more heat to get back to the start.

## Worked example

Take $r = 18$, $r_c = 2$, $\gamma = 1.4$, and air entering at $300\unit{K}$ and $100\unit{kPa}$, with specific heats $718$ at constant volume and $1005\unit{J/(kg\,K)}$ at constant pressure.

| Corner | How | $T$ | $p$ |
|---|---|---|---|
| 1 | given | $300\unit{K}$ | $0.10\unit{MPa}$ |
| 2 | $T_1r^{0.4}$, $p_1r^{1.4}$ | $953\unit{K}$ | $5.7\unit{MPa}$ |
| 3 | $2T_2$, same pressure | $1907\unit{K}$ | $5.7\unit{MPa}$ |
| 4 | $2^{1.4}T_1$, same volume as 1 | $792\unit{K}$ | $0.26\unit{MPa}$ |

- **Heat in:** $1005\times953 = 958\unit{kJ/kg}$. **Heat out:** $718\times492 = 353\unit{kJ/kg}$.
- **Net work:** $958 - 353 = 605\unit{kJ/kg}$, so $\eta = 605/958 = 0.632$.
- **From the formula:** $18^{0.4} = 3.178$ and $(2^{1.4} - 1)/1.4 = 1.171$, so $\eta = 1 - 1.171/3.178 = 0.632$.

An Otto cycle with $r = 18$ would reach $68.5\,\%$, but with ordinary petrol it would knock. One with $r = 10$, realistic for petrol, gives $60.2\,\%$. With $r_c = 2$ the Diesel cycle overtakes that value once $r$ exceeds about $15$. The advantage lies in the higher compression ratio, not in the shape of the cycle.

## Ignition without a spark

At the end of compression the air in the example is at $953\unit{K}$. Diesel fuel ignites by itself in air at roughly $500\unit{K}$, so there is a wide margin, and a spark plug is not needed. The margin serves a purpose. Droplets must evaporate, mix and react within about a millisecond, and in a cold engine the walls take away much of the heat of compression. That is why many diesel engines have electric glow plugs for starting.

Autoignition, which is the enemy of the petrol engine, is the working principle here. The two fuels are therefore chosen for opposite qualities: petrol should resist autoignition, diesel fuel should ignite promptly.

## Comparing at the same peak

Which cycle is better depends on what is held fixed. Suppose instead that the *highest pressure and temperature* are the same, since these are what the metal must bear. For the peak of the example, $1907\unit{K}$ and $5.7\unit{MPa}$, the Otto cycle must have $r = 9$. Both cycles then share corners 1, 3 and 4 and reject the same $353\unit{kJ/kg}$. But the Otto cycle takes in only $850\unit{kJ/kg}$ against $958$, and its efficiency is $58.5\,\%$ against $63.2\,\%$. On this basis the Diesel cycle wins.

## Limits and common mistakes

- **Real efficiencies are lower.** Typical diesel engines reach $35$ to $45\,\%$, the largest slow ship engines up to about $55\,\%$. Heat lost to the walls, friction and the fall of $\gamma$ with temperature are the main causes: with $\gamma = 1.3$ the example gives $53\,\%$.
- **Constant pressure is an idealization.** In modern fast engines part of the fuel burns almost at constant volume and part at nearly constant pressure. The *dual cycle* contains both steps.
- **Confusing $r$ with $V_1/V_3$.** The compression ratio is $V_1/V_2$; the expansion from corner 3 is smaller.
- **Using $C_V$ for the heat supplied.** The gas does work during step 2, so $C_p$ belongs there. This is the origin of the $\gamma$ in the denominator.
- **"Diesels are better because the cycle is better."** At equal compression ratio the opposite holds.

## Connections

This page builds on the Otto cycle and on the [ideal gas processes](../first-law/ideal-gas-processes.md). The next page treats the [Stirling and Brayton cycles](stirling-and-brayton-cycles.md); the Brayton cycle also takes in heat at constant pressure, but rejects it at constant pressure too. The general limit for all of them is [Carnot's theorem](carnot-theorem.md).
