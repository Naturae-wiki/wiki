---
id: geophysics/climate-and-energy/physics-of-energy
title: "Physics of energy"
summary: "Physical principles of energy conversion, storage and transport underlying power generation and use."
prerequisites: []
tags: [energy, power, efficiency, energy-storage, wind-power, power-transmission]
aliases: [fisica dell'energia, conversione dell'energia]
references:
  - title: "Energy density"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Energy_density"
    license: "CC-BY-SA-4.0"
    note: "Specific energies in MJ/kg: petrol 46.4, wood 18.0, hydrogen 119.93-141.86, lithium-ion 0.36-0.875, lead-acid 0.17, uranium 80 620 000, D-T fusion, water at 100 m."
  - title: "Betz's law"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Betz%27s_law"
    license: "CC-BY-SA-4.0"
    note: "Limit 16/27 (59.3 %), Betz 1919, assumptions of the actuator disc, peak power coefficient 0.45-0.50 of large modern turbines."
  - title: "Solar constant"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Solar_constant"
    license: "CC-BY-SA-4.0"
    note: "1361 W/m2 at one astronomical unit, average of one quarter (about 340 W/m2) over the sphere, 1.730e17 W intercepted by the Earth."
  - title: "Electric power transmission"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Electric_power_transmission"
    license: "CC-BY-SA-4.0"
    note: "Losses proportional to the square of the current, about 5 % transmission and distribution losses in the US (2013-2019), 345 kV and 765 kV example over 160 km."
  - title: "Pumped-storage hydroelectricity"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Pumped-storage_hydroelectricity"
    license: "CC-BY-SA-4.0"
    note: "Round-trip efficiency 70-80 %, about 1 gigalitre of water per GWh of storage."
status: ai-draft
generated_by: claude-fable-5-2
reviews: []
---
Energy is never produced or used up: the [first law of thermodynamics](../../thermodynamics/first-law/first-law-of-thermodynamics.md) says that it is only moved and converted from one form to another. What a power station, an engine or a battery does is *convert*: chemical energy to heat, heat to work, work to electrical energy, and back. The physics of energy asks three questions about any such device. How much energy passes through it, and at what rate? How much of that can come out in the form we want? And how much energy can be held in a kilogram of a store, or pushed through a square metre of a collector or a wire? The answers are set by a small number of physical laws, and they bound what any technology can do, whatever its engineering.

## Energy, power and efficiency

Energy $E$ is measured in joules; [power](../../mechanics/work-and-energy/power.md) $P = \dd E/\dd t$ is the rate at which it is converted or delivered, in watts ($1\unit{W} = 1\unit{J/s}$). The trade unit of electrical energy is the kilowatt-hour, the energy delivered by $1\unit{kW}$ in one hour: $1\unit{kWh} = 10^3\unit{W} \times 3600\unit{s} = 3.6\unit{MJ}$.

The **efficiency** of a conversion is the fraction of the input that leaves in the wanted form,

$$
\eta = \frac{E_\text{useful}}{E_\text{in}} = \frac{P_\text{useful}}{P_\text{in}}, \qquad 0 \le \eta \le 1 ,
$$

a pure number. The rest, $(1 - \eta)\,E_\text{in}$, is not destroyed: it leaves as heat at low temperature. When conversions follow one another the output of each is the input of the next, so their efficiencies multiply: $\eta_\text{total} = \eta_1 \eta_2 \cdots \eta_n$. A long chain is never better than its worst link.

## Why heat is a special form

Forms of energy are not equivalent. Work, the kinetic energy of a flywheel, the potential energy of raised water and electrical energy can in principle be converted into one another completely; real electric motors, generators and water turbines come close. Heat cannot. A [heat engine](../../thermodynamics/second-law/heat-engines.md) that takes heat $Q_h$ from a source at absolute temperature $T_h$ must reject heat $Q_c$ to a colder body at $T_c$, and [Carnot's theorem](../../thermodynamics/second-law/carnot-theorem.md) bounds the work $W = Q_h - Q_c$ it can deliver:

$$
\eta = \frac{W}{Q_h} \le 1 - \frac{T_c}{T_h}.
$$

The reason is [entropy](../../thermodynamics/second-law/entropy.md): heat $Q_h$ carries entropy $Q_h/T_h$ out of the source, work carries none, and the total entropy cannot decrease, so at least $Q_c = T_c\,Q_h/T_h$ must be discarded. For steam at $850\unit{K}$ and cooling water at $300\unit{K}$ the bound is $1 - 300/850 = 0.65$; real plants reach less. This is why burning a fuel to make electricity wastes a large share of its energy as warm water or air, and why the same joule is worth more as electricity than as lukewarm heat. The measure of this worth is the [maximum work](../../thermodynamics/thermodynamic-potentials/availability-and-maximum-work.md) obtainable from a system in given surroundings.

Run backwards, the same law is favourable: a [heat pump](../../thermodynamics/second-law/refrigerators-and-heat-pumps.md) delivers more heat than the work it takes in, because it moves heat rather than creating it. Devices that never pass through heat (water and wind turbines, electrochemical cells, photovoltaic cells) are not heat engines working between $T_h$ and $T_c$, and have their own limits instead.

## Collecting a flow: the limit of a wind turbine

Sun, wind and falling water deliver power as a flow through an area. Sunlight arrives above the atmosphere with $1361\unit{W/m^2}$ on a surface facing the Sun; averaged over the whole sphere and over day and night this is one quarter, about $340\unit{W/m^2}$, because the Earth intercepts sunlight on its cross-section $\pi R^2$ but has surface $4\pi R^2$. Water of density $\rho$ falling through a height $h$ at a volume rate $Q$ gives up [gravitational potential energy](../../mechanics/work-and-energy/gravitational-potential-energy-near-the-earth.md) at the rate $P = \rho g h Q$.

Wind of speed $v_1$ and density $\rho$ carries [kinetic energy](../../mechanics/work-and-energy/kinetic-energy.md) through an area $A$ at the rate

$$
P_\text{wind} = \tfrac{1}{2}\,(\rho A v_1)\,v_1^2 = \tfrac{1}{2}\rho A v_1^3 ,
$$

mass per second times kinetic energy per unit mass. A turbine cannot take all of it: air that had given up all its kinetic energy would stop behind the rotor and block the flow. Model the rotor as a thin disc of area $A$ that slows a stream of incompressible air from $v_1$ far upstream to $v_2$ far downstream, the air passing through the disc at speed $u$ with mass rate $\dot m = \rho A u$. Two balances apply.

- Momentum: the force of the air on the disc is the momentum it loses per second, $F = \dot m\,(v_1 - v_2)$, and this force does work on the disc at the rate $P = F u$.
- Energy: the power extracted is the kinetic energy lost per second, $P = \tfrac12 \dot m\,(v_1^2 - v_2^2)$.

Equating the two, $(v_1 - v_2)\,u = \tfrac12 (v_1 - v_2)(v_1 + v_2)$, so $u = \tfrac12 (v_1 + v_2)$: the air crosses the disc at the mean of the two speeds. With $b = v_2/v_1$,

$$
P = \tfrac12 \rho A\,\frac{v_1 + v_2}{2}\,(v_1^2 - v_2^2) = C_P\,\tfrac12\rho A v_1^3, \qquad C_P(b) = \tfrac12 (1 + b)(1 - b^2).
$$

Setting $\dd C_P/\dd b = \tfrac12(1 - 2b - 3b^2) = \tfrac12 (1 - 3b)(1 + b) = 0$ gives $b = 1/3$ and

$$
C_{P,\max} = \tfrac12 \cdot \tfrac43 \cdot \tfrac89 = \frac{16}{27} \approx 0.593 .
$$

This is the **Betz limit**, published by Albert Betz in 1919: no single rotor in an open stream can extract more than $59.3\,\%$ of the kinetic energy flowing through its area. Check of the limits: $b = 1$ (air not slowed) gives $C_P = 0$, and $b = 0$ (air stopped) gives only $C_P = \tfrac12$, less than the maximum, because the flow through the disc is then halved. Dimensional check: $[\rho A v^3] = [M][L]^{-3}\,[L]^2\,[L]^3[T]^{-3} = [M][L]^2[T]^{-3}$, a power.

**Example.** A rotor of diameter $100\unit{m}$ sweeps $A = \pi (50\unit{m})^2 = 7854\unit{m^2}$. In a $10\unit{m/s}$ wind with $\rho = 1.2\unit{kg/m^3}$, $P_\text{wind} = \tfrac12 \times 1.2 \times 7854 \times 10^3 = 4.7\unit{MW}$. The Betz limit allows $2.8\unit{MW}$; with the peak power coefficient $C_P \approx 0.45$ of a large modern turbine the rotor delivers $2.1\unit{MW}$. At half the wind speed the same rotor gives one eighth, $0.27\unit{MW}$: the cube law makes the site matter more than the machine.

## Storing energy: what a kilogram can hold

The **specific energy** of a store is the energy it releases per unit mass. It spans eleven orders of magnitude, and the reason is the strength of the interaction used.

![Specific energy of some energy stores on a logarithmic scale, from the table of values in the references. Raised water stores hundreds of joules per kilogram, batteries hundreds of kilojoules, fuels burned in air tens of megajoules, and nuclear reactions tens to hundreds of terajoules.](../../../figures/geophysics/climate-and-energy/specific-energy-of-carriers.svg)

- **Gravitational.** Water raised by $h$ stores $gh$ per kilogram: $981\unit{J/kg}$ for $100\unit{m}$. A pumped-storage reservoir of $10^6\unit{m^3}$ at $h = 400\unit{m}$ holds $E = \rho V g h = 10^3 \times 10^6 \times 9.81 \times 400 = 3.9 \times 10^{12}\unit{J} = 1.1\unit{GWh}$, in line with the rule of thumb of about one gigalitre per gigawatt-hour. Pumping up and generating again returns $70$ to $80\,\%$ of the electricity.
- **Chemical.** Burning rearranges the outer electrons of atoms, a few electronvolts per bond. Petrol releases $46.4\unit{MJ/kg}$; per $\mathrm{CH_2}$ unit of $14$ atomic mass units that is $46.4\times10^{6} \times 0.014/(6.022\times10^{23}) = 1.08\times10^{-18}\unit{J} = 6.7\unit{eV}$. A lithium-ion battery stores $0.36$ to $0.875\unit{MJ/kg}$, some $50$ to $130$ times less than petrol, partly because a fuel takes its oxygen from the air while a battery carries both reactants. The comparison per unit of *useful* energy is less unequal: the battery's energy is already electrical, while the fuel's heat must pass through a heat engine.
- **Nuclear.** Rearranging nucleons releases millions of electronvolts per nucleus. The complete fission of uranium gives about $8.1 \times 10^{13}\unit{J/kg}$, nearly two million times the value for petrol; deuterium-tritium fusion, $17.6\unit{MeV}$ for $5.03$ atomic mass units of fuel, gives $3.4\times10^{14}\unit{J/kg}$.

Specific energy says how much, not how fast: a store is also characterised by the power it can deliver per kilogram, and the two do not go together.

## Moving energy: why power lines use high voltage

A line that delivers electrical power $P$ at voltage $V$ carries a current $I = P/V$, and its resistance $R$ turns part of the power into heat:

$$
P_\text{loss} = I^2 R = \frac{P^2 R}{V^2}, \qquad \frac{P_\text{loss}}{P} = \frac{P R}{V^2}.
$$

The loss falls with the square of the voltage. For $P = 1000\unit{MW}$ and $R = 5\unit{\Omega}$, the fraction lost is $10^9 \times 5/(345\times10^3)^2 = 4.2\,\%$ at $345\unit{kV}$ and $0.85\,\%$ at $765\unit{kV}$, a factor $(765/345)^2 = 4.9$ smaller; these are the sizes of the losses quoted for real lines about $160\unit{km}$ long. Transformers make such voltages practical, and a whole national grid can lose as little as about $5\,\%$ between power station and customer, the figure for the United States.

## Common mistakes

- **Confusing power and energy.** A kilowatt is a rate, a kilowatt-hour an amount. A battery "of $50\unit{kWh}$" and a charger "of $50\unit{kW}$" describe different things.
- **"Energy is consumed."** Energy is conserved; what is used up is its capacity to do work. Every real conversion produces entropy and leaves the energy as heat nearer to the temperature of the surroundings.
- **Applying Carnot's bound to everything.** It limits the conversion of heat to work. A hydroelectric turbine or a battery is not bounded by a temperature ratio, and the Betz limit is a statement about fluid flow, not about thermodynamics.
- **Treating a heat pump that delivers three units of heat per unit of work as violating conservation.** The other two units are taken from the colder surroundings.
- **Reading the Betz limit as an efficiency loss.** The air that is not slowed keeps its kinetic energy. The limit refers to the area of one rotor in an open stream.

## Connections

This page applies results proved elsewhere: the [first law](../../thermodynamics/first-law/first-law-of-thermodynamics.md) for the bookkeeping, [Carnot's theorem](../../thermodynamics/second-law/carnot-theorem.md) and the [Carnot cycle](../../thermodynamics/second-law/carnot-cycle.md) for heat engines, and the mechanics of [work](../../mechanics/work-and-energy/work.md) and power. The radiation that carries the Sun's power to the Earth is [thermal radiation](../../thermodynamics/temperature-and-heat/thermal-radiation.md). The same quantities, power per unit area arriving from the Sun and leaving as infrared radiation, decide the energy balance and hence the temperature of the planet, which is the subject of the climate pages of this section.
