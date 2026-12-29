---
id: energy-engineering/renewable-energy-and-storage/battery-packs
title: "Lithium-ion battery packs"
summary: "Cells in series and parallel, state of charge, internal resistance, balancing, ageing and thermal runaway."
prerequisites: [physical-chemistry/electrochemistry/batteries, electromagnetism/circuits/kirchhoffs-laws]
tags: [battery-pack, lithium-ion, state-of-charge, cell-balancing, thermal-runaway]
aliases: ["pacco batterie agli ioni di litio", "stato di carica", "bilanciamento delle celle"]
references:
  - title: "Battery balancing"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Battery_balancing"
    license: "CC-BY-SA-4.0"
    note: "Weakest cell limits a series pack in charge and discharge, passive and active balancing, parallel cells balance naturally, runaway as a possible result of ignored cell limits."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

One lithium-ion cell gives a few volts, whatever its size. An electric car needs hundreds of volts and tens of kilowatt-hours, so many cells are joined into a **pack**. Joining them is easy on paper: cells in series add voltage, cells in parallel add charge. The difficulty is that the cells are never quite equal. In a series chain they are like climbers on one rope: the group goes as far as the weakest one can.

A pack is therefore more than its cells. It also contains sensors, a cooling system, switches that can disconnect it, and a *battery management system*, the electronics that watch every cell or parallel group and keep it within its limits.

## Voltage, capacity and resistance of a pack

Model each [cell](../../physical-chemistry/electrochemistry/batteries.md) as an ideal source of open-circuit voltage $V_\text{oc}$ in series with an internal resistance $R$ (in $\Omega$). Let $Q$ be its capacity, the charge it can deliver, in $\mathrm{A\,h}$ ($1\unit{A\,h} = 3600\unit{C}$). Build a pack with $N_s$ groups in series, each made of $N_p$ equal cells in parallel. The current $I$ is positive during discharge.

Apply [Kirchhoff's laws](../../electromagnetism/circuits/kirchhoffs-laws.md). At the node of a parallel group the cell currents add up to $I$. Equal cells share it equally, so each carries $I/N_p$, and the voltage of the group is

$$
V_\text{group} = V_\text{oc} - \frac{R\,I}{N_p} .
$$

The same current $I$ passes through every group, and around the loop the group voltages add:

$$
V = N_sV_\text{oc} - R_\text{pack}I , \qquad R_\text{pack} = \frac{N_s}{N_p}R .
$$

The pack is empty when each cell has given its charge $Q$, that is after $Q_\text{pack} = N_pQ$. The energy is

$$
E = (N_sV_\text{oc})(N_pQ) = N_sN_p\,V_\text{oc}Q ,
$$

with $V_\text{oc}$ averaged over the discharge. It depends only on the *number* of cells. The arrangement decides how the energy is divided between volts and ampere-hours. High voltage is preferred for high power, because the same power then needs less current and thinner cables.

Currents are often quoted as a **C-rate**, the current divided by the capacity: at $1\mathrm C$ a pack is emptied in one hour, at $2\mathrm C$ in half an hour.

## State of charge

The **state of charge** $s$ is the fraction of the capacity still available, from $0$ to $1$. By conservation of charge,

$$
s(t) = s(0) - \frac{1}{Q_\text{pack}}\int_0^t I\,\dd t' .
$$

This is *coulomb counting*. It is precise for short times, but the error of the current sensor is integrated too. An offset of $0.5\unit{A}$ on a $200\unit{A\,h}$ pack shifts the estimate by $5\unit{A\,h}$, or $2.5\%$, in ten hours.

The second method reads $V_\text{oc}$, which falls as the cell empties. It has no drift, but the cell must rest first, and in cells with an iron phosphate electrode the curve is so flat that the voltage says little over a wide range. Practical systems combine both, correcting the count with a voltage model, often through a [Kalman filter](../../control-engineering/state-space-control/kalman-filter.md).

## Weak cells and balancing

Each cell must stay between two voltages. For many oxide cathodes the limits are near $4.2\unit{V}$ and $3.0\unit{V}$. Above the upper one side reactions and lithium plating begin; far below the lower one the copper current collector may dissolve.

In a series chain, discharge must stop when the *first* group reaches the lower limit, and charging when the first reaches the upper one. Suppose all groups start full, and one has $45\unit{A\,h}$ instead of $50$. The chain delivers $45\unit{A\,h}$ and $5\unit{A\,h}$ stay unused in every other group. Reading the total voltage would not reveal the danger, because one weak cell among a hundred changes the sum very little.

![Top: illustrative voltage curves of a 50 Ah cell and a weaker 45 Ah cell in the same series chain. The weak one reaches the lower limit first, while the others still hold 5 Ah. Bottom: heat balance of a cell with a self-heating reaction of activation energy 120 kJ/mol and coolant at 25 °C. Solid curves are heat production in three cases, the dashed line is heat removal. The middle curve only touches the line, 6.4 K above the coolant; the upper one never meets it and the temperature runs away.](../../../figures/energy-engineering/renewable-energy-and-storage/weak-cell-and-thermal-runaway.svg)

A different defect is a chain whose cells have equal capacities but different states of charge, for example because they self-discharge at slightly different rates. Then the fullest stops the charge and the emptiest stops the discharge. **Balancing** cures this. In *passive* balancing a resistor drains the cells that are too full. In *active* balancing a converter moves charge between cells. To remove $2.5\unit{A\,h}$ through a resistor drawing $0.10\unit{A}$ takes $25\unit{h}$, so the system works little by little, usually near the end of charge.

Balancing aligns states of charge. It cannot give back lost capacity. With passive balancing the weakest group still sets the capacity of the chain. Active balancing during discharge can recover part of the difference.

In a *parallel* group there is one common voltage, so states of charge level out by themselves. The currents, however, need not be equal. Two cells with the same $V_\text{oc}$ and resistances $1.2$ and $1.5\unit{m\Omega}$ share $200\unit{A}$ in inverse ratio: $111$ and $89\unit{A}$.

## Worked example: a car pack

Take cells of $3.7\unit{V}$ average, $50\unit{A\,h}$ and $1.2\unit{m\Omega}$, with $N_s = 96$ and $N_p = 4$, so $384$ cells.

1. **Pack values.** $V_\text{oc} = 96\cdot3.7 = 355\unit{V}$, $Q_\text{pack} = 200\unit{A\,h}$, $E = 71.0\unit{kW\,h}$ and $R_\text{pack} = (96/4)\cdot1.2 = 28.8\unit{m\Omega}$. With the limits above, the voltage ranges from $288$ to $403\unit{V}$.
2. **Current at a given power.** From $P = VI = V_\text{oc}I - R_\text{pack}I^2$, taking the smaller root,

$$
I = \frac{V_\text{oc} - \sqrt{V_\text{oc}^2 - 4R_\text{pack}P}}{2R_\text{pack}} .
$$

3. **Cruising, $P = 20\unit{kW}$.** $I = 56.6\unit{A}$, a rate of $0.28\mathrm C$. The heat is $R_\text{pack}I^2 = 92\unit{W}$ and the efficiency $99.5\%$.
4. **Full acceleration, $P = 150\unit{kW}$.** $I = 438\unit{A}$, or $2.2\mathrm C$, and the voltage drops to $343\unit{V}$. The heat is $5.5\unit{kW}$, with an efficiency of $96.4\%$: $7.5$ times the power gives $60$ times the heat.
5. **Heating.** Each cell receives $14.4\unit{W}$. With a mass of $0.90\unit{kg}$ and $1000\unit{J/(kg\,K)}$, it warms by about $1\unit{K}$ per minute without cooling.

**Check.** For small $P$ the root expands to $I \approx P/V_\text{oc}$, as expected when the losses are negligible: $20\,000/355 = 56.3\unit{A}$.

## Ageing

Capacity is lost in two ways. *Calendar ageing* goes on even at rest, as the film on the negative electrode grows roughly as the square root of time. *Cycle ageing* grows with use. A simple empirical model for the fraction lost is

$$
\ell = a\sqrt t + bN ,
$$

with $t$ in years and $N$ the number of full cycles. For assumed values $a = 3\%$ per root year, $b = 0.010\%$ and $200$ cycles a year, after six years $\ell = 3\sqrt6 + 0.010\cdot1200 = 7.3 + 12 = 19\%$. Heat speeds up the film, and so does storage at a high state of charge; charging in the cold favours lithium plating. Resistance also rises with age, so an old pack loses power as well as range.

## Thermal runaway

Above a certain temperature, reactions between the electrodes and the electrolyte release heat, and by the [Arrhenius equation](../../physical-chemistry/chemical-kinetics/arrhenius-equation.md) their rate grows as $e^{-E_a/R_gT}$, with $E_a$ the activation energy and $R_g$ the gas constant. Cooling grows only in proportion to the temperature difference. Let $A$ be the scale of heat production and $K$ the cooling coefficient in $\mathrm{W/K}$, with coolant at $T_0$. A steady state needs

$$
A\,e^{-E_a/R_gT} = K(T - T_0) .
$$

The critical case is the one where the curve just touches the line. There the slopes are equal too:

$$
A\,e^{-E_a/R_gT}\,\frac{E_a}{R_gT^2} = K .
$$

Divide the first equation by the second:

$$
T - T_0 = \frac{R_gT^2}{E_a} .
$$

For $E_a = 120\unit{kJ/mol}$ and $T_0 = 298\unit{K}$ this gives $6.4\unit{K}$. The lesson is general: a self-heating body that is stable runs only slightly hotter than its surroundings. If production exceeds the critical value there is no steady state, and the temperature rises until the reactants are consumed.

A short circuit, overcharge, crushing or external heating can push one cell over the limit. Its heat may then push its neighbours, so pack design aims to stop *propagation*, with spacing, barriers, cooling and vents for the gas.

## Common mistakes and limits

- **Adding capacities in series.** A series chain of $50\unit{A\,h}$ cells has $50\unit{A\,h}$.
- **Checking only the pack voltage.** Limits apply to each cell.
- **Mixing old and new cells.** The old ones set the limit in series and share current badly in parallel.
- **Taking $R$ as a constant.** It rises in the cold and near empty, and depends on how long the current has lasted. The model above has no such memory.
- **One reaction only.** Real runaway is a sequence of reactions, and the model ignores the consumption of reactants. It explains the threshold, not its exact temperature.

Packs are one of the stores compared in [energy storage](energy-storage.md). Their direct current is adapted to loads by circuits such as the [boost converter](../../electrical-engineering/power-electronics/boost-and-buck-boost-converters.md) and the [inverter](../../electrical-engineering/power-electronics/inverters-and-pulse-width-modulation.md), and the flow of heat out of the cells is a case for [thermal resistance networks](../engineering-heat-transfer/thermal-resistance-networks.md).
