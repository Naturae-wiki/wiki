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
  - title: "Otto cycle"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Otto_cycle"
    license: "CC-BY-SA-4.0"
    note: "Four-stroke patent of Beau de Rochas (1861), steps of the cycle, heat capacity ratios 1.4 and 1.3, knock."
aliases: [ciclo Otto]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
In a petrol engine a mixture of air and fuel is squeezed, set alight by a spark, and allowed to push the piston back out. Why bother to squeeze it first? Compression costs work, and the fuel holds the same energy whether it is squeezed or not. The answer is that a gas heated in a small space has room to expand, and expansion is what turns heat into work. The more the gas is compressed beforehand, the further it can expand afterwards, the more it cools on the way, and the less heat is thrown out with the exhaust. The **Otto cycle** is the simplest model that shows this. It strips the engine down to four ideal steps and gives an efficiency that depends on just one design number, the compression ratio.

## From the engine to the model

The real engine works in four strokes of the piston: intake of the mixture, compression, power and exhaust. The principle was patented by Alphonse Beau de Rochas in 1861; Nikolaus Otto built the first engine that made it practical, in 1876.

The *air-standard* model makes three simplifications. The working substance is a fixed amount of air, treated as an ideal gas with constant heat capacities. Burning is replaced by heat $Q_h$ supplied from outside. Exhaust and intake are replaced by cooling at constant volume, in which heat $Q_c$ is given out. With $V_1$ the largest volume and $V_2$ the smallest, the steps are:

1. **1 → 2, adiabatic compression** from $V_1$ to $V_2$ (compression stroke).
2. **2 → 3, heating at constant volume** $V_2$. The mixture burns so fast that the piston hardly moves.
3. **3 → 4, adiabatic expansion** from $V_2$ back to $V_1$ (power stroke).
4. **4 → 1, cooling at constant volume** $V_1$. The exhaust valve opens and the hot gas is replaced by fresh.

The strokes are treated as adiabatic because they last only milliseconds, and as reversible, which is a further idealization.

![The Otto cycle on the $p$–$V$ diagram: two adiabats joined by two isochores. The numbers mark the corners used in the text.](../../../figures/thermodynamics/second-law/otto-cycle.svg)

## Efficiency

Let the gas be $n$ moles with molar heat capacity $C_V$ at constant volume and $\gamma = C_p/C_V$, and let $T_1, \dots, T_4$ be the absolute temperatures at the four corners, in kelvins. At constant volume no work is done, so the heats are changes of internal energy:

$$
Q_h = nC_V(T_3 - T_2), \qquad Q_c = nC_V(T_4 - T_1) .
$$

Define the **compression ratio** $r = V_1/V_2$. On a reversible [adiabat](../first-law/adiabatic-process.md) $TV^{\gamma-1}$ is constant. For the two adiabats,

$$
T_2 = T_1\,r^{\gamma-1}, \qquad T_3 = T_4\,r^{\gamma-1} .
$$

Subtract the first from the second: $T_3 - T_2 = (T_4 - T_1)\,r^{\gamma-1}$. The efficiency, net work divided by heat supplied, is therefore

$$
\eta_\text{Otto} = 1 - \frac{Q_c}{Q_h} = 1 - \frac{T_4 - T_1}{T_3 - T_2} = 1 - \frac{1}{r^{\gamma-1}} .
$$

The amount of heat, the amount of gas and the size of the engine have all cancelled. Burning more fuel per cycle gives more work, but not a better *fraction* of work.

![Ideal Otto efficiency against compression ratio for three values of the heat capacity ratio: 5/3 (dashed), 1.4 (solid) and 1.3 (dotted). The shaded band marks compression ratios typical of petrol engines. At a ratio of 10 with cool air the ideal efficiency is 60.2 %. The curves rise steeply at first and then flatten.](../../../figures/thermodynamics/second-law/otto-efficiency-compression-ratio.svg)

**Checks.** With no compression, $r = 1$, the formula gives $\eta = 0$: the gas is heated and cooled at the same volume, and does no work. For $r \to \infty$, $\eta \to 1$. The exponent $\gamma - 1$ is a pure number, as it must be. The gain flattens out: going from $r = 8$ to $9$ adds about 2.0 percentage points with $\gamma = 1.4$, going from $12$ to $13$ only 1.2.

## Worked example

Take $r = 10$, $\gamma = 1.4$, air entering at $T_1 = 300\unit{K}$ and $p_1 = 100\unit{kPa}$, and $1800\unit{kJ}$ of heat per kilogram of air. For air the specific heat at constant volume is $718\unit{J/(kg\,K)}$.

| Corner | How | $T$ | $p$ |
|---|---|---|---|
| 1 | given | $300\unit{K}$ | $0.10\unit{MPa}$ |
| 2 | $T_1r^{0.4}$, $p_1r^{1.4}$ | $754\unit{K}$ | $2.5\unit{MPa}$ |
| 3 | $T_2 + 1\,800\,000/718$ | $3261\unit{K}$ | $10.9\unit{MPa}$ |
| 4 | $T_3/r^{0.4}$ | $1298\unit{K}$ | $0.43\unit{MPa}$ |

- **Heat rejected:** $718\times(1298 - 300) = 717\unit{kJ/kg}$.
- **Net work:** $1800 - 717 = 1083\unit{kJ/kg}$, so $\eta = 1083/1800 = 0.602$, equal to $1 - 10^{-0.4}$.
- **Work of the strokes:** the expansion gives $718\times(3261 - 1298) = 1409\unit{kJ/kg}$ and the compression takes $718\times454 = 326\unit{kJ/kg}$. The difference is again $1083$. Compression costs less than a quarter of what expansion returns, because the gas is far cooler when it is squeezed.

At the start $1\unit{kg}$ of air fills $0.861\unit{m^3}$, and the piston sweeps nine tenths of that. So the net work per unit of swept volume is $1083/(0.9\times0.861) \approx 1400\unit{kJ/m^3}$. A two-litre engine would yield $2.8\unit{kJ}$ per cycle. At $3000$ revolutions per minute it completes $25$ cycles a second, since each takes two revolutions, and the ideal power is $70\unit{kW}$. A real one delivers perhaps half.

## Why real engines do worse

Petrol cars turn roughly $25$ to $35\,\%$ of the fuel energy into work, the best somewhat more. The main reasons are:

- **Heat capacity rises with temperature.** Hot burned gas has $\gamma$ nearer $1.3$ than $1.4$, and at $r = 10$ this alone brings the ideal value from $60$ to $50\,\%$. It also means that the peak temperature is well below the $3261\unit{K}$ of the example.
- **Heat escapes through the cylinder walls**, which have to be cooled to survive.
- **Burning takes time**, so the heat is not all added at the smallest volume.
- **Friction, and pumping** the gas in and out, use up work, most noticeably at low load.

## The limit set by knock

If compression is so useful, why stop at $r \approx 10$? The trouble is the fuel. After the spark, a flame spreads across the cylinder. The mixture ahead of it is compressed further by the expanding burned gas and may become so hot that it ignites by itself, all at once, before the flame arrives. This is **knock**. It sends pressure waves through the cylinder and can damage the piston. The higher the compression ratio, the hotter the mixture and the greater the risk. Petrol engines therefore use ratios of about $8$ to $12$, some modern ones a little more. Fuels with a higher octane number resist knock better. Their advantage is not a larger energy content but the higher $r$ they allow. The [Diesel cycle](diesel-cycle.md) avoids the problem by compressing air alone and adding the fuel at the end.

## Comparison with Carnot

Since $r^{\gamma-1} = T_2/T_1$, the efficiency can be written $\eta_\text{Otto} = 1 - T_1/T_2$. This looks like the [Carnot](carnot-cycle.md) formula, but $T_2$ is the temperature at the end of *compression*, not the highest in the cycle. A Carnot engine between the extremes of the example would reach $1 - 300/3261 = 0.91$. The Otto cycle falls short because it takes in its heat over a whole range, from $754$ to $3261\unit{K}$, and rejects it over another, from $1298$ down to $300\unit{K}$.

## Common mistakes

- **Inserting the peak temperature in $1 - T_1/T_2$.** Check which corner is meant.
- **Confusing the volume ratio with the pressure ratio.** At $r = 10$ the pressure rises 25 times, not 10.
- **Thinking that more fuel raises the ideal efficiency.** It raises the work per cycle.
- **Confusing knock with ignition before the spark**, called *pre-ignition*. Each can bring on the other, but knock normally comes after the spark.

## Connections

This page builds on [heat engines](heat-engines.md) and on the adiabatic process. The cycle is drawn against entropy in [temperature–entropy diagrams](temperature-entropy-diagrams.md), and compared with other ideal cycles in the pages on the Diesel and the [Stirling and Brayton](stirling-and-brayton-cycles.md) cycles.
