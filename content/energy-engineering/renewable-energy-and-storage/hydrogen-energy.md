---
id: energy-engineering/renewable-energy-and-storage/hydrogen-energy
title: "Hydrogen as an energy carrier"
summary: "Making hydrogen by electrolysis or from gas, compressing and storing it, and the efficiency of the round trip."
prerequisites: [physical-chemistry/electrochemistry/electrolysis, physical-chemistry/electrochemistry/fuel-cells]
tags: [hydrogen, electrolysis, energy-storage, compression, round-trip-efficiency]
aliases: ["idrogeno come vettore energetico", "accumulo di idrogeno", "filiera dell'idrogeno"]
references:
  - title: "Hydrogen storage"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Hydrogen_storage"
    license: "CC-BY-SA-4.0"
    note: "Tanks at 350 and 700 bar, 15.0 mol/L at 30 °C and 500 bar, boiling point 20.268 K, 71 g per litre of liquid, 33.3 kWh/kg, storage in salt caverns."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Hydrogen burns to water and carries a great deal of energy for its mass. It is tempting to call it a fuel like coal or natural gas, but there is a difference. Nearly all the hydrogen within easy reach is already bound to something else, in water or in hydrocarbons, and setting it free costs energy. Hydrogen is mostly a **carrier**: like a bank note, it moves value from one place or time to another, and each exchange takes a fee.

This page follows one kilogram along the chain, from electricity to gas, to a tank, and back to electricity, and adds up the fees.

## How much energy a kilogram carries

Burning one mole of $\mathrm{H_2}$, of mass $M = 2.016\unit{g}$, releases $285.8\unit{kJ}$ if the water ends as liquid and $241.8\unit{kJ}$ if it stays as vapour, at $25\,^\circ\mathrm{C}$. Per kilogram these are the

- **higher heating value**, HHV $= 141.8\unit{MJ/kg} = 39.4\unit{kW\,h/kg}$;
- **lower heating value**, LHV $= 119.9\unit{MJ/kg} = 33.3\unit{kW\,h/kg}$.

They differ by $18\%$, so every efficiency must say which one it uses. This page uses the HHV, as the page on [fuel cells](../../physical-chemistry/electrochemistry/fuel-cells.md) does.

The mass is small but the volume is not. At $1\unit{bar}$ and $15\,^\circ\mathrm{C}$ a cubic metre holds only $0.084\unit{kg}$, or $2.8\unit{kW\,h}$ on the LHV basis. Most of the engineering of hydrogen deals with this number.

## Making it

### By electrolysis

In [electrolysis](../../physical-chemistry/electrochemistry/electrolysis.md) two electrons pass for each molecule of $\mathrm{H_2}$. At a cell voltage $U_\text{el}$, and if all the current makes hydrogen, the electrical energy per unit mass is

$$
w_\text{el} = \frac{2FU_\text{el}}{M} ,
$$

with $F = 96\,485\unit{C/mol}$. The charge is fixed at $2F/M = 26.6\unit{kA\,h/kg}$, so voltage is the only thing that can be improved. The voltage at which the electrical energy equals the HHV is $285\,800/(2F) = 1.481\unit{V}$, and therefore

$$
\eta_\text{el} = \frac{\mathrm{HHV}}{w_\text{el}} = \frac{1.481\unit{V}}{U_\text{el}} .
$$

The reversible voltage at $25\,^\circ\mathrm{C}$ is lower, $1.229\unit{V}$. Between the two values the cell would absorb heat from its surroundings. Working cells run above $1.481\unit{V}$ and need cooling. At $1.8\unit{V}$, $w_\text{el} = 47.9\unit{kW\,h/kg}$ and $\eta_\text{el} = 82\%$. Pumps, rectifiers and gas drying add some percent more. Each kilogram also needs $18.015/2.016 = 8.9\unit{kg}$ of water as reactant.

### From natural gas

*Steam reforming* makes methane react with steam, first to carbon monoxide and then to carbon dioxide. Overall

$$
\mathrm{CH_4 + 2\,H_2O \rightarrow CO_2 + 4\,H_2} .
$$

With steam as reactant the [reaction enthalpy](../../general-chemistry/thermochemistry/reaction-enthalpy.md) is $+165\unit{kJ}$ per mole of methane. The reaction absorbs heat, usually supplied by burning part of the gas. The equation alone gives $44.01/(4\cdot2.016) = 5.5\unit{kg}$ of $\mathrm{CO_2}$ per kilogram of hydrogen, and the burned fuel adds to this. Unless the carbon dioxide is captured, burning the hydrogen is clean only at the point of use.

## Compressing and storing it

Let $R_s = R/M = 4124\unit{J/(kg\,K)}$ be the specific gas constant. For an ideal gas the density is $\rho = p/(R_sT)$, and the smallest work to compress a steady flow from $p_1$ to $p_2$, with perfect cooling at constant temperature, is

$$
w_\text{c} = \int_{p_1}^{p_2}\frac{\dd p}{\rho} = R_sT\ln\frac{p_2}{p_1} .
$$

Work given to the gas is positive here. $R_s$ is large because $M$ is small. For the same pressure ratio and temperature, a kilogram of hydrogen needs about $14$ times the ideal work of a kilogram of air.

At hundreds of bars the molecules' own volume matters. A simple correction, in the spirit of the [van der Waals equation](../../thermodynamics/thermodynamic-phase-transitions/van-der-waals-equation.md) without the attraction, is

$$
\frac1\rho = \frac{R_sT}{p} + b , \qquad b \approx 7.7\times10^{-3}\unit{m^3/kg} .
$$

Integrating the extra term, a constant, gives

$$
w_\text{c} = R_sT\ln\frac{p_2}{p_1} + b\,(p_2 - p_1) .
$$

At $15\,^\circ\mathrm{C}$ and $700\unit{bar}$ the density is $41\unit{kg/m^3}$, while the ideal gas law promises $59$. The formula can be tested at $500\unit{bar}$ and $30\,^\circ\mathrm{C}$, where the tabulated density is $15.0\unit{mol/L}$, or $30.2\unit{kg/m^3}$: it gives $30.6$. Doubling the pressure from $350$ to $700\unit{bar}$ raises the density only from $24$ to $41$.

![Top: density of hydrogen at 15 °C against pressure, for an ideal gas and with the correction for molecular volume. Points give values in kg per cubic metre. The dotted line is the liquid at 1 bar, 71. Bottom: energy per kilogram of hydrogen along the chain of the worked example. The second bar is the higher heating value.](../../../figures/energy-engineering/renewable-energy-and-storage/hydrogen-density-and-round-trip.svg)

Liquid hydrogen is denser, about $71\unit{kg/m^3}$, but boils near $20\unit{K}$ at $1\unit{bar}$. Reaching such a temperature costs much more work than compression, and heat leaking into the tank makes some liquid evaporate. Other routes are underground caverns for very large amounts, solids that absorb hydrogen, and compounds such as ammonia.

## Worked example: the round trip

Hydrogen leaves an electrolyser at $20\unit{bar}$, is compressed to $700\unit{bar}$ at $15\,^\circ\mathrm{C}$, and later feeds a fuel cell. The following values are assumed: $U_\text{el} = 1.8\unit{V}$; auxiliaries take $7\%$ of the electrolyser supply; the compressor needs the ideal work divided by $0.60$; the fuel cell gives $U_\text{fc} = 0.65\unit{V}$ and loses $8\%$ of its output in auxiliaries. All hydrogen reacts. Per kilogram:

1. **Electrolysis.** $47.9/0.93 = 51.5\unit{kW\,h}$.
2. **Compression.** $R_sT\ln35 = 4.23\unit{MJ} = 1.17\unit{kW\,h}$, and $b\,\Delta p = 0.52\unit{MJ} = 0.15\unit{kW\,h}$. The sum, $1.32\unit{kW\,h}$, divided by $0.60$ is $2.2\unit{kW\,h}$, or $6\%$ of the HHV.
3. **Total input.** $51.5 + 2.2 = 53.7\unit{kW\,h}$.
4. **Fuel cell.** $2FU_\text{fc}/M = 17.3\unit{kW\,h}$, of which $0.92\cdot17.3 = 15.9\unit{kW\,h}$ is delivered.
5. **Round trip.** $\eta_\text{rt} = 15.9/53.7 = 30\%$.

One kilowatt-hour returned needs $3.4$ kilowatt-hours at the start. If only the two cells are counted, the heating value cancels:

$$
\frac{1.481}{U_\text{el}}\cdot\frac{U_\text{fc}}{1.481} = \frac{U_\text{fc}}{U_\text{el}} = \frac{0.65}{1.8} = 36\% .
$$

This is a useful **check**: the round trip compares electricity with electricity, so it cannot depend on the choice between HHV and LHV. As a limiting case, two reversible cells at the same temperature and pressures would have $U_\text{fc} = U_\text{el} = 1.229\unit{V}$ and return everything. The losses come from overpotentials and resistance, not from a law like Carnot's.

**The tank.** To hold $5.0\unit{kg}$ at $700\unit{bar}$ needs $5.0/40.5 = 0.12\unit{m^3}$, or $123\unit{L}$, plus thick walls. The energy inside is $167\unit{kW\,h}$ on the LHV basis.

## When it makes sense

With the losses above, a battery is the better store for a daily cycle: it returns most of what it receives. The argument for hydrogen rests on other points.

- **Long storage.** In the picture of [energy storage](energy-storage.md), the tank is separate from the converters. Adding capacity means adding volume, not cells, and a sealed store of gas does not discharge itself.
- **Mass.** Where weight counts more than volume or efficiency, $33\unit{kW\,h}$ per kilogram is attractive, though the tank usually weighs many times more than its contents.
- **Chemistry.** Ammonia synthesis and the reduction of iron ore can use hydrogen as a reagent. Here there is no return to electricity, and the round trip does not apply.
- **Heat.** The losses of a fuel cell can warm a building.

## Common mistakes and limits

- **Calling hydrogen a source.** The input was $53.7\unit{kW\,h}$ and the content is $39.4$. The difference is lost before the gas is used.
- **Mixing heating values.** The same electrolyser at $1.8\unit{V}$ is $82\%$ efficient on the HHV and $70\%$ on the LHV.
- **Using the ideal gas law at $700\unit{bar}$.** It overestimates the content by $45\%$.
- **Comparing masses without tanks.** The store is gas plus vessel.
- **Forgetting where the electricity comes from.** Electrolysis has no direct carbon emissions, but its supply may have them.

The cell voltages here are fixed numbers. In reality both change with current: working gently improves the efficiency and leaves expensive equipment underused, a balance treated in [levelised cost of energy](levelised-cost-of-energy.md). Safety also shapes design. Hydrogen leaks easily, ignites over a wide range of mixtures with air and can make some steels brittle, so ventilation, detection and the choice of materials are essential.
