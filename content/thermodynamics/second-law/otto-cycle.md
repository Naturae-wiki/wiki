---
id: thermodynamics/second-law/otto-cycle
title: "Otto cycle"
summary: "The idealized petrol engine cycle and its efficiency in terms of the compression ratio."
prerequisites: [thermodynamics/second-law/heat-engines, thermodynamics/first-law/adiabatic-process]
tags: [thermodynamics, cycles, engines]
references:
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 12.4 \"Applications of Thermodynamics: Heat Engines, Heat Pumps, and Refrigerators\": the four-stroke petrol engine."
aliases: [ciclo Otto]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
The **Otto cycle** is the idealized cycle of the four-stroke spark-ignition (petrol) engine, invented by Nikolaus Otto in 1876.

## The engine and its idealization

The real four strokes are intake, compression, power and exhaust. The air-standard idealization treats the working fluid as a fixed amount of air (an ideal gas with $\gamma = 1.4$) and replaces combustion and exhaust with heat exchanges:

1. **Adiabatic compression** from $V_1$ to $V_2$ (compression stroke).
2. **Isochoric heating** at $V_2$: combustion, very fast, is modelled as heat $Q_h$ added at constant volume.
3. **Adiabatic expansion** from $V_2$ back to $V_1$ (power stroke).
4. **Isochoric cooling** at $V_1$: exhaust and intake are modelled as heat $Q_c$ rejected at constant volume.

![The Otto cycle on the $p$–$V$ diagram: two adiabats joined by two isochores.](../../../figures/thermodynamics/second-law/otto-cycle.svg)

## Efficiency

With temperatures $T_1, T_2, T_3, T_4$ at the corners, $Q_h = nC_V(T_3 - T_2)$ and $Q_c = nC_V(T_4 - T_1)$. The adiabats give $T_2 = T_1r^{\gamma-1}$ and $T_3 = T_4r^{\gamma-1}$, where $r = V_1/V_2$ is the **compression ratio**. Then

$$
\eta_\text{Otto} = 1 - \frac{T_4 - T_1}{T_3 - T_2} = 1 - \frac{1}{r^{\gamma-1}}
$$

The efficiency depends only on the compression ratio.

**Example.** $r = 10$, $\gamma = 1.4$: $\eta = 1 - 10^{-0.4} \approx 60\,\%$. Real petrol engines reach about $30\,\%$ because of friction, heat loss through the cylinder walls, incomplete combustion and the fact that the gas is not air with constant $\gamma$.

## Limits on the compression ratio

Higher $r$ means higher efficiency, but also higher temperature at the end of compression. If it is too high, the fuel–air mixture ignites spontaneously before the spark (knocking), which damages the engine. Petrol engines are limited to $r \approx 8$ – $12$; higher-octane fuels resist knocking better. Diesel engines avoid the problem by compressing air alone ([Diesel cycle](diesel-cycle.md)).

## Comparison with Carnot

The Otto cycle absorbs heat over a range of temperatures, from $T_2$ to $T_3$, and rejects it from $T_4$ down to $T_1$. A [Carnot cycle](carnot-cycle.md) between the extreme temperatures $T_3$ and $T_1$ would be more efficient: $1 - T_1/T_3 > 1 - T_1/T_2 = \eta_\text{Otto}$.
