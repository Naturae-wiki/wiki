---
id: physical-chemistry/electrochemistry/galvanic-cells
title: "Galvanic cells"
summary: "How separating the two halves of a redox reaction makes electrons flow through a circuit, with electrodes, salt bridge and cell notation."
prerequisites: [general-chemistry/chemical-reactions/redox-reactions]
tags: [physical-chemistry, electrochemistry, galvanic-cell, electrodes, salt-bridge]
aliases: [celle galvaniche, pila elettrochimica, pila Daniell]
references:
  - title: "Chemistry 2e, Galvanic Cells"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68822/index.cnxml"
    license: "CC-BY-4.0"
    note: "Half-cells, anode and cathode, function of the salt bridge, inert electrodes and rules of cell notation."
  - title: "Chemistry 2e, Standard Electrode (Half-Cell) Potentials"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68870/index.cnxml"
    license: "CC-BY-4.0"
    note: "Potentials of the zinc and copper couples, whose difference is the 1.10 V quoted for the zinc-copper cell."
  - title: "Chemistry 2e, Standard Thermodynamic Properties for Selected Substances"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68865/index.cnxml"
    license: "CC-BY-4.0"
    note: "Enthalpies and Gibbs energies of formation of aqueous zinc and copper(II) ions, used for the energy comparison."
  - title: "Salt bridge"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Salt_bridge"
    license: "CC-BY-SA-4.0"
    note: "Choice of an electrolyte with ions of similar mobility, gel with agar, reduction of the liquid junction potential."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Dip a strip of zinc in a solution of copper(II) sulfate and the reaction

$$
\mathrm{Zn(s) + Cu^{2+}(aq) \rightarrow Zn^{2+}(aq) + Cu(s)}
$$

runs at the surface of the metal. Electrons pass directly from zinc to copper ions, over atomic distances, and the energy released only warms the beaker. Now keep the zinc and the copper ions apart, and give the electrons a wire as their only way across. The same overall reaction takes place, but the electrons must travel through the wire, and on the way they can light a lamp or turn a motor. A device that does this is a **galvanic cell** (or voltaic cell).

The picture to keep in mind is a closed loop with two kinds of carriers. Electrons carry charge through the metal parts, ions carry it through the solutions, and at each electrode a half-reaction converts one current into the other. If any part of the loop is cut, everything stops.

## The parts of a cell

A cell consists of two **half-cells**. Each holds both forms of one redox couple, in contact with an **electrode**, an electronic conductor connected to the outer circuit. In the zinc-copper cell, known as the **Daniell cell**, one half-cell is zinc in a solution of zinc sulfate and the other is copper in a solution of copper(II) sulfate. The [half-reactions](../../general-chemistry/chemical-reactions/redox-reactions.md) are

$$
\mathrm{Zn(s) \rightarrow Zn^{2+}(aq) + 2\,e^-} \qquad\qquad \mathrm{Cu^{2+}(aq) + 2\,e^- \rightarrow Cu(s)}
$$

The electrodes are named after what happens on them:

- the **anode** is the electrode where **oxidation** occurs, here zinc;
- the **cathode** is the electrode where **reduction** occurs, here copper.

In a galvanic cell oxidation leaves electrons on the anode, so the anode is the **negative** terminal, and electrons flow through the outer circuit from anode to cathode. The conventional electric current, defined by the motion of positive charge, goes the other way.

![Zinc-copper cell delivering current. Zinc dissolves at the anode, on the left, and electrons go through the wire and the load to the copper cathode, where copper ions are deposited. In the salt bridge, nitrate ions move toward the zinc half-cell and potassium ions toward the copper half-cell, so both solutions stay neutral.](../../../figures/physical-chemistry/electrochemistry/zinc-copper-cell.svg)

## Why the solutions must be connected

Suppose the wire is in place but the two solutions are separate. Zinc ions entering the left solution would make it positive, and the loss of copper ions would leave the right one negative, with sulfate in excess. The resulting voltage opposes the transfer of further electrons and soon cancels the tendency of the reaction.

How soon? Two separate beakers behave like the plates of a capacitor with a small capacitance, say $C \approx 10\unit{pF}$ as an order of magnitude. For the cell voltage $E \approx 1.1\unit{V}$ the charge needed is

$$
Q = CE \approx 10^{-11}\unit{F}\times1.1\unit{V} \approx 1.1\times10^{-11}\unit{C}
$$

or $1.1\times10^{-16}\unit{mol}$ of electrons. No chemical analysis would notice such an amount. For all practical purposes nothing reacts until ions can move between the half-cells.

The **salt bridge** makes this possible. It is a tube filled with a concentrated electrolyte, often held in a gel, whose ends dip in the two solutions. Its anions drift toward the anode half-cell, where positive ions are being produced, and its cations drift toward the cathode half-cell, where positive ions are being consumed. A porous wall between the solutions can do the same job. A good bridge electrolyte meets two conditions:

- it does not react with the solutions. Potassium chloride is a common choice, but not next to a solution of silver ions, where silver chloride would precipitate; potassium nitrate avoids this;
- its cation and anion move at similar speeds. Where two solutions touch, ions that diffuse at different rates set up a small extra voltage, the *liquid junction potential*, and similar mobilities keep it small.

The bridge also keeps the solutions from mixing quickly. If copper ions reached the zinc, they would react there directly, and their electrons would never enter the wire.

## Cell notation

A cell can be described in one line. For the Daniell cell,

$$
\mathrm{Zn(s)\,|\,Zn^{2+}(aq)\,\|\,Cu^{2+}(aq)\,|\,Cu(s)}
$$

- A single bar marks a boundary between two phases.
- A double bar marks a salt bridge.
- A comma separates species in the same phase.
- The anode is written on the left and the cathode on the right. In between, the order is that in which the phases follow one another. Concentrations and pressures may be added in brackets.

Not every couple contains a metal that can serve as the electrode. The couple $\mathrm{Fe^{3+}/Fe^{2+}}$ has both forms in solution, and the couple $\mathrm{H^+/H_2}$ has none that conducts as a metal does. Then an **inert electrode**, typically platinum or graphite, supplies or collects the electrons without being used up. Zinc with iron(III) ions gives

$$
\mathrm{Zn(s)\,|\,Zn^{2+}(aq)\,\|\,Fe^{3+}(aq),\,Fe^{2+}(aq)\,|\,Pt(s)}
$$

for the reaction $\mathrm{Zn + 2\,Fe^{3+} \rightarrow Zn^{2+} + 2\,Fe^{2+}}$. To read a diagram, write the oxidation of the couple on the left, the reduction of the couple on the right, and add them with equal numbers of electrons.

## The cell voltage

The **cell voltage** (cell potential) $E_\text{cell}$ is the electric potential of the right-hand electrode minus that of the left-hand one, measured when practically no current flows:

$$
E_\text{cell} = E_\text{cathode} - E_\text{anode}
$$

It is measured in volts, joules per coulomb, and says how much electrical energy each coulomb can deliver at most. For the Daniell cell at $25\unit{°C}$ with both ions at standard concentration it is $1.10\unit{V}$. A positive value means that the reaction runs as written, with the left electrode as the anode. If the measured value is negative, the spontaneous reaction is the reverse one and the diagram should be turned round.

The voltage does not depend on the size of the cell. Doubling electrodes and solutions doubles the amount of reaction and the charge available, and therefore the energy, but the ratio of energy to charge stays the same. Higher voltages are obtained by connecting cells in series.

## Worked example: charge, mass and energy

A Daniell cell delivers a steady $0.200\unit{A}$ for $2.00\unit{h}$. The charge is

$$
Q = It = 0.200\unit{A}\times7200\unit{s} = 1440\unit{C}
$$

One mole of electrons carries the Faraday constant, $F = N_\mathrm{A}e = 96485\unit{C/mol}$, so $n_\mathrm{e} = 1440/96485 = 0.01492\unit{mol}$. Each zinc atom gives two electrons, and $7.46\times10^{-3}\unit{mol}$ of zinc dissolve:

$$
m_\mathrm{Zn} = 7.46\times10^{-3}\unit{mol}\times65.38\unit{g/mol} = 0.488\unit{g}
$$

The copper electrode gains the same amount in moles, $7.46\times10^{-3}\unit{mol}\times63.55\unit{g/mol} = 0.474\unit{g}$. The two electrodes together become slightly lighter, because the dissolved zinc weighs more than the deposited copper.

**A check with thermodynamics.** For each mole of zinc, $2F$ of charge crosses $1.10\unit{V}$. The greatest electrical work is therefore

$$
w_\text{max} = 2FE_\text{cell} = 2\times96485\unit{C/mol}\times1.10\unit{V} = 212\unit{kJ/mol}
$$

Tabulated Gibbs energies of formation of the two ions give $\Delta G^\circ = -147.1-65.5 = -212.6\unit{kJ/mol}$ for the reaction, the same within rounding. This is no accident, as the *Nernst equation* page shows. The reaction enthalpy, $-153.9-64.8=-218.7\unit{kJ/mol}$, is what the beaker would receive as heat if the zinc were simply dipped in the solution. The cell can turn most of it into work.

## Common mistakes and limits

- **Defining the anode by its sign.** The definition is oxidation. In *electrolysis*, where an external source drives the reaction, the anode is the positive electrode.
- **Sending electrons through the solution.** In water the charge is carried by ions; the electrons stay in the metals.
- **Thinking that the salt bridge supplies electrons or reacts.** It supplies ions that keep the solutions neutral.
- **Multiplying the voltage by the coefficients.** Writing the reaction for two moles of zinc doubles charge and energy, not volts.
- **Expecting the full voltage under load.** A current passes through the resistance of the solutions and requires finite reaction rates at the electrodes, so a working cell gives less than $E_\text{cell}$. As reactants are used up, the voltage falls further, until at equilibrium it is zero.

## Connections

This page puts to use the half-reactions of [oxidation-reduction reactions](../../general-chemistry/chemical-reactions/redox-reactions.md). *Standard electrode potentials* assigns a number to each half-cell, so that the voltage of any pair can be predicted, and the *Nernst equation* adds the effect of concentration. *Batteries* and *fuel cells* are galvanic cells built for use, *electrolysis* runs the loop in reverse, and *corrosion* is a cell short-circuited inside a piece of metal.
