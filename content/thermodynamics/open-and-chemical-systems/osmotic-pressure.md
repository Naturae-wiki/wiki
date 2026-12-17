---
id: thermodynamics/open-and-chemical-systems/osmotic-pressure
title: "Osmotic pressure"
summary: "Van 't Hoff's law for the osmotic pressure of a dilute solution."
prerequisites: [thermodynamics/open-and-chemical-systems/colligative-properties]
tags: [thermodynamics, solutions, osmosis]
aliases: [pressione osmotica]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
When a solution and its pure solvent are separated by a **semipermeable membrane**, which lets the solvent through but not the solute, solvent flows into the solution. The flow stops when the pressure on the solution side exceeds that on the solvent side by the **osmotic pressure** $\Pi$.

## Van 't Hoff's law

For a dilute solution with $n_s$ moles of solute in volume $V$,

$$
\Pi V = n_sRT, \qquad \Pi = cRT
$$

with $c$ the molar concentration of solute particles. Formally it is the ideal gas law applied to the solute.

## Derivation

At equilibrium the solvent's chemical potential must be equal on both sides of the membrane. On the solution side it is lowered by $RTx_s$ by the solute and raised by $v\Pi$ by the extra pressure ($v$ the molar volume of solvent): $v\Pi = RTx_s$. For a dilute solution $x_s \approx n_s/n_\text{solvent}$ and $n_\text{solvent}v \approx V$, giving $\Pi V = n_sRT$.

![Osmosis: solvent flows through a semipermeable membrane into the solution until the hydrostatic pressure difference equals the osmotic pressure $\Pi$.](../../../figures/thermodynamics/open-and-chemical-systems/osmosis.svg)

## Size of the effect

Osmotic pressures are large. A $0.1\unit{mol/L}$ sugar solution at $298\unit{K}$ has $\Pi = 100\cdot8.314\cdot298 \approx 2.5\times10^5\unit{Pa}$, the pressure of a $25\unit{m}$ column of water. Sea water ($c \approx 1.1\unit{mol/L}$ of ions) has $\Pi \approx 27\unit{bar}$.

## Biology

Cell membranes are approximately semipermeable. Red blood cells placed in pure water swell and burst as water flows in; in concentrated salt water they shrivel. Intravenous fluids are made isotonic with blood (about $0.30\unit{mol/L}$ of solute particles, $\Pi \approx 7.7\unit{bar}$ at body temperature). Plants use osmotic pressure to keep their cells rigid (turgor) and to help draw water from the soil.

## Reverse osmosis

Applying a pressure larger than $\Pi$ to the solution side pushes solvent out through the membrane, against its natural direction. Reverse osmosis is the main technology for desalinating sea water, at pressures of $50$ – $80\unit{bar}$, and uses energy close to the thermodynamic minimum set by the [entropy of mixing](entropy-of-mixing.md).

## Measuring molar masses

Because $\Pi$ is large even for tiny molar concentrations, osmometry measures the molar masses of proteins and polymers: a $1\unit{g/L}$ solution of a protein of $50\,000\unit{g/mol}$ gives $\Pi \approx 50\unit{Pa}$, easily measured as a $5\unit{mm}$ column of water, while its freezing-point depression would be only $4\times10^{-5}\unit{K}$.
