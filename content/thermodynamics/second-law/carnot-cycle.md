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
aliases: [ciclo di Carnot]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
The **Carnot cycle** (Sadi Carnot, 1824) is the idealized reversible cycle that exchanges heat with only two reservoirs, at temperatures $T_h$ and $T_c$. It consists of two isotherms and two adiabats.

## The four steps

For an ideal gas as working substance:

1. **Isothermal expansion** at $T_h$, from $V_1$ to $V_2$: the gas absorbs $Q_h = nRT_h\ln(V_2/V_1)$ from the hot reservoir and does equal work.
2. **Adiabatic expansion** from $V_2$ to $V_3$: the gas cools from $T_h$ to $T_c$ doing work $nC_V(T_h - T_c)$.
3. **Isothermal compression** at $T_c$, from $V_3$ to $V_4$: the gas rejects $Q_c = nRT_c\ln(V_3/V_4)$ to the cold reservoir.
4. **Adiabatic compression** from $V_4$ to $V_1$: the gas warms back to $T_h$; the work done on it cancels that of step 2.

![The Carnot cycle on the $p$–$V$ diagram: two isotherms joined by two adiabats.](../../../figures/thermodynamics/second-law/carnot-cycle-pv.svg)

## Efficiency

For the two adiabats, $T_hV_2^{\gamma-1} = T_cV_3^{\gamma-1}$ and $T_hV_1^{\gamma-1} = T_cV_4^{\gamma-1}$. Dividing, $V_2/V_1 = V_3/V_4$. Hence

$$
\frac{Q_c}{Q_h} = \frac{T_c}{T_h}, \qquad \eta_\text{C} = 1 - \frac{T_c}{T_h}
$$

The efficiency depends only on the reservoir temperatures (in kelvins), not on the working substance or the size of the cycle. [Carnot's theorem](carnot-theorem.md) shows that no engine between the same reservoirs can do better.

**Example.** Between steam at $550^\circ\mathrm{C}$ ($823\unit{K}$) and cooling water at $30^\circ\mathrm{C}$ ($303\unit{K}$): $\eta_\text{C} = 1 - 303/823 \approx 63\,\%$. Real power plants reach about $40\,\%$.

## Ways to improve efficiency

Raise $T_h$ (limited by materials) or lower $T_c$ (limited by the environment). A difference of a few degrees in $T_c$ matters: power plants on cold rivers are slightly more efficient in winter.

## Reversed Carnot cycle

Run backwards, the cycle is an ideal refrigerator or heat pump, with the maximum coefficients of performance $T_c/(T_h - T_c)$ and $T_h/(T_h - T_c)$ ([refrigerators and heat pumps](refrigerators-and-heat-pumps.md)).

## Why it is not used in practice

The isothermal steps must be infinitely slow to keep heat transfer reversible, so a Carnot engine has zero power. Its value is as a benchmark. On a [temperature–entropy diagram](temperature-entropy-diagrams.md) it is a simple rectangle.
