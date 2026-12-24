---
id: physical-chemistry/electrochemistry/standard-electrode-potentials
title: "Standard electrode potentials"
summary: "Half-cell potentials measured against the standard hydrogen electrode, and how they predict cell voltages and the direction of redox reactions."
prerequisites: [physical-chemistry/electrochemistry/galvanic-cells]
tags: [physical-chemistry, electrochemistry, electrode-potential, hydrogen-electrode, redox]
aliases: [potenziali standard di riduzione, potenziali elettrodici standard, serie elettrochimica]
references:
  - title: "Chemistry 2e, Electrode and Cell Potentials"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68823/index.cnxml"
    license: "CC-BY-4.0"
    note: "Definition of the standard hydrogen electrode and of electrode potentials, sign convention, meaning of the sign of the cell potential."
  - title: "Chemistry 2e, Standard Electrode (Half-Cell) Potentials"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68870/index.cnxml"
    license: "CC-BY-4.0"
    note: "All standard potentials used in the text and in the figure."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Ten half-cells can be paired in 45 ways, and a hundred in 4950. Nobody wants to measure all those voltages. Fortunately it is not necessary: give each half-cell one number, and the voltage of any pair is the difference of the two numbers. The same list then tells which metals dissolve in acids, which halogen displaces which, and in general who takes electrons from whom.

The picture to keep in mind is a map of heights. The height of a mountain is quoted above sea level, a level chosen by agreement, and the difference in height between two mountains does not depend on that choice. Here the sea level is a hydrogen electrode.

## Only differences can be measured

A voltmeter has two leads. Touching a zinc strip with one of them is easy, but the other must reach the solution, and the metal at its tip forms a second electrode there. What the instrument shows is the difference between two half-cells, never the potential of one. We therefore choose a reference half-cell and set its potential to zero.

The choice is the **standard hydrogen electrode** (SHE): a platinum electrode in contact with hydrogen gas at $p^\circ = 1\unit{bar}$ and with a solution of hydrogen ions in their standard state, which is an ideal solution at $c^\circ = 1\unit{mol/L}$. Its half-reaction is

$$
\mathrm{2\,H^+(aq) + 2\,e^- \rightleftharpoons H_2(g)} \qquad\qquad E^\circ = 0
$$

by convention at every temperature. Platinum is an inert conductor that also speeds up the exchange of electrons between hydrogen and its ions.

## Definition of the standard electrode potential

The **electrode potential** $E$ of a half-cell is the voltage of the [galvanic cell](galvanic-cells.md) in which that half-cell stands on the right and the SHE on the left, measured without current. For copper,

$$
\mathrm{Pt(s)\,|\,H_2(g)\,|\,H^+(aq)\,\|\,Cu^{2+}(aq)\,|\,Cu(s)}
$$

If in addition every species of the half-reaction is in its standard state (pure solids and liquids, gases at $1\unit{bar}$, solutes at $1\unit{mol/L}$ with ideal behaviour) the result is the **standard electrode potential** $E^\circ$, in volts. Tables usually give it at $25\unit{°C}$.

The half-cell on the right is treated as the site of reduction, so the table lists *reduction* half-reactions, and $E^\circ$ is also called the standard reduction potential. The sign then has a physical meaning. For copper $E^\circ = +0.337\unit{V}$: the copper electrode is positive relative to the SHE. For zinc $E^\circ = -0.762\unit{V}$: joined to the SHE, zinc is the negative electrode and it is the zinc that is oxidised. Whichever way a chemist writes the half-reaction, the electrode keeps the same polarity, so the electrode potential keeps its sign.

## From the table to a cell voltage

Take two half-cells, L on the left and R on the right. Imagine two cells in series: L against the SHE, and the SHE against R. The two hydrogen electrodes are identical, so whatever one consumes the other produces, and together they do nothing. The voltage of the first cell, right minus left, is $0-E^\circ_\mathrm{L}$; that of the second is $E^\circ_\mathrm{R}-0$. Voltages in series add:

$$
E^\circ_\text{cell} = E^\circ_\mathrm{R} - E^\circ_\mathrm{L} = E^\circ_\text{cathode} - E^\circ_\text{anode}
$$

The reference has cancelled, as sea level does. Had we assigned $+5\unit{V}$ to the SHE, all entries of the table would rise by $5\unit{V}$ and all cell voltages would stay as they are.

For copper and silver ($E^\circ = +0.800\unit{V}$), with copper on the left:

$$
E^\circ_\text{cell} = 0.800-0.337 = 0.463\unit{V}
$$

The value is positive, so the reaction runs with copper as the anode: $\mathrm{Cu + 2\,Ag^+ \rightarrow Cu^{2+} + 2\,Ag}$. The silver half-reaction has to be doubled to balance the electrons, but its potential is *not* doubled. A potential is an energy per unit of charge; twice as many electrons carry twice the energy, and the ratio is unchanged.

## Reading the direction of a reaction

![Standard electrode potentials at 25 °C drawn to scale. Each line joins the oxidised and the reduced form of a couple. The voltage of a cell under standard conditions is the vertical distance between two couples: 0.46 V for silver and copper, 1.10 V for copper and zinc. An oxidised form can oxidise, under standard conditions, any reduced form that lies lower.](../../../figures/physical-chemistry/electrochemistry/standard-potential-ladder.svg)

A high $E^\circ$ means that the oxidised form has a strong tendency to take electrons: it is a strong oxidising agent, and its partner is a weak reducing agent. A very negative $E^\circ$ means the opposite. On the ladder of the figure electrons go, under standard conditions, from the *reduced form of the lower couple* to the *oxidised form of the upper couple*.

- **Metals and acids.** Iron ($-0.447\unit{V}$) and zinc lie below $\mathrm{H^+/H_2}$ and can be dissolved by hydrogen ions, with evolution of hydrogen. Copper and silver lie above, and hydrogen ions at standard concentration do not dissolve them.
- **Copper in nitric acid.** Copper does react with nitric acid, but the oxidant there is nitrate: $\mathrm{NO_3^- + 4\,H^+ + 3\,e^- \rightarrow NO + 2\,H_2O}$ has $E^\circ=+0.957\unit{V}$, well above copper.
- **Iron(III) and halides.** The couple $\mathrm{Fe^{3+}/Fe^{2+}}$ lies at $+0.771\unit{V}$, between iodine ($+0.536\unit{V}$) and bromine ($+1.087\unit{V}$). So iron(III) oxidises iodide, with $0.771-0.536=0.235\unit{V}$, but not bromide, for which $0.771-1.087=-0.316\unit{V}$.

## Potentials do not add, but electrons times potentials do

Suppose we need $E^\circ$ of $\mathrm{Fe^{3+}+3\,e^-\rightarrow Fe}$ and the table offers only

$$
\mathrm{Fe^{3+} + e^- \rightarrow Fe^{2+}}\quad(+0.771\unit{V}) \qquad\qquad \mathrm{Fe^{2+} + 2\,e^- \rightarrow Fe}\quad(-0.447\unit{V})
$$

Adding the potentials would give $0.324\unit{V}$, which is wrong. What adds up along a sequence of steps is energy, and the electrical energy for $n$ moles of electrons that cross a voltage $E$ is $nFE$, with $F$ the Faraday constant. The three electrons of the total half-reaction must therefore account for the sum of the two steps:

$$
3F E^\circ = 1F\,(0.771\unit{V}) + 2F\,(-0.447\unit{V})
$$

$$
E^\circ = \frac{0.771-0.894}{3}\unit{V} = -0.041\unit{V}
$$

The potential of a combined half-reaction is the average of the steps, weighted with their electrons. In a complete cell reaction the weights are equal, because both halves exchange the same $n$, and this is why simple subtraction works there.

**Check with copper.** The table lists $\mathrm{Cu^{2+}+e^-\rightarrow Cu^+}$ at $+0.153\unit{V}$ and $\mathrm{Cu^++e^-\rightarrow Cu}$ at $+0.521\unit{V}$. Their weighted average is $(0.153+0.521)/2=0.337\unit{V}$, the measured value for $\mathrm{Cu^{2+}/Cu}$. The same numbers show that copper(I) ions are unstable in water toward $\mathrm{2\,Cu^+\rightarrow Cu^{2+}+Cu}$, since the couple in which $\mathrm{Cu^+}$ is reduced lies above the couple in which it is oxidised, by $0.521-0.153=0.368\unit{V}$.

## Other reference electrodes and other conventions

A hydrogen electrode is awkward to handle, and laboratories use more convenient references of known potential. One is silver covered with silver chloride, $\mathrm{AgCl(s)+e^-\rightarrow Ag(s)+Cl^-(aq)}$, with $E^\circ=+0.222\unit{V}$. A zinc electrode that reads $-0.984\unit{V}$ against it has $-0.984+0.222=-0.762\unit{V}$ against the SHE. A potential quoted without its reference is incomplete.

Biochemists use a different standard state for hydrogen ions, $\mathrm{pH}\ 7$, and write $E^{\circ\prime}$. On that scale the hydrogen couple itself is at $-0.41\unit{V}$, and couples that exchange $\mathrm{H^+}$ are shifted too. Values from the two kinds of table must not be mixed.

## Common mistakes and limits

- **Changing the sign of an anode's potential and then subtracting it.** Use reduction potentials for both electrodes and subtract once.
- **Applying $E^\circ$ far from standard conditions.** Concentration, pH and the formation of complexes or solids shift potentials. A difference of a volt is rarely overturned, one of a few hundredths of a volt easily is.
- **Taking a positive voltage as a promise.** It says that a reaction is favoured, not that it is fast. Aluminium lies far below hydrogen, yet a pan does not dissolve in water, because a thin layer of oxide covers the metal.
- **Equating the series with ionisation energies.** Lithium has the lowest potential of the alkali metals in the table, although a free lithium atom is the hardest of them to ionise. The potential also contains the energy to free atoms from the metal and the hydration of the ion, very strong for small $\mathrm{Li^+}$.
- **Using aqueous values in other solvents or in melts.** There the ions have different energies, and the order can change.

## Connections

This page puts numbers on the half-cells of [galvanic cells](galvanic-cells.md). The *Nernst equation* extends the potentials to any concentration and temperature and ties them to Gibbs energies and equilibrium constants. The table is the starting point for *electrolysis*, where the electrode reactions compete, for *batteries* and for *corrosion*. In biochemistry the *electron transport chain* is a ladder like that of the figure, which electrons cross in small steps.
