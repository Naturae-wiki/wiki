---
id: physical-chemistry/electrochemistry/batteries
title: "Batteries"
summary: "How primary and rechargeable cells store energy, with lead-acid and lithium-ion chemistry, capacity, specific energy and causes of ageing."
prerequisites: [physical-chemistry/electrochemistry/nernst-equation]
tags: [physical-chemistry, electrochemistry, batteries, lithium-ion, energy-storage]
aliases: [batterie, accumulatori, pile e accumulatori]
references:
  - title: "Chemistry 2e, Batteries and Fuel Cells"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68825/index.cnxml"
    license: "CC-BY-4.0"
    note: "Primary and secondary cells, electrode reactions and voltages of alkaline, lead-acid and lithium cobalt oxide cells, limit x = 0.5."
  - title: "Chemistry 2e, Standard Electrode (Half-Cell) Potentials"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68870/index.cnxml"
    license: "CC-BY-4.0"
    note: "Potentials of the two lead sulfate electrodes, whose difference is 2.04 V."
  - title: "Lithium-ion battery"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Lithium-ion_battery"
    license: "CC-BY-SA-4.0"
    note: "Specific energy 160 to 300 Wh/kg, electrolyte, interphase layer growing as the square root of time, lithium plating, cracking, thermal runaway."
  - title: "Lead-acid battery"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Lead%E2%80%93acid_battery"
    license: "CC-BY-SA-4.0"
    note: "Specific energy 35 to 40 Wh/kg, about 167 Wh/kg for the reactants alone, sulfation, gassing, grid corrosion, shedding of active material."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A battery is a chemical reaction kept waiting. The reactants sit in the same container, ready to react, but the electrons can pass between them only through an outside circuit. Connect a lamp and the reaction starts; disconnect it and the reaction practically stops. Strictly, one unit is a *cell* and a battery is a set of cells joined together, but everyday language uses the second word for both.

The picture to keep in mind is two shelves at different heights. Electrons on the upper shelf (the negative electrode) can fall to the lower one through the circuit and do work. Three numbers describe the store: how far they fall (the voltage), how many there are (the capacity), and how heavy the shelves are (the mass).

## Primary and rechargeable cells

A **primary cell** is used once. In the alkaline cell zinc is oxidised and manganese(IV) oxide is reduced, with concentrated potassium hydroxide as electrolyte. A simplified overall reaction is

$$
\mathrm{Zn(s) + 2\,MnO_2(s) \rightarrow ZnO(s) + Mn_2O_3(s)} \qquad E_\text{cell}\approx 1.4\unit{V}
$$

Only solids appear in it. By the [Nernst equation](nernst-equation.md) a reaction between pure solids would have $Q=1$ and a constant voltage until one of them is used up. The voltage of a real alkaline cell declines gradually, because manganese oxide changes its composition continuously as it takes up hydrogen instead of turning into a separate solid.

A **secondary** or rechargeable cell can be driven backwards: a source with a voltage higher than that of the cell forces the current the other way, as in *electrolysis*. For this to work many times, the products must stay where they form, in contact with the electrode, and must turn back into the original material with nearly the original shape. This is a harder demand than a good voltage, and few of the possible redox reactions satisfy it.

When a cell is charged, oxidation takes place at the positive electrode. To avoid confusion, battery engineers name the electrodes after their role in *discharge*: the anode is the negative electrode at all times. This page says negative and positive.

## The lead-acid cell

The negative electrode is lead, the positive one lead(IV) oxide, the electrolyte sulfuric acid. On discharge

$$
\mathrm{Pb(s) + SO_4^{2-} \rightarrow PbSO_4(s) + 2\,e^-}
$$

$$
\mathrm{PbO_2(s) + SO_4^{2-} + 4\,H^+ + 2\,e^- \rightarrow PbSO_4(s) + 2\,H_2O}
$$

(Most of the sulfate is actually present as $\mathrm{HSO_4^-}$, which changes the bookkeeping but not the overall reaction.) The sum is

$$
\mathrm{Pb + PbO_2 + 2\,H_2SO_4 \rightarrow 2\,PbSO_4 + 2\,H_2O}
$$

with $E^\circ_\text{cell} = 1.69-(-0.35) = 2.04\unit{V}$. Both electrodes turn into insoluble lead sulfate, which stays in place; this is what makes the cell rechargeable. Six cells in series give the car battery of $12\unit{V}$.

Here the electrolyte is a reactant. The Nernst equation reads

$$
E_\text{cell} = E^\circ_\text{cell} + \frac{RT}{2F}\ln\frac{a_\mathrm{H^+}^4\,a_\mathrm{SO_4^{2-}}^2}{a_\mathrm{H_2O}^2}
$$

so the voltage falls as the acid is consumed. The acid also becomes less dense, and its density shows the state of charge.

One more remark: $2.04\unit{V}$ exceeds the $1.23\unit{V}$ at which water can be split. A charged lead cell is therefore not at equilibrium with its own solvent. It survives because hydrogen and oxygen form very slowly on lead and lead oxide. If charging is pushed too far, the two gases do appear.

## The lithium-ion cell

Lithium is light and strongly reducing, but it reacts with water, so the electrolyte is a lithium salt in organic solvents. In the common design neither electrode is lithium metal. Both are solids that lithium can enter and leave while the framework stays in place. This is **intercalation**. Graphite and cobalt oxide, taken as the example here, are built of layers, and lithium slips in between them. For graphite and cobalt oxide, on discharge,

$$
\mathrm{Li}_x\mathrm{C_6} \rightarrow \mathrm{6\,C} + x\,\mathrm{Li^+} + x\,\mathrm{e^-}
$$

$$
\mathrm{Li}_{1-x}\mathrm{CoO_2} + x\,\mathrm{Li^+} + x\,\mathrm{e^-} \rightarrow \mathrm{LiCoO_2}
$$

Lithium ions cross the electrolyte and electrons cross the circuit, and they meet again in the oxide, where cobalt(IV) is reduced to cobalt(III). The layers of both hosts stay in place, which is why the process can be repeated hundreds of times or more.

![Left: lithium-ion cell delivering current. Lithium ions (dots) leave the graphite layers, cross the separator and enter the layers of cobalt oxide, while electrons go through the device. Right: specific energy of the reactants alone, 170 and 370 watt-hours per kilogram, compared with finished cells, 35 to 40 for lead-acid and 160 to 300 for lithium-ion.](../../../figures/physical-chemistry/electrochemistry/lithium-ion-cell-and-specific-energies.svg)

The net change is the transfer of lithium from one solid to another, so with $n=1$ per lithium atom

$$
E_\text{cell} = \frac{\mu_\mathrm{Li}(\text{negative}) - \mu_\mathrm{Li}(\text{positive})}{F}
$$

where $\mu_\mathrm{Li}$ is the chemical potential of lithium in each host. The electrolyte does not enter: its lithium ions are supplied at one side and taken at the other. The voltage, about $3.7\unit{V}$ on average, varies with $x$ because each host changes composition as it empties or fills.

## Capacity and specific energy

The **capacity** is the charge a cell can deliver, usually in ampere-hours: $1\unit{A\,h}=3600\unit{C}$. The energy is the average voltage times the capacity. For a comparison between chemistries, divide by mass. If the reactants for $n$ moles of electrons weigh $m$, the theoretical values are

$$
q = \frac{nF}{m} \qquad\qquad w = qE
$$

**Lead-acid.** One mole each of $\mathrm{Pb}$ ($207.2\unit{g}$) and $\mathrm{PbO_2}$ ($239.2\unit{g}$) and two of $\mathrm{H_2SO_4}$ ($196.1\unit{g}$), together $0.6425\unit{kg}$, give $n=2$. Then $nF = 2\times96485/3600 = 53.6\unit{A\,h}$, $q = 83.4\unit{A\,h/kg}$ and $w = 83.4\times2.04 = 170\unit{W\,h/kg}$.

**Lithium-ion.** In cobalt oxide only about half of the lithium is taken out, $x\approx0.5$, since the structure suffers beyond that. One mole of electrons then needs two moles of $\mathrm{LiCoO_2}$ ($195.7\unit{g}$) and one of $\mathrm{C_6}$ ($72.1\unit{g}$). This gives $q = 26.8/0.2678 = 100\unit{A\,h/kg}$ and, at $3.7\unit{V}$, $w = 370\unit{W\,h/kg}$.

The charge per kilogram is only a fifth higher for lithium-ion, the voltage nearly twice as high. The advantage of lithium-ion comes mainly from its higher voltage, and from needing less inactive material. Finished cells carry metal grids or foils, separator, solvent and case. Lead-acid cells reach about $35$ to $40\unit{W\,h/kg}$, less than a quarter of the theoretical value; lithium-ion cells reach about $160$ to $300$, the higher values with cathodes that hold more charge than cobalt oxide.

**In a phone.** A cell of $4.0\unit{A\,h}$ at $3.7\unit{V}$ stores $14.8\unit{W\,h}$. A full charge moves $4.0\times3600/96485 = 0.149\unit{mol}$ of lithium, only $1.0\unit{g}$, from one side to the other.

## Under load, and with age

When a current $I$ flows, the terminal voltage is lower than the equilibrium value, roughly $V = E_\text{cell}-IR_\text{int}$ with an internal resistance $R_\text{int}$ that also stands for slow reactions and diffusion. In the cold these slow down and the usable energy falls.

A rechargeable cell also loses capacity for good. The main causes are side reactions and mechanical wear.

- **Surface films.** At the low potential of charged graphite the solvent is reduced. The product is a thin solid layer that lets lithium ions through but blocks electrons, and so protects the solvent from further attack. It keeps growing, about as the square root of time, and each growth step locks up lithium that will not cycle again.
- **Lithium plating.** If charging is too fast or too cold, lithium deposits as metal on the graphite instead of entering it. Needles of metal may pierce the separator and cause a short circuit.
- **Cracking.** The hosts swell and shrink in each cycle; particles crack and lose electrical contact.
- **In lead-acid cells,** lead sulfate left for long in a discharged cell grows into large crystals that hardly react any more, the positive grid corrodes, and active material falls off.

Small losses accumulate. If each cycle keeps $99.98\%$ of the capacity, after $1000$ cycles $0.9998^{1000}=82\%$ is left.

A lithium-ion cell stores a flammable solvent next to an oxidant. If it is overheated, overcharged or crushed, heat-producing side reactions can feed themselves (*thermal runaway*), and for this reason electronic circuits limit voltage, current and temperature.

## Common mistakes and limits

- **Saying that a battery stores charge.** It is electrically neutral, full or flat. It stores energy in its reactants.
- **Expecting a larger cell to have a higher voltage.** Size raises the capacity. The voltage comes from the chemistry and from cells in series.
- **Confusing ampere-hours with watt-hours.** Capacities can be compared directly only at equal voltage.
- **Taking theoretical values as targets.** They leave out everything that makes a cell work.

## Connections

This page applies the [Nernst equation](nernst-equation.md) and the [standard potentials](standard-electrode-potentials.md) to cells made to store energy. Charging is a case of *electrolysis*, and the voltage lost under load is the subject of *electrode kinetics*. *Fuel cells* avoid the limit of a fixed store by feeding the reactants from outside.
