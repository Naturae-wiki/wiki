---
id: thermodynamics/second-law/stirling-and-brayton-cycles
title: "Stirling and Brayton cycles"
summary: "Regenerative Stirling and gas-turbine Brayton cycles."
prerequisites: [thermodynamics/second-law/otto-cycle]
tags: [thermodynamics, cycles, engines]
aliases: [cicli Stirling e Brayton, ciclo Stirling, ciclo Brayton]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Two other ideal cycles describe important engines: the **Stirling cycle**, which can in principle reach the Carnot efficiency, and the **Brayton cycle** of gas turbines and jet engines.

## Stirling cycle

Robert Stirling's engine (1816) is an external-combustion engine with a sealed working gas. The ideal cycle has two isotherms and two isochores:

1. isothermal compression at $T_c$;
2. isochoric heating from $T_c$ to $T_h$;
3. isothermal expansion at $T_h$;
4. isochoric cooling from $T_h$ to $T_c$.

The key device is the **regenerator**, a porous matrix through which the gas passes between the hot and cold spaces. The heat released in step 4 is stored in it and given back in step 2. With a perfect regenerator, heat is exchanged with the outside only on the isotherms, and the efficiency equals the Carnot value $1 - T_c/T_h$.

Stirling engines are quiet, can use any heat source (solar, biomass, radioisotope) and also work in reverse as cryocoolers. Their drawback is low power per unit weight.

## Brayton cycle

The Brayton (or Joule) cycle describes gas turbines:

1. adiabatic compression in a compressor, pressure ratio $r_p = p_2/p_1$;
2. isobaric heating in the combustion chamber;
3. adiabatic expansion through a turbine (and, in a jet engine, a nozzle);
4. isobaric cooling (in an open cycle, the exhaust is released and fresh air taken in).

![The Brayton cycle: two adiabats joined by two isobars.](../../../figures/thermodynamics/second-law/brayton-cycle.svg)

Its efficiency depends only on the pressure ratio:

$$
\eta_\text{Brayton} = 1 - \frac{1}{r_p^{(\gamma-1)/\gamma}}
$$

**Example.** $r_p = 20$, $\gamma = 1.4$: $\eta = 1 - 20^{-0.286} \approx 58\,\%$ ideal; real turbines reach about $40\,\%$.

## Combined cycles

The exhaust of a gas turbine is still very hot (about $600^\circ\mathrm{C}$). In a **combined-cycle** power plant it boils water for a steam turbine (a Rankine cycle). The two cycles together use a wider temperature range and reach about $60\,\%$, the most efficient way to make electricity from fuel.
