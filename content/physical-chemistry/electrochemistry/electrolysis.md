---
id: physical-chemistry/electrochemistry/electrolysis
title: "Electrolysis and Faraday's laws"
summary: "Driving a reaction with an external voltage, competing electrode reactions, and the proportionality between charge and amount of product."
prerequisites: [physical-chemistry/electrochemistry/standard-electrode-potentials, general-chemistry/chemical-reactions/stoichiometry]
tags: [physical-chemistry, electrochemistry, electrolysis, faraday-laws, overpotential]
aliases: [elettrolisi, leggi di Faraday, cella elettrolitica]
references:
  - title: "Chemistry 2e, Electrolysis"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68827/index.cnxml"
    license: "CC-BY-4.0"
    note: "Molten and aqueous sodium chloride, water, competing electrode reactions, chlor-alkali process, relation between charge and moles of electrons."
  - title: "Chemistry 2e, Standard Electrode (Half-Cell) Potentials"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68870/index.cnxml"
    license: "CC-BY-4.0"
    note: "Standard potentials of the chlorine, oxygen, water, sodium, copper, silver, zinc, nickel and iron couples."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A galvanic cell lets a favourable reaction push electrons through a wire. Electrolysis does the opposite: a power supply pushes electrons through a cell and forces a reaction that would not go by itself. Water is split into hydrogen and oxygen, molten salt into sodium and chlorine, and a flat battery is brought back to its charged state.

The picture to keep in mind is a pump. Water runs downhill through a turbine and does work; to bring it back up, a pump must supply at least that work, and in practice more. The electrons are metered as exactly as litres of water: the charge that passes fixes how much substance can be made.

## An electrolytic cell

Two electrodes dip in an **electrolyte**, a medium with mobile ions: a solution, a molten salt or an ion-conducting solid. A direct-current source draws electrons from one electrode and pushes them into the other.

- At the electrode that receives electrons something is reduced. It is the **cathode**, and it is connected to the *negative* terminal of the source.
- At the electrode that loses electrons something is oxidised. It is the **anode**, connected to the *positive* terminal.

The names follow the reaction, as in [galvanic cells](galvanic-cells.md): anode for oxidation, cathode for reduction. The signs are exchanged, because now the source decides which way the electrons go. Inside the electrolyte cations drift to the cathode and anions to the anode.

In molten sodium chloride there are only two kinds of ion, and the outcome is not in doubt:

$$
\mathrm{2\,Cl^- \rightarrow Cl_2(g) + 2\,e^-} \qquad\qquad \mathrm{Na^+ + e^- \rightarrow Na(l)}
$$

## How much voltage is needed

Write the reaction to be forced and calculate $E_\text{cell}=E_\text{cathode}-E_\text{anode}$. It is negative. The source must apply at least the opposite voltage. For water, with the [standard potentials](standard-electrode-potentials.md) of its two couples,

$$
\mathrm{2\,H_2O(l)\rightarrow 2\,H_2(g)+O_2(g)} \qquad E^\circ_\text{cell} = 0-1.229 = -1.229\unit{V}
$$

so not less than $1.229\unit{V}$ is required at $25\unit{°C}$ with both gases at $1\unit{bar}$. The value is the same in acidic and alkaline solutions, because a change of pH shifts both electrodes equally. In base the tabulated potentials are $-0.828\unit{V}$ and $+0.401\unit{V}$, and their difference is again $1.229\unit{V}$.

A cell that works at a useful rate needs more:

$$
V_\text{applied} = |E_\text{cell}| + \eta_\text{anode} + \eta_\text{cathode} + IR_\text{cell}
$$

The **overpotentials** $\eta$ (taken here as positive magnitudes) are the extra voltages that make the electrode reactions run at the required speed. The last term is the voltage lost in driving the current $I$ through the resistance $R_\text{cell}$ of the electrolyte. The excess energy becomes heat. Overpotentials depend on the electrode material and on the current; the evolution of oxygen usually needs a large one.

## Which reaction wins

In a solution several species can react at each electrode. The rule from thermodynamics is:

- at the **cathode**, the couple with the *highest* potential is reduced first;
- at the **anode**, the couple with the *lowest* potential is oxidised first.

Each choice makes the required voltage as small as possible. The potentials must be those at the actual concentrations, and the rule is only a first guess, since a favoured reaction may be slow.

Consider a neutral solution of sodium chloride. At the cathode, sodium ions ($-2.71\unit{V}$) compete with water, whose reduction to hydrogen at $\mathrm{pH}\ 7$ lies at $-0.41\unit{V}$. Water wins by more than two volts, so sodium metal does not form in ordinary aqueous electrolysis:

$$
\mathrm{2\,H_2O + 2\,e^- \rightarrow H_2 + 2\,OH^-}
$$

At the anode, water (the oxygen couple is at $+0.81\unit{V}$ at $\mathrm{pH}\ 7$) competes with chloride ($+1.36\unit{V}$ under standard conditions). By the rule, oxygen should form. In concentrated brine the main product is chlorine, because the oxidation of water, which must remove four electrons and join two oxygen atoms, is slow and needs a high overpotential on the electrodes used. Here kinetics overrules thermodynamics. In dilute solutions oxygen appears too.

![Left: cell for the electrolysis of brine. The source pulls electrons out of the anode, where chloride becomes chlorine, and pushes them into the cathode, where water gives hydrogen and hydroxide; sodium ions cross the membrane. Right: potentials of the competing couples. Water is reduced rather than sodium ions, as the potentials predict; chlorine forms rather than oxygen, against the prediction, because oxygen evolution is slow.](../../../figures/physical-chemistry/electrochemistry/brine-electrolysis-and-competing-reactions.svg)

The sum of the two half-reactions is the **chlor-alkali process**,

$$
\mathrm{2\,NaCl + 2\,H_2O \rightarrow Cl_2 + H_2 + 2\,NaOH}
$$

which makes three useful products at once. A membrane that lets cations through keeps chlorine away from the hydroxide, with which it would react.

If the anode itself can be oxidised, it joins the competition. With copper electrodes in copper(II) sulfate, the anode dissolves ($+0.34\unit{V}$, much easier than making oxygen) and copper is deposited on the cathode. This is how copper is purified. Impurities such as zinc, iron and nickel dissolve too, but having lower potentials they stay in solution; silver and gold, with higher potentials, do not dissolve and fall to the bottom. The potentials of anode and cathode reactions are nearly equal, so the voltage needed is mostly that of the losses.

## Faraday's laws

Michael Faraday found that the mass of substance produced is proportional to the charge passed, and that a given charge produces different substances in proportion to their molar masses divided by the number of electrons. Both laws follow from counting. A current $I$ flowing for a time $t$ carries a charge $Q=It$, which is $n_\mathrm{e}=Q/F$ moles of electrons, where $F=N_\mathrm{A}e=96\,485\unit{C/mol}$. If the half-reaction needs $z$ electrons for each unit of product, the amount of product is $n_\mathrm{e}/z$, and its mass is

$$
m = \frac{Q}{F}\,\frac{M}{z} = \frac{I\,t\,M}{z\,F}
$$

with $M$ the molar mass. If the current varies, $Q=\int I\,\dd t$. Dimensional check: $\mathrm{C/(C/mol)\times(g/mol)=g}$. The electrons are simply one more reactant in the [stoichiometry](../../general-chemistry/chemical-reactions/stoichiometry.md), and an ammeter with a clock is the balance on which they are weighed.

## Worked example: three cells in series

A current of $1.80\unit{A}$ flows for $50.0\unit{min}$ through three cells in series, containing copper(II) sulfate with copper electrodes, silver nitrate with silver electrodes, and dilute sulfuric acid with platinum electrodes. In series the same charge passes through each:

$$
Q = 1.80\unit{A}\times3000\unit{s} = 5400\unit{C} \qquad n_\mathrm{e} = \frac{5400}{96485} = 0.05597\unit{mol}
$$

- **Copper**, $z=2$: $0.02798\unit{mol}\times63.55\unit{g/mol} = 1.78\unit{g}$.
- **Silver**, $z=1$: $0.05597\unit{mol}\times107.87\unit{g/mol} = 6.04\unit{g}$. More than three times the mass of copper, because the atom is heavier and needs one electron instead of two.
- **Hydrogen**, $z=2$, and **oxygen**, $z=4$: $0.02798$ and $0.01399\unit{mol}$. At $25\unit{°C}$ and $1\unit{bar}$, where a mole of gas occupies $24.79\unit{L}$, the volumes are $0.694$ and $0.347\unit{L}$, in the ratio $2:1$ required by the formula of water.

Suppose the copper cathode has gained only $1.69\unit{g}$. The **current efficiency** is $1.69/1.78=95\%$: the rest of the charge went into a side reaction, for example the evolution of hydrogen. Faraday's law itself has not failed; the electrons have been counted against the wrong reaction.

## Energy is a different question

Charge fixes the amount, voltage fixes the energy, $w=QV$. Aluminium is made by electrolysis of its oxide in a molten fluoride, with $z=3$. One kilogram needs $3F/M = 1.07\times10^{7}\unit{C}$, or $2.98\times10^{3}\unit{A\,h}$, whatever the voltage. If a cell works at $4.2\unit{V}$, a plausible figure taken here as an example, the energy is

$$
2.98\unit{kA\,h}\times4.2\unit{V} = 12.5\unit{kW\,h}
$$

per kilogram. Reducing overpotential and resistance saves energy without changing the charge. The three electrons per light atom explain why aluminium is so demanding, and why recycling it, which only needs melting, saves so much.

## Common mistakes and limits

- **Defining the anode as the negative electrode.** That holds in a galvanic cell. When a rechargeable battery is charged, its positive electrode is where oxidation occurs.
- **Expecting the dissolved metal at the cathode in every case.** Ions of sodium, magnesium or aluminium are not reduced to the metal from water.
- **Forgetting $z$.** From $\mathrm{Fe^{3+}}$ a given charge deposits one third less iron than from $\mathrm{Fe^{2+}}$.
- **Reading $1.23\unit{V}$ as the working voltage.** It is the lower limit at vanishing current.
- **Assuming one reaction per electrode.** Two can share the current, in proportions that depend on voltage and concentrations.

## Connections

This page reverses the cells of [galvanic cells](galvanic-cells.md) and uses the [table of potentials](standard-electrode-potentials.md) to choose between reactions. The *Nernst equation* gives the potentials at real concentrations, and *electrode kinetics* the overpotentials. *Batteries* are electrolysed each time they are charged. The *extraction of metals* and the *halogens* depend on electrolysis for the elements that no common chemical agent will set free cheaply.
