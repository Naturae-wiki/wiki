---
id: thermodynamics/first-law/internal-energy
title: "Internal energy"
summary: "The state function whose change is fixed by adiabatic work: Joule's experiments."
prerequisites: [thermodynamics/first-law/thermodynamic-work, thermodynamics/temperature-and-heat/heat]
tags: [thermodynamics, energy, state-functions]
references:
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 12.2 \"First law of Thermodynamics: Thermal Energy and Work\": internal energy."
  - title: "Internal energy"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Internal_energy"
    license: "CC-BY-SA-4.0"
    note: "Exclusion of the kinetic and potential energy of the system as a whole, state function, only differences measurable, ideal-gas case."
aliases: [energia interna]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Hold a sealed, insulated flask of water still on a table. Seen from outside it has no kinetic energy, and nothing about it seems to be going on. Yet its molecules fly about, spin and pull on one another, and all of that carries energy. **Internal energy** is the name for this hidden store. The picture to keep in mind is a bank balance: it can be raised by payments of two kinds, work and heat, and the balance keeps no record of which kind came in. Thermodynamics makes the idea precise without mentioning molecules at all, by measuring how much work it takes to change an insulated system from one state to another. This page gives that definition, tests it on a gas, and then connects it with the microscopic picture.

## What is counted

The **internal energy** $U$ of a system, in joules, is the total energy of its microscopic constituents, measured in the frame where the system as a whole is at rest. It includes

- the kinetic energy of the disordered motion of the molecules: flight, rotation and vibration;
- the potential energy of the forces between molecules and inside them.

It leaves out the kinetic energy $\frac12mv^2$ of the system moving as a whole and its potential energy $mgh$ in an outside field. A flask of water on a train has the same internal energy as one on the platform in the same state.

$U$ is an *extensive* quantity: two identical flasks together have twice the internal energy of one.

## Definition through adiabatic work

Enclose a system in **adiabatic** walls, which let no heat through. Its state can now be changed only by doing work: stirring it, compressing it, or passing a current through a resistor inside it. Joule's experiments in the 1840s, and many since, support one general fact:

> The work needed to take a thermally insulated system from a given state A to a given state B is the same, whatever kind of work is done and through whatever intermediate states the system passes.

A quantity that depends only on the end points can be written as a difference of a function of the state. That function is the internal energy:

$$
U_B - U_A = -W_\text{ad},
$$

where $W_\text{ad}$ is the work done **by** the system, in joules, so that $-W_\text{ad}$ is the work done on it. Positive work done on an insulated system raises $U$ by the same amount.

Two remarks complete the definition.

- **Only differences are fixed.** Adding the same constant to $U$ in every state changes nothing measurable. We may choose a reference state and call its energy zero.
- **Some changes go one way only.** Stirring can warm insulated water but can never cool it. If B cannot be reached from A adiabatically, A can be reached from B, and the same formula gives the difference with the roles exchanged. The reason for the one-way traffic is the [second law](../second-law/principle-of-increase-of-entropy.md).

## Worked example: three routes, one answer

One mole of a diatomic ideal gas goes from A ($300\unit{K}$, $10\unit{L}$) to B ($350\unit{K}$, $20\unit{L}$) inside insulating walls. Its molar heat capacity at constant volume is $\frac52R = 20.79\unit{J/(mol\,K)}$, and a reversible adiabatic change keeps $TV^{0.4}$ constant ([adiabatic process](adiabatic-process.md)).

1. **Expand, then stir.** Expanding slowly to $20\unit{L}$ cools the gas to $300\times2^{-0.4} = 227.4\unit{K}$, and it gives away $20.79\times72.6 = 1510\unit{J}$. A paddle then warms it to $350\unit{K}$, which takes $20.79\times122.6 = 2549\unit{J}$. Net work done on the gas: $2549 - 1510 = 1039\unit{J}$.
2. **Stir, then expand.** The gas must first be stirred up to $350\times2^{0.4} = 461.8\unit{K}$, at a cost of $3364\unit{J}$. The expansion returns $2324\unit{J}$. Net, up to rounding: $1039\unit{J}$.
3. **Expand into a vacuum, then stir.** A [free expansion](free-expansion.md) involves no work and leaves the temperature at $300\unit{K}$. Stirring up to $350\unit{K}$ costs $20.79\times50 = 1039\unit{J}$.

![Left: three adiabatic routes for one mole of diatomic gas from A (300 K, 10 L) to B (350 K, 20 L): expand then stir (1, solid), stir then expand (2, dashed), and free expansion then stirring (3, dotted; the slanted line only joins its end points, since the gas is not in equilibrium in between). Right: the work put in by stirring (solid bars) and given back in expansion (hatched). The net work is 1039 J on every route.](../../../figures/thermodynamics/first-law/adiabatic-work-routes.svg)

The individual payments differ by thousands of joules, but the total is always $U_B - U_A = 1039\unit{J}$. For a gas whose heat capacity is known this is a consistency check; for an unknown substance it is how $U$ would be measured.

## Heat as the remainder

Now remove the insulation. The same change from A to B may need less work, more work or none: a flame under the cylinder can do part of the job. Since $U_B - U_A$ is already known from the adiabatic measurement, whatever the work does not account for must have crossed the boundary in another way. That remainder is the [heat](../temperature-and-heat/heat.md) absorbed:

$$
Q = (U_B - U_A) + W,
$$

where $W$ is the work done by the system in the actual process. Rearranged as $\Delta U = Q - W$, this is the [first law of thermodynamics](first-law-of-thermodynamics.md). If a flame supplies $800\unit{J}$ during the change above, the work done on the gas must be $1039 - 800 = 239\unit{J}$.

## A function of the state

Because $U$ depends only on the state, its change is the same along every path, and around a closed [cycle](cyclic-processes.md) it is zero, $\oint\dd U = 0$. This is of great practical use. When the real process is violent and has no path on a diagram, we can compute $\Delta U$ along any convenient path between the same end states.

**Example.** $2.0\unit{mol}$ of helium is warmed from $300$ to $400\unit{K}$ by some unspecified process. Whatever happened, $\Delta U = \frac32\times2.0\times8.314\times100 = 2.49\unit{kJ}$. The heat and the work cannot be found from the information given.

## What the molecules contribute

[Kinetic theory](../kinetic-theory-of-gases/equipartition-of-energy.md) fills in the content of $U$. For $n$ moles at absolute temperature $T$, with $R = 8.314\unit{J/(mol\,K)}$ and the zero of energy chosen at $T = 0$ in the formula:

- **Monatomic ideal gas:** $U = \frac32nRT$, the kinetic energy of flight in three directions.
- **Diatomic ideal gas near room temperature:** $U = \frac52nRT$, where the extra $nRT$ is rotation.
- **Real gases, liquids and solids:** $U$ depends on the volume as well as on $T$, because the potential energy of the molecules depends on how far apart they are.

An ideal gas has no forces between molecules, hence no such potential energy, and $U$ depends on temperature alone. Phase changes show the opposite extreme: boiling water at a fixed $100^\circ\mathrm{C}$ greatly increases its internal energy, since the molecules must be pulled apart.

## Checks and common mistakes

**Dimensions.** $nRT$ has units $\mathrm{mol\cdot J/(mol\,K)\cdot K = J}$. **Limit.** If B is the same state as A, every adiabatic route needs zero net work, as it should.

- **"The body contains heat."** It contains internal energy. Heat and work are transfers, and exist only while a process is going on.
- **"Same temperature means same internal energy."** True for a fixed amount of an ideal gas, false for real substances, as boiling shows.
- **"Internal energy includes the motion of the whole body."** It does not. A thrown ball gains internal energy only when an impact or the drag of the air turns ordered motion into disordered motion.
- **Using $\Delta U = nC_V\,\Delta T$ for anything.** It holds for every process of an ideal gas with constant $C_V$, but for other substances only at constant volume.

## Connections

The page builds on [thermodynamic work](thermodynamic-work.md) and [heat](../temperature-and-heat/heat.md). It leads directly to the [first law](first-law-of-thermodynamics.md) and to the [specific heats of gases](specific-heats-of-gases.md). Adding $pV$ to $U$ gives the [enthalpy](../thermodynamic-potentials/enthalpy.md), better suited to processes at constant pressure, and the [fundamental thermodynamic relation](../thermodynamic-potentials/fundamental-thermodynamic-relation.md) writes $\dd U$ in terms of entropy and volume.
