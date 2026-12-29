---
id: energy-engineering/renewable-energy-and-storage/photovoltaic-systems
title: "Photovoltaic systems"
summary: "Solar cell current-voltage curve, modules, effects of light and temperature, maximum power tracking and yearly yield."
prerequisites: [condensed-matter-physics/semiconductors/semiconductor-devices, energy-engineering/renewable-energy-and-storage/solar-radiation-on-surfaces]
tags: [photovoltaics, solar-energy, maximum-power-point, renewable-energy]
aliases: [impianti fotovoltaici, modulo fotovoltaico, inseguimento del punto di massima potenza]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Maximum power point tracking"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Maximum_power_point_tracking"
    license: CC-BY-SA-4.0
    note: "Checked: at maximum power dI/dV is equal and opposite to I/V, definition of fill factor, oscillation of perturb and observe, incremental conductance."
---

A solar cell behaves like a pump that moves a fixed number of charges per second, a number set by the light. It keeps this up as long as the circuit does not demand too high a voltage. Beyond about half a volt the charges begin to leak back through the cell itself, and the current collapses. The power is current times voltage, so it is zero at both ends of the range, and there is one operating point in between where it is largest. Building a photovoltaic system means connecting enough cells to reach useful voltages and currents, and then holding them near that point while light and temperature change.

## The current-voltage curve

The ideal cell, derived in [semiconductor devices](../../condensed-matter-physics/semiconductors/semiconductor-devices.md), is a source of light-generated current in parallel with a diode. A **module** contains $N_s$ cells in series. The same current $I$ flows through all of them and their voltages add. The metal contacts add a small series resistance $R_s$, in $\mathrm{\Omega}$. The diodes of the module then see the voltage $V + IR_s$, where $V$ is the voltage at the terminals, and

$$
I = I_L - I_0\left[\exp\left(\frac{V + IR_s}{N_sV_T}\right) - 1\right], \qquad V_T = \frac{k_\text{B}T}{e} .
$$

$I_L$ is the light current and $I_0$ the saturation current of the cells, both in amperes, and $T$ is the absolute cell temperature. The thermal voltage $V_T$ is $25.7\unit{mV}$ at $25\unit{^\circ C}$. Current delivered to the load is positive. The equation is implicit in $I$, but it can be solved for $V$:

$$
V = N_sV_T\ln\left(\frac{I_L - I}{I_0} + 1\right) - IR_s .
$$

Three points describe the curve. At **short circuit** the voltage is zero and $I_\text{sc} \approx I_L$. At **open circuit** the current is zero and

$$
V_\text{oc} = N_sV_T\ln\left(\frac{I_L}{I_0} + 1\right) .
$$

At the **maximum power point** the product $IV$ has its largest value $P_\text{mp} = V_\text{mp}I_\text{mp}$. The **fill factor** $\mathrm{FF} = P_\text{mp}/(V_\text{oc}I_\text{sc})$ measures how close the curve comes to a rectangle.

Modules are rated at **standard test conditions**: irradiance $G = 1000\unit{W/m^2}$ with the AM1.5 spectrum, and a cell temperature of $25\unit{^\circ C}$. The power found there is the **peak power** $P_\text{pk}$.

![Current and power of the model module of the text against voltage, for three irradiances at a cell temperature of 25 degrees Celsius and for strong light at 65 degrees Celsius. The dots are the maximum power points. Less light lowers the current almost in proportion and the voltage slightly; a hotter cell loses voltage.](../../../figures/energy-engineering/renewable-energy-and-storage/module-current-voltage-curves.svg)

## Effect of light and temperature

**Light.** Each absorbed photon can free one electron-hole pair, so $I_L$ is proportional to $G$. The voltage changes only as a logarithm: going from $1000$ to $200\unit{W/m^2}$ lowers $V_\text{oc}$ by $N_sV_T\ln5$.

**Temperature.** Heating narrows the gap slightly, so $I_L$ rises, by about $0.05\%$ per kelvin in silicon. Its effect on $I_0$ is much larger. The saturation current contains the square of the intrinsic carrier density, and to a good approximation $I_0 = B\,T^3e^{-E_0/k_\text{B}T}$. Here $B$ is a constant and $E_0 \approx 1.2\unit{eV}$ is the gap of silicon extrapolated linearly to $0\unit{K}$. For one cell, with $I_L \gg I_0$,

$$
V_\text{oc} = \frac{k_\text{B}T}{e}\left(\ln\frac{I_L}{B} - 3\ln T\right) + \frac{E_0}{e} .
$$

Differentiate at constant $I_L$ and use this equation again to eliminate the bracket:

$$
\frac{\dd V_\text{oc}}{\dd T} = -\frac{E_0/e - V_\text{oc} + 3V_T}{T} .
$$

A cell with $V_\text{oc} = 0.683\unit{V}$ at $298\unit{K}$ gives $-(1.2 - 0.683 + 0.077)/298 = -2.0\unit{mV/K}$, about $-0.3\%$ per kelvin. In sunlight a cell is warmer than the air. A simple estimate is $T_\text{cell} = T_\text{air} + kG$, with $k \approx 0.03\unit{K\,m^2/W}$ for a freely ventilated module.

## Worked example: a module and a roof

Take a silicon module with $60$ cells, an area of $1.65\unit{m^2}$, $I_\text{sc} = 10.0\unit{A}$, $V_\text{oc} = 41.0\unit{V}$ and $R_s = 0.35\unit{\Omega}$. These are chosen values of a realistic size. The model gives:

| $G$ | $T_\text{cell}$ | $V_\text{oc}$ | $V_\text{mp}$ | $I_\text{mp}$ | $P_\text{mp}$ |
|---|---|---|---|---|---|
| $1000\unit{W/m^2}$ | 25 °C | 41.0 V | 33.0 V | 9.51 A | 314 W |
| $1000\unit{W/m^2}$ | 65 °C | 36.2 V | 28.1 V | 9.53 A | 268 W |
| $800\unit{W/m^2}$ | 55 °C | 37.0 V | 29.6 V | 7.64 A | 226 W |
| $200\unit{W/m^2}$ | 25 °C | 38.5 V | 33.1 V | 1.91 A | 63 W |

**Rating.** $\mathrm{FF} = 314/(41.0 \times 10.0) = 0.766$, and the efficiency is $314/(1000 \times 1.65) = 19.0\%$.

**Heat.** Forty kelvins cost $46\unit{W}$, or $0.37\%$ of the rated power per kelvin. The third row is a sunny day with air at $31\unit{^\circ C}$. The module gives $10\%$ less than $0.8 \times 314 = 251\unit{W}$.

**A year.** Twenty modules have $P_\text{pk} = 6.28\unit{kW}$ and cover $33\unit{m^2}$. Let the yearly irradiation of their plane be $1340\unit{kWh/m^2}$, the value found for a half-cloudy sky on the [previous page](solar-radiation-on-surfaces.md). At $G_0 = 1\unit{kW/m^2}$ this energy would arrive in $1340\unit{h}$. If the modules always kept their rated efficiency they would deliver $6.28 \times 1340 = 8415\unit{kWh}$. The **performance ratio** $\mathrm{PR}$ collects the losses due to heat, dirt, reflection, wiring, mismatch and the inverter. Assuming $\mathrm{PR} = 0.80$,

$$
W = P_\text{pk}\,\frac{H_y}{G_0}\,\mathrm{PR} = 6.28 \times 1340 \times 0.80 = 6730\unit{kWh} ,
$$

where $H_y$ is the yearly irradiation. The **capacity factor**, the mean power divided by the peak power, is $6730/(6.28 \times 8760) = 12\%$.

## Tracking the maximum power point

A load connected directly to the module chooses its own point. A resistor of $3.47\unit{\Omega}$ is right at full light, since $33.0/9.51 = 3.47$. At $200\unit{W/m^2}$ it would pull the module down to $6.9\unit{V}$ and take $14\unit{W}$ out of a possible $63\unit{W}$. A fixed voltage is better but fails with temperature: holding $33.0\unit{V}$ at $65\unit{^\circ C}$ gives $179\unit{W}$ instead of $268\unit{W}$.

The remedy is a DC converter between module and load, whose duty cycle is adjusted continuously. An ideal [buck converter](../../electrical-engineering/power-electronics/buck-converter.md) in continuous conduction with duty cycle $D$ makes a load $R$ look like $R/D^2$ to the module. The condition to reach follows from $P = IV$:

$$
\frac{\dd P}{\dd V} = I + V\frac{\dd I}{\dd V} = 0 \quad\Longrightarrow\quad \frac{\dd I}{\dd V} = -\frac IV .
$$

- **Perturb and observe** changes the voltage by a small step. If the power rose, it continues in the same direction; otherwise it turns back. It is simple, but it keeps oscillating around the maximum.
- **Incremental conductance** measures $\Delta I/\Delta V$ and compares it with $-I/V$. To the left of the maximum the first is larger, so the voltage must rise; to the right it must fall.

This **maximum power point tracking** is usually built into the [inverter](../../electrical-engineering/power-electronics/inverters-and-pulse-width-modulation.md) that feeds the grid.

## Strings, shade and common mistakes

Modules in series form a **string**. The weakest cell limits the current of all, and a shaded cell can be driven into reverse bias by the others. It then absorbs power and heats up. **Bypass diodes** across groups of cells let the current go round a shaded group. The price is a power curve with several local maxima, where a simple tracker can settle on the wrong one.

- **Expecting more power from hotter weather.** Light helps, heat harms. For the same irradiance a cold day gives more.
- **Sizing the inverter with $V_\text{oc}$ at 25 °C.** The highest voltage occurs in cold. At $-10\unit{^\circ C}$ a string of ten modules rises from $410\unit{V}$ to about $450\unit{V}$.
- **Reading peak power as average power.** In the example they differ by a factor of about eight.
- **Assuming that a module is safe when disconnected from the grid.** It produces its open-circuit voltage whenever it is lit.

**Checks.** In the dark $I_L = 0$ and $V_\text{oc} = 0$: the module is a plain diode string. The product $P_\text{pk}H_y/G_0$ has units $\mathrm{kW \cdot (kWh/m^2)/(kW/m^2) = kWh}$. The efficiency of $19\%$ is below the limit of about $30\%$ for one junction in unconcentrated sunlight.

The model leaves out leakage paths and changes of spectrum. Output follows the Sun and not the demand, so large shares of photovoltaics call for [energy storage](energy-storage.md), and the yearly yield enters the [levelised cost of energy](levelised-cost-of-energy.md).
