---
id: energy-engineering/thermal-power-and-refrigeration/vapour-compression-refrigeration
title: Vapour-compression refrigeration
summary: "The cycle of refrigerators and heat pumps on a pressure-enthalpy diagram, real performance and refrigerants."
prerequisites: [thermodynamics/second-law/refrigerators-and-heat-pumps, energy-engineering/thermal-power-and-refrigeration/steam-properties]
tags: [refrigeration, heat-pump, refrigerant, pressure-enthalpy-diagram]
aliases: [ciclo frigorifero a compressione di vapore, macchina frigorifera a compressione, diagramma pressione-entalpia]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Vapor-compression refrigeration"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Vapor-compression_refrigeration
    license: CC-BY-SA-4.0
    note: "Compared: the four processes, constant enthalpy in the valve, flash below one half, superheat and subcooling, typical COP 2 to 5, ozone and warming effects of refrigerants."
---

A liquid takes in a great deal of heat when it boils, and gives it back when it condenses. The temperature at which this happens depends on the pressure. So let one fluid boil at low pressure, where it is colder than the food in a refrigerator, and condense at high pressure, where it is hotter than the kitchen. Heat then flows by itself in both places, from the food into the fluid and from the fluid into the room. The work is needed in between, to raise the vapour from the low pressure to the high one. This is the **vapour-compression cycle**, used in most refrigerators, air conditioners and heat pumps. Their energy balance and ideal limits are treated in [refrigerators and heat pumps](../../thermodynamics/second-law/refrigerators-and-heat-pumps.md); here we compute what the cycle really does.

## The four processes

The fluid is called the **refrigerant**. Its states are numbered as in the figure, and the names of the regions are those used for [steam](steam-properties.md): saturated liquid, wet mixture, saturated and superheated vapour.

- **1 to 2, compressor.** Vapour is compressed from the evaporation pressure $P_e$ to the condensation pressure $P_c$. In the ideal case the entropy $s$ is constant.
- **2 to 3, condenser.** At constant pressure $P_c$ the vapour first cools, then condenses, giving heat to the warm side.
- **3 to 4, expansion valve.** The liquid is throttled to $P_e$. Part of it flashes into vapour and the mixture becomes cold.
- **4 to 1, evaporator.** At constant pressure $P_e$ the rest of the liquid boils, taking heat from the cold side.

In the *basic* cycle state 1 is saturated vapour and state 3 is saturated liquid.

![The basic cycle on the pressure-enthalpy diagram of the refrigerant R134a, to scale, evaporating at −10 °C and condensing at 40 °C. The thin curve is the saturation line. The dashed line from 1 to 2s is a reversible adiabatic compression; the line from 1 to 2 joins the end states of a real one with isentropic efficiency 0.70. The pressure scale is logarithmic.](../../../figures/energy-engineering/thermal-power-and-refrigeration/pressure-enthalpy-refrigeration-cycle.svg)

## Reading energies as lengths

Each component runs in steady flow. Neglect changes of kinetic and potential energy. Per kilogram of fluid, the first law says that heat received minus work done by the fluid equals the rise in specific [enthalpy](../../thermodynamics/thermodynamic-potentials/enthalpy.md) $h$, in $\mathrm{kJ/kg}$. Below, $q_c$, $q_h$ and $w$ are positive magnitudes.

- Evaporator, no work: the heat taken from the cold side is $q_c = h_1 - h_4$.
- Compressor, assumed adiabatic: the work supplied is $w = h_2 - h_1$.
- Condenser, no work: the heat delivered to the warm side is $q_h = h_2 - h_3$.
- Valve, no work and negligible heat: $h_4 = h_3$. This is the [throttling](../../thermodynamics/thermodynamic-potentials/joule-thomson-effect.md) process.

All four are horizontal distances on a diagram with $h$ on the horizontal axis. That is why refrigeration engineers use pressure against enthalpy: heat exchangers are horizontal lines, the valve is a vertical line, and the energies can be measured with a ruler.

Since $h_4 = h_3$, the two **coefficients of performance** are

$$
K_\text{R} = \frac{q_c}{w} = \frac{h_1 - h_3}{h_2 - h_1}, \qquad
K_\text{HP} = \frac{q_h}{w} = \frac{h_2 - h_3}{h_2 - h_1} = K_\text{R} + 1 .
$$

The first is for a refrigerator, the second for a heat pump. The last step holds because $h_2 - h_3 = (h_2 - h_1) + (h_1 - h_3)$. Both are pure numbers.

A real compressor needs more work than the reversible one between the same inlet state and outlet pressure. Its **isentropic efficiency** is $\eta_s = (h_{2s} - h_1)/(h_2 - h_1)$, so

$$
h_2 = h_1 + \frac{h_{2s} - h_1}{\eta_s} .
$$

If the machine must remove heat at the rate $\dot Q_c$, in $\mathrm{kW}$, the mass flow is $\dot m = \dot Q_c/q_c$. The compressor must draw in the volume flow $\dot m v_1$, where $v_1$ is the specific volume of the vapour in $\mathrm{m^3/kg}$. This, more than the mass flow, sets its size.

## Worked example

A cold room needs $1.00\unit{kW}$ of cooling. The refrigerant is R134a, evaporating at $-10\unit{^\circ C}$ ($0.201\unit{MPa}$) and condensing at $40\unit{^\circ C}$ ($1.017\unit{MPa}$). Its property tables give:

- $h_1 = 392.7\unit{kJ/kg}$, $v_1 = 0.0996\unit{m^3/kg}$;
- $h_{2s} = 426.5\unit{kJ/kg}$, at the condensing pressure and the entropy of state 1;
- $h_3 = h_4 = 256.4\unit{kJ/kg}$; at $-10\unit{^\circ C}$, $h_f = 186.7$ and $h_{fg} = 206.0\unit{kJ/kg}$.

**Cooling effect.** $q_c = 392.7 - 256.4 = 136.3\unit{kJ/kg}$.

**Flash vapour.** The quality after the valve is $x_4 = (256.4 - 186.7)/206.0 = 0.338$. A third of the fluid has already evaporated, only to cool the rest.

**Ideal compressor.** $w = 426.5 - 392.7 = 33.8\unit{kJ/kg}$, so $K_\text{R} = 136.3/33.8 = 4.03$.

**Real compressor**, with $\eta_s = 0.70$: $w = 33.8/0.70 = 48.3\unit{kJ/kg}$, $h_2 = 441.0\unit{kJ/kg}$, and the vapour leaves at about $60\unit{^\circ C}$. Now $K_\text{R} = 136.3/48.3 = 2.82$.

**Size.** The mass flow is $1.00/136.3 = 7.34\unit{g/s}$, the volume drawn in is $0.73\unit{L/s}$, and the power is $1.00/2.82 = 0.355\unit{kW}$. The condenser gives off $1.355\unit{kW}$. Used as a heat pump, the same cycle has $K_\text{HP} = 3.82$.

**Check.** The reversible limit between these two temperatures is $263.15/50 = 5.26$. Both results lie below it, as they must.

## Where the performance is lost

The basic cycle with an ideal compressor reaches $4.03$, not $5.26$, and the main reason is the valve. In place of the valve, a reversible adiabatic expander would deliver $6.6\unit{kJ/kg}$ of work. It would also lower $h_4$, and so raise $q_c$, by the same amount. The coefficient would become $(136.3 + 6.6)/(33.8 - 6.6) = 5.25$, almost the limit. The small remainder comes from the peak of superheated vapour above $40\unit{^\circ C}$ at the condenser inlet. Small machines keep the valve because it is cheap and has little to wear out, and because a machine expanding a flashing liquid is hard to build.

The other large lever is the pair of temperatures. For the same refrigerant and $\eta_s = 0.70$:

| Evaporating | Condensing | Pressure ratio | $K_\text{R}$ | Reversible limit |
|---|---|---|---|---|
| −10 °C | 40 °C | 5.1 | 2.82 | 5.26 |
| 0 °C | 40 °C | 3.5 | 3.85 | 6.83 |
| −20 °C | 40 °C | 7.7 | 2.14 | 4.22 |
| −10 °C | 30 °C | 3.8 | 3.78 | 6.58 |
| −10 °C | 50 °C | 6.6 | 2.16 | 4.39 |

Each degree matters, by roughly $2$ to $4\%$ here. These are the temperatures *of the refrigerant*. They differ from those of the room and the food by the drops needed to drive heat through the [exchangers](../engineering-heat-transfer/heat-exchangers.md). Larger exchangers or better air flow bring the two closer. Lowering the evaporating temperature hurts twice: the coefficient falls, and the vapour is thinner, so the same compressor moves less of it.

**Superheat and subcooling.** Real cycles are not built around saturated states. The vapour is superheated by a few kelvin before the compressor, so that no liquid enters and damages it. The liquid is subcooled before the valve, which guarantees that only liquid reaches it and reduces flash vapour. With $5\unit{K}$ of each, and if the superheating takes place inside the cold room, $q_c$ rises to $147.9\unit{kJ/kg}$ and $K_\text{R}$ to $2.98$. Superheat picked up in the pipes outside gives no useful cooling.

## Choosing a refrigerant

The next table repeats the example, from $-10$ to $40\unit{^\circ C}$ with $\eta_s = 0.70$. The volumetric cooling effect is $q_c/v_1$.

| Refrigerant | $P_e$ (MPa) | $P_c$ (MPa) | $q_c$ (kJ/kg) | $q_c/v_1$ (kJ/L) | $K_\text{R}$ | Outlet (°C) |
|---|---|---|---|---|---|---|
| R134a | 0.201 | 1.017 | 136 | 1.37 | 2.82 | 60 |
| R1234yf | 0.222 | 1.018 | 102 | 1.28 | 2.63 | 47 |
| propane (R290) | 0.345 | 1.369 | 257 | 1.96 | 2.78 | 59 |
| isobutane (R600a) | 0.108 | 0.531 | 245 | 0.74 | 2.88 | 49 |
| ammonia (R717) | 0.291 | 1.555 | 1060 | 2.53 | 3.00 | 154 |

The coefficients are close: the temperatures decide most of it, not the fluid. The choice rests on other things. Evaporation should occur above atmospheric pressure, so that leaks do not draw air in, and the condensing pressure should be moderate. A high volumetric effect allows a small compressor. The fluid must suit the oil and the metals.

The hardest conflicts concern safety and the environment. Chlorinated fluids such as R12 damage the ozone layer and have been phased out. R134a contains no chlorine, but per kilogram it warms the climate over a hundred years more than a thousand times as much as carbon dioxide. Propane, isobutane, ammonia and R1234yf have far lower warming effects, but the hydrocarbons are highly flammable, R1234yf is mildly so, and ammonia is toxic. No fluid is best in every respect.

## Common mistakes and limits

- **Putting an isentropic line at the valve.** Throttling keeps $h$, not $s$; here $s$ rises by $0.025\unit{kJ/(kg\,K)}$.
- **Applying $\eta_s$ the wrong way round.** For a compressor the real work is larger than the ideal one.
- **Using room and food temperatures as those of the fluid.** This gives a coefficient that is too good.
- **Comparing $h$ from different tables.** The zero of $h$ is a convention. Use one source throughout.
- **Assuming that condensation always takes place.** Above the critical temperature there is none. For carbon dioxide this is about $31\unit{^\circ C}$, so on a warm day it gives up its heat as a dense gas that cools gradually.

Pressure drops, heat gained by the compressor, fans, defrosting and stops and starts lower the seasonal figure below the value of one steady cycle. What the evaporator does to the air that flows over it, including the water it removes, is the subject of [psychrometrics](psychrometrics.md).
