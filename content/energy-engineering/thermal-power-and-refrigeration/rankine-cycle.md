---
id: energy-engineering/thermal-power-and-refrigeration/rankine-cycle
title: Rankine cycle
summary: "The steam power cycle: pump, boiler, turbine and condenser, with reheat and feedwater heating to raise efficiency."
prerequisites: [energy-engineering/thermal-power-and-refrigeration/steam-properties, thermodynamics/second-law/heat-engines]
tags: [steam, power-cycle, turbine, efficiency]
aliases: [ciclo Rankine, ciclo di Rankine, ciclo Hirn]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: Rankine cycle
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Rankine_cycle
    license: CC-BY-SA-4.0
    note: "Checked: the four processes, efficiency as net work over heat input, pump work about 1 to 3 % of turbine output, and the purpose of reheat and regeneration."
---

A steam power plant pushes water round a closed loop. A pump raises the liquid to high pressure, a boiler turns it into hot steam, the steam drives a turbine, and a condenser turns the exhaust back into liquid. The trick is in the change of phase. Pumping a liquid takes little work, because its volume is small; expanding a vapour through the same pressure ratio gives a lot, because its volume is large. The turbine therefore needs to give back only a small part of its work to keep the loop going. The **Rankine cycle** is the ideal model of this loop, and the starting point for coal, nuclear, biomass and many solar thermal plants.

## The four processes

The state numbers are those of the figure. All quantities are per kilogram of water, in $\mathrm{kJ/kg}$, and here $w_t$, $w_p$, $q_\text{in}$ and $q_\text{out}$ are all positive magnitudes, with directions given in words.

- **1 to 2, pump:** saturated liquid is compressed from the condenser pressure $P_1$ to the boiler pressure $P_2$, reversibly and adiabatically.
- **2 to 3, boiler:** the water is heated, evaporated and usually superheated at constant pressure $P_2$.
- **3 to 4, turbine:** the steam expands to $P_1$, reversibly and adiabatically, so $s_4 = s_3$.
- **4 to 1, condenser:** the exhaust condenses at constant pressure $P_1$ and gives heat to cooling water or air.

![Top: the plant and the numbering of the states. Bottom: the ideal cycle drawn to scale on a temperature-entropy diagram, for a boiler at 10 MPa and 540 °C and a condenser at 10 kPa. States 1 and 2 almost coincide at this scale. The thin curve is the saturation line. Dashed lines show a reheat at 2 MPa, from 5 to 6, followed by a second expansion to 7.](../../../figures/energy-engineering/thermal-power-and-refrigeration/rankine-cycle-diagram.svg)

## Work, heat and efficiency

Each component runs in steady flow. Neglect changes of kinetic and potential energy. The [first law](../../thermodynamics/first-law/first-law-of-thermodynamics.md) then says that heat received minus work done by the fluid equals its rise in specific [enthalpy](../../thermodynamics/thermodynamic-potentials/enthalpy.md) $h$. The boiler and condenser do no work, and the pump and turbine are adiabatic, so

$$
q_\text{in} = h_3 - h_2, \quad w_t = h_3 - h_4, \quad q_\text{out} = h_4 - h_1, \quad w_p = h_2 - h_1 .
$$

For the reversible adiabatic pump, $\dd h = T\dd s + v\dd P$ with $\dd s = 0$. The specific volume $v$ of the liquid hardly changes, so it comes out of the integral:

$$
w_p = \int_{P_1}^{P_2} v\,\dd P \approx v_1\,(P_2 - P_1) .
$$

With $v$ in $\mathrm{m^3/kg}$ and $P$ in $\mathrm{kPa}$ the product is in $\mathrm{kJ/kg}$, because $1\unit{kPa\,m^3} = 1\unit{kJ}$.

The efficiency is that of any [heat engine](../../thermodynamics/second-law/heat-engines.md), net work divided by heat supplied:

$$
\eta = \frac{w_t - w_p}{q_\text{in}} = 1 - \frac{h_4 - h_1}{h_3 - h_2} .
$$

The second form follows because the four energies balance: $w_t - w_p = (h_3 - h_2) - (h_4 - h_1)$.

### Mean temperature of heat supply

A second expression shows how to improve the cycle. Heating at constant pressure is reversible within the fluid, so $q_\text{in} = \int_2^3 T\dd s$. Define the mean temperature $T_m$ by $q_\text{in} = T_m\,(s_3 - s_2)$. In the condenser, wet steam gives up heat at the constant temperature $T_1$, so $q_\text{out} = T_1\,(s_4 - s_1)$. In the ideal cycle $s_1 = s_2$ and $s_3 = s_4$; the entropy differences cancel and

$$
\eta = 1 - \frac{T_1}{T_m} ,
$$

with temperatures in kelvin. This holds if the turbine exhaust is not superheated. It looks like the [Carnot](../../thermodynamics/second-law/carnot-cycle.md) efficiency, but $T_m$ is well below the highest temperature $T_3$, since much of the heat enters while the water is still warming or boiling. To raise $\eta$, lower $T_1$ or raise $T_m$.

## Worked example

Take a boiler at $10\unit{MPa}$ and $540\unit{^\circ C}$ and a condenser at $10\unit{kPa}$. The [steam properties](steam-properties.md) needed are:

- state 1: $h_1 = 191.8\unit{kJ/kg}$, $v_1 = 0.001010\unit{m^3/kg}$, $T_1 = 45.8\unit{^\circ C}$;
- state 3: $h_3 = 3476.9\unit{kJ/kg}$, $s_3 = 6.7277\unit{kJ/(kg\,K)}$;
- at $10\unit{kPa}$: $s_f = 0.6492$ and $s_{fg} = 7.4997\unit{kJ/(kg\,K)}$, $h_{fg} = 2392.1\unit{kJ/kg}$.

**Pump.** $w_p = 0.001010 \times (10\,000 - 10) = 10.1\unit{kJ/kg}$, so $h_2 = 201.9\unit{kJ/kg}$.

**Turbine.** With $s_4 = s_3$, the exhaust quality is

$$
x_4 = \frac{6.7277 - 0.6492}{7.4997} = 0.8105, \qquad h_4 = 191.8 + 0.8105 \times 2392.1 = 2130.6\unit{kJ/kg} .
$$

Hence $w_t = 3476.9 - 2130.6 = 1346.3\unit{kJ/kg}$. The pump takes only $0.75\%$ of it.

**Efficiency.** The heat supplied is $q_\text{in} = 3476.9 - 201.9 = 3275.0\unit{kJ/kg}$, and

$$
\eta = \frac{1346.3 - 10.1}{3275.0} = 0.408 .
$$

**Check.** $T_m = 3275.0/(6.7277 - 0.6492) = 538.8\unit{K}$, that is $266\unit{^\circ C}$, far below $540\unit{^\circ C}$. Then $1 - 319.0/538.8 = 0.408$, as before. A Carnot engine between $540\unit{^\circ C}$ and $45.8\unit{^\circ C}$ would reach $0.608$.

**Real machines.** Friction makes the entropy rise in the turbine. The **isentropic efficiency** compares the real work with the ideal work between the same inlet state and the same outlet pressure; for a pump the ratio is inverted. With $87\%$ for the turbine and $80\%$ for the pump, $w_t = 0.87 \times 1346.3 = 1171.3\unit{kJ/kg}$ and $w_p = 10.1/0.80 = 12.6\unit{kJ/kg}$. The efficiency falls to $0.354$. For $100\unit{MW}$ of net power the plant must circulate $86.3\unit{kg/s}$ of steam and reject about $182\unit{MW}$ in the condenser. The exhaust quality rises to $0.884$, because the lost work stays in the steam as enthalpy.

## Raising the efficiency

**Conditions of the simple cycle.** Each row changes one condition of the ideal example.

| Boiler | Condenser | $\eta$ | Exhaust quality $x_4$ |
|---|---|---|---|
| 10 MPa, 540 °C | 10 kPa | 0.408 | 0.811 |
| 3 MPa, 540 °C | 10 kPa | 0.363 | 0.893 |
| 10 MPa, 440 °C | 10 kPa | 0.393 | 0.765 |
| 10 MPa, 540 °C | 5 kPa | 0.425 | 0.790 |

A higher boiler pressure or a lower condenser pressure helps, but makes the exhaust wetter, and droplets erode the last turbine blades. Hotter steam helps on both counts, up to what the metal can bear. The condenser cannot be colder than its cooling water or air.

**Reheat.** The steam expands part of the way, returns to the boiler, and expands again. In the example, let it leave the turbine at $2\unit{MPa}$ with $h_5 = 3001.1\unit{kJ/kg}$ and return at $540\unit{^\circ C}$ with $h_6 = 3556.6\unit{kJ/kg}$. It then expands to $h_7 = 2391.3\unit{kJ/kg}$ in the condenser. Then

$$
\eta = \frac{(h_3 - h_5) + (h_6 - h_7) - w_p}{(h_3 - h_2) + (h_6 - h_5)}
= \frac{475.8 + 1165.3 - 10.1}{3275.0 + 555.5} = 0.426 .
$$

The gain in efficiency is modest, but the quality at the exhaust rises from $0.811$ to $0.919$. Reheat does not always raise $\eta$: at too low a pressure, the added heat enters at a mean temperature below $T_m$.

**Feedwater heating**, or regeneration, removes the coldest part of the heat supply. Some steam is extracted from the turbine and warms the water going to the boiler. In an *open* heater the two streams mix. Let a fraction $y$ of the steam be extracted during the ideal expansion, at $1\unit{MPa}$, where $h_e = 2843.6\unit{kJ/kg}$. The rest, $1 - y$, is condensed and pumped to $1\unit{MPa}$, arriving with $h_c = 192.8\unit{kJ/kg}$. The mixture leaves as saturated liquid with $h_o = 762.7\unit{kJ/kg}$. The energy balance of the insulated heater is

$$
y\,h_e + (1 - y)\,h_c = h_o \quad\Longrightarrow\quad y = \frac{h_o - h_c}{h_e - h_c} = \frac{569.9}{2650.8} = 0.215 .
$$

A second pump, taking $10.1\unit{kJ/kg}$, brings the water to $10\unit{MPa}$. The boiler now supplies $3476.9 - 762.7 - 10.1 = 2704.1\unit{kJ/kg}$, and the condenser receives $(1 - 0.215) \times 1938.8 = 1522.0\unit{kJ/kg}$. So $\eta = 1 - 1522.0/2704.1 = 0.437$, without reheat. The net work per kilogram of boiler steam falls, from $1336$ to $1182\unit{kJ/kg}$, but the heat supplied falls by a larger proportion. Large plants use several heaters in series, together with reheat.

## Common mistakes and limits

- **"The condenser wastes heat, so remove it."** The [second law](../../thermodynamics/second-law/kelvin-planck-statement.md) requires a cycle to reject heat. Exhausting at $0.1\unit{MPa}$ instead of $10\unit{kPa}$ would cut the ideal efficiency from $0.408$ to $0.337$.
- **Using $s_4 = s_3$ for a real turbine.** Find the ideal exhaust state first, then apply the isentropic efficiency to the enthalpy drop, not to $h_4$ itself.
- **Mixing units in $v\,\Delta P$.** With $P$ in $\mathrm{MPa}$ the pump work comes out in $\mathrm{MJ/kg}$, a thousand times smaller as a number.
- **Taking $\eta$ for the efficiency of the whole plant.** It counts heat received by the water. Boiler losses, generator losses, pressure drops in pipes and the power used by fans and cooling pumps lower the final figure.

The cycle also works with exhaust gas as its heat source, which is the idea of the [combined cycle](gas-turbines-and-combined-cycles.md), and with fission heat in [nuclear power plants](nuclear-power-plants.md).
