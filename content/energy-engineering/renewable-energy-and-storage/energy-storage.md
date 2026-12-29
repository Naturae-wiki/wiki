---
id: energy-engineering/renewable-energy-and-storage/energy-storage
title: "Energy storage"
summary: "Pumped hydro, batteries, flywheels, compressed air and heat compared by energy, power, efficiency and duration."
prerequisites: [mechanics/work-and-energy/power, thermodynamics/second-law/heat-engines]
tags: [energy-storage, pumped-hydro, flywheels, compressed-air, round-trip-efficiency]
aliases: ["accumulo di energia", "sistemi di accumulo", "impianti di pompaggio"]
references:
  - title: "Pumped-storage hydroelectricity"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Pumped-storage_hydroelectricity"
    license: "CC-BY-SA-4.0"
    note: "Round trip of 70 to 80 percent or more, low energy density calling for large flows or height differences, energy set by reservoir size, height and generating efficiency."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

An electrical grid must balance supply and demand at every moment, but the Sun and the wind keep their own hours. A store separates the two in time: it takes in energy when there is plenty and gives it back when it is needed. It is not a source. Every store returns less than it received.

Picture a tank with a tap. The size of the tank says how much it holds; the width of the tap says how fast it can be emptied. These are different properties, and a good comparison of technologies keeps them apart. A flywheel is a small tank with a wide tap. A mountain reservoir is a very large tank whose tap can be chosen separately.

## The quantities that describe a store

- **Energy capacity** $E$, in joules or, in practice, $\mathrm{kW\,h}$ ($1\unit{kW\,h} = 3.6\unit{MJ}$). Here it means the energy held when full.
- **Power** $P$, in watts: the rate at which [energy is transferred](../../mechanics/work-and-energy/power.md) at the terminals. Charging and discharging power may differ.
- **Duration** $t_\text{d}$: how long a full store can deliver its rated power.
- **Energy density** $E/V$ and **specific energy** $E/m$, per unit of volume and mass.

Let $\eta_\text{c}$ be the efficiency of charging and $\eta_\text{d}$ that of discharging. To store $E$, the grid supplies $E_\text{in} = E/\eta_\text{c}$. On discharge it receives $E_\text{out} = \eta_\text{d}E$. The **round-trip efficiency** is their ratio:

$$
\eta_\text{rt} = \frac{E_\text{out}}{E_\text{in}} = \eta_\text{c}\,\eta_\text{d} , \qquad t_\text{d} = \frac{\eta_\text{d}E}{P} .
$$

If the store also leaks at a rate proportional to its content, with time constant $\tau$, waiting for a time $t$ multiplies the result by $e^{-t/\tau}$. Leakage hardly matters for a reservoir over a day. For a flywheel it can decide everything.

## How much each method can hold

**Raised water.** A volume $V$ of water of density $\rho$, lifted through a height $H$, gains the potential energy $E = \rho gHV$. Its energy density is therefore $\rho gH$: for each $100\unit{m}$ of height, $1000\cdot9.81\cdot100 = 9.81\times10^5\unit{J/m^3}$, only $0.27\unit{kW\,h}$ per cubic metre. Pumped hydro works because a valley can hold millions of cubic metres, not because water is a dense store.

**A spinning rim.** All the mass $m$ of a thin rim moves at the speed $v$, so $E = \tfrac12mv^2$. The page on [flywheels](../../mechanical-engineering/mechanisms-and-vibrations/flywheels.md) shows that the rim is under a tension $\sigma = \rho v^2$. Eliminating $v$,

$$
\frac Em = \frac{\sigma}{2\rho}, \qquad \frac EV = \frac\sigma2 .
$$

The limit is strength, not size. A light, strong fibre composite stores more per kilogram than steel.

**Compressed air.** Let a rigid vessel of volume $V$ hold air at pressure $p$ and at the temperature of the surroundings, whose pressure is $p_0$. Expand it slowly at constant temperature to $p_0$. The [isothermal work](../../thermodynamics/first-law/isothermal-process.md) is $pV\ln(p/p_0)$. The air ends with volume $pV/p_0$, and pushing back the atmosphere takes $p_0(pV/p_0 - V) = pV - p_0V$, which is of no use to us. With $r = p/p_0$,

$$
E = pV\left(\ln r - 1 + \frac1r\right) .
$$

The internal energy of an ideal gas at fixed temperature does not depend on pressure. The energy of the expansion comes in as heat from the surroundings. What the vessel really stores is the *ability* to do work, or [exergy](../../thermodynamics/thermodynamic-potentials/availability-and-maximum-work.md). Fast compression heats the air strongly, and if that heat is thrown away, fuel or another heat source is needed during expansion.

**Hot matter.** A mass $m$ with specific heat $c$, cooled from $T_1$ to $T_2$, releases $Q = mc(T_1 - T_2)$. To make electricity again we need a [heat engine](../../thermodynamics/second-law/heat-engines.md). When the matter is at $T$, an ideal engine rejecting heat at $T_0$ turns the fraction $1 - T_0/T$ of each small quantity of heat into work. Adding up,

$$
E = \int_{T_2}^{T_1} mc\left(1 - \frac{T_0}{T}\right)\dd T = mc\left[(T_1 - T_2) - T_0\ln\frac{T_1}{T_2}\right] .
$$

**Batteries** hold energy in chemical form, so their limit is set by the reaction, as explained in [batteries](../../physical-chemistry/electrochemistry/batteries.md). Their size as systems is treated in [battery packs](battery-packs.md).

![Top: ideal work available per cubic metre of storage medium, on a logarithmic scale, for surroundings at 15 °C and 1 bar. Water is raised 300 m; air is stored at 15 °C; hot water cools from 90 to 15 °C; the steel rim works at 600 MPa; the salt cools from 565 to 290 °C, with 1.5 kJ/(kg K) and 1800 kg per cubic metre; the value for lithium-ion cells is an assumed round figure. Bottom: energy held by the reservoir of the worked example during one day.](../../../figures/energy-engineering/renewable-energy-and-storage/energy-per-volume-and-daily-cycle.svg)

Hot water at $90\,^\circ\mathrm{C}$ shows why the last formula matters. Cooling to $15\,^\circ\mathrm{C}$ it releases $87\unit{kW\,h}$ of heat per cubic metre, but at most $9.7\unit{kW\,h}$ of work, or $11\%$. A hot-water tank is an excellent store for a shower and a poor one for a lamp. Salt between $565$ and $290\,^\circ\mathrm{C}$ gives $206\unit{kW\,h}$ of heat, of which $58\%$ could ideally become work.

## Worked example: a pumped-hydro plant

An upper reservoir holds $V = 5.0\times10^5\unit{m^3}$ of usable water, $H = 300\unit{m}$ above the lower one. Pumping has $\eta_\text{c} = 0.88$ and generation $\eta_\text{d} = 0.90$, pipe losses included.

1. **Energy when full.** $E = 1000\cdot9.81\cdot300\cdot5.0\times10^5 = 1.47\times10^{12}\unit{J} = 409\unit{MW\,h}$.
2. **Exchanged with the grid.** $E_\text{in} = 409/0.88 = 464\unit{MW\,h}$ and $E_\text{out} = 0.90\cdot409 = 368\unit{MW\,h}$. The round trip is $0.88\cdot0.90 = 79\%$, and $97\unit{MW\,h}$ become heat. Real plants typically return $70$ to $80\%$, so this one is a good example.
3. **Duration.** At $90\unit{MW}$ of electrical output the reservoir lasts $368/90 = 4.1\unit{h}$. The flow is $Q = P/(\eta_\text{d}\rho gH) = 34\unit{m^3/s}$. Refilling with $100\unit{MW}$ takes $4.6\unit{h}$.
4. **Is it worthwhile?** Each unit sold needs $1/0.792 = 1.26$ units bought. The selling price must exceed $1.26$ times the buying price before anything is left to repay the plant.

To deliver the same $368\unit{MW\,h}$, batteries with $\eta_\text{d} = 0.95$ and $150\unit{W\,h/kg}$ would weigh $2600$ tonnes. Steel rims at $600\unit{MPa}$ hold $\sigma/2\rho = 10.7\unit{W\,h/kg}$, so with the same $\eta_\text{d}$ they would weigh $36\,000$ tonnes.

Now change the task: deliver $1\unit{MW}$ for $30\unit{s}$ many times an hour. That is only $8.3\unit{kW\,h}$. A steel rim of about $800\unit{kg}$ would hold it in the ideal case, and repeated deep cycles, which wear out a battery, matter much less to it. But if it loses $10\%$ of its content per hour, only $0.9^{24} = 8\%$ is left after a day.

## Which store for which duration

The comparison of cost follows the picture of tank and tap. Write the cost of a plant as $C = c_PP + c_EE$, with $c_P$ per unit of power and $c_E$ per unit of energy. Per unit of power this is $C/P = c_P + c_E\,E/P$, a straight line in $E/P$, which is the duration apart from the factor $\eta_\text{d}$. A technology with expensive machines and a cheap tank, such as pumped hydro in a favourable valley, has a high intercept and a gentle slope: it suits long durations. Where storage itself is dear and the converter is cheap, short durations are better. This explains the usual order: flywheels for seconds to minutes, batteries for minutes to hours, pumped water for hours to days. For weeks or seasons the medium must be very cheap, which is the argument for [hydrogen](hydrogen-energy.md). The boundaries move with prices.

## Checks, mistakes and limits

- **Dimensions.** $\rho gH$ is $\mathrm{(kg/m^3)(m/s^2)(m)} = \mathrm{J/m^3}$. A stress is also an energy per volume, $\mathrm{N/m^2} = \mathrm{J/m^3}$.
- **Limiting cases.** For $r \to 1$ the compressed-air formula gives zero, as it must. For $T_0 \to 0$ all the stored heat would become work.
- **"A 100 MW battery."** This gives the tap and omits the tank. State both power and energy.
- **Averaging efficiencies.** Charging and discharging efficiencies multiply. Their mean, $0.89$ in the example, is not the round trip.
- **Comparing heat with electricity.** A kilowatt-hour of warm water and one of electrical energy are equal as energy, very different as work.
- **Ideal densities.** The figure ignores vessels, casings, dead volume and conversion losses. A real store needs more space.

Storage is not the only way to balance a grid. Demand can be shifted, lines can connect distant regions, and flexible plants can follow the load. Over the first seconds after a disturbance the kinetic energy of rotating generators helps, as described in [grid frequency control](../../electrical-engineering/power-systems/grid-frequency-control.md). How to charge a price for a stored unit is part of the [levelised cost of energy](levelised-cost-of-energy.md).
