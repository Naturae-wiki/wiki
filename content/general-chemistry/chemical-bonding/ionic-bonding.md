---
id: general-chemistry/chemical-bonding/ionic-bonding
title: "Ionic bonding"
summary: "The bond between ions of opposite charge, why it leads to extended crystals instead of molecules, and the properties of ionic compounds."
prerequisites: [general-chemistry/atoms-and-amounts/periodic-trends]
tags: [general-chemistry, chemical-bonding, ionic-bond, ionic-crystals, lattice-energy]
aliases: ["Legame ionico"]
references:
  - title: "Chemistry 2e, Ionic Bonding"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68737/index.cnxml"
    license: "CC-BY-4.0"
    note: "Formation and charges of ions, formula from neutrality, no molecule in the solid, brittleness, conduction when molten or dissolved."
  - title: "Chemistry 2e, Standard Thermodynamic Properties for Selected Substances"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68865/index.cnxml"
    license: "CC-BY-4.0"
    note: "Enthalpies of formation of gaseous Na and Cl atoms and of solid NaCl used in the energy balance."
  - title: "Ionic bonding"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Ionic_bonding"
    license: "CC-BY-SA-4.0"
    note: "Lattice energy of NaCl of 787 kJ/mol from the thermochemical cycle, Madelung constant, partial covalent character, polarisation of anions, lack of directionality."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Table salt is made of sodium and chlorine, but no sodium chloride molecule can be found in a grain of it. The grain is a vast, regular stack of sodium ions, $\mathrm{Na^+}$, and chloride ions, $\mathrm{Cl^-}$, each surrounded by neighbours of the opposite sign. The attraction between these opposite charges is the **ionic bond**. It is not a link between two particular atoms: every ion attracts all the ions of opposite charge around it and repels all those of its own sign. From this picture follow the crystals, the high melting points, the brittleness and the electrical behaviour of salts.

## Which elements form ions

An ionic compound typically pairs a metal, whose atoms have [low ionisation energies](../atoms-and-amounts/periodic-trends.md), with a non-metal, whose atoms have high electron affinities. Main-group ions often end with the electron configuration of a noble gas:

- groups 1 and 2 lose all their valence electrons and give $\mathrm{M^+}$ and $\mathrm{M^{2+}}$, and aluminium gives $\mathrm{Al^{3+}}$;
- groups 16 and 17 complete their np subshell and give $\mathrm{X^{2-}}$ and $\mathrm{X^-}$.

Transition metals often form more than one cation, such as $\mathrm{Fe^{2+}}$ and $\mathrm{Fe^{3+}}$, with a partly filled d subshell. Groups of covalently bonded atoms can carry a charge as a whole: ammonium, $\mathrm{NH_4^+}$, and sulfate, $\mathrm{SO_4^{2-}}$, take part in ionic bonds in the same way.

A piece of matter is neutral, and this fixes the formula. For cations $\mathrm{M}$ of charge $+z_+e$ and anions $\mathrm{X}$ of charge $-z_-e$ in a compound $\mathrm{M}_a\mathrm{X}_b$,

$$
a\,z_+ = b\,z_- .
$$

With $\mathrm{Al^{3+}}$ and $\mathrm{O^{2-}}$ the smallest whole numbers are $a = 2$, $b = 3$: aluminium oxide is $\mathrm{Al_2O_3}$. The result is a **formula unit**, a ratio of ions, not a molecule.

## Transferring the electron does not pay by itself

It is often said that sodium "wants" to give its electron to chlorine. The numbers say otherwise. Removing the electron from sodium costs $I = 5.14\unit{eV}$, and chlorine returns only $A = 3.61\unit{eV}$. For isolated atoms the transfer costs

$$
I - A = 5.14 - 3.61 = 1.53\unit{eV}.
$$

The gain comes from bringing the ions together. By Coulomb's law, the potential energy of two ions of charge $+z_+e$ and $-z_-e$ at a distance $r$ is

$$
E(r) = -\frac{z_+z_-\,e^2}{4\pi\varepsilon_0\,r},
$$

where $e$ is the elementary charge and $\varepsilon_0$ the vacuum permittivity, and $E = 0$ for ions far apart. It is convenient to know that $e^2/(4\pi\varepsilon_0) = 1440\unit{eV\,pm}$, which for a mole of pairs becomes $1.389\times10^5\unit{kJ\,pm/mol}$.

The attraction of a single $\mathrm{Na^+Cl^-}$ pair repays the $1.53\unit{eV}$ once $r$ is below $1440/1.53 \approx 940\unit{pm}$. In the crystal the nearest ions are much closer, about $102 + 181 = 283\unit{pm}$, the sum of the ionic radii. There the pair energy is $-1440/283 = -5.09\unit{eV}$, more than three times the cost.

At still shorter distances the electron clouds of the ions overlap and a steep repulsion sets in, which stops the collapse. The equilibrium distance is where attraction and repulsion balance.

## Why a crystal and not molecules

The Coulomb force acts equally in all directions and does not saturate: a sodium ion that already has one chloride neighbour still attracts others. So pairs join into larger assemblies. The question is whether the extra attractions outweigh the repulsions between like ions. They can be added up.

Take ions of charge $\pm e$ in a line, alternating, with spacing $r$. A chosen ion has two opposite neighbours at $r$, two like ones at $2r$, two opposite at $3r$, and so on. The energy per ion pair is

$$
E = -\frac{e^2}{4\pi\varepsilon_0 r}\,2\left(1 - \frac12 + \frac13 - \frac14 + \dots\right) = -\frac{e^2}{4\pi\varepsilon_0 r}\,2\ln 2 .
$$

(The sum gives the interaction of one ion with all the others. A pair has two ions, but each interaction is shared by two ions, so the two factors cancel.) Since $2\ln2 = 1.386$, an ion pair in a long chain is bound $39\%$ more strongly than an isolated pair at the same distance.

The same sum over a square sheet gives $1.616$, and over the three-dimensional arrangement of sodium chloride, where each ion has six opposite neighbours, $1.748$. This number, which depends only on the geometry, is called the **Madelung constant** $M$, and

$$
E_\text{Coulomb} = -M\,\frac{z_+z_-\,e^2}{4\pi\varepsilon_0\,r_0}
$$

for a structure with nearest-neighbour distance $r_0$ and equal numbers of cations and anions. Nearest neighbours of opposite sign always win over the more distant like ions, and each added dimension helps.

![Left: a layer of sodium chloride with the ion radii drawn to scale, small cations marked plus and large anions marked minus. Above, each ion faces opposite charges across the dashed line; below, the upper half has moved by one ion and like charges face each other. Right: electrostatic energy released per mole of ion pairs, all at 283 pm, rising from an isolated pair (491) to a chain (681), a sheet (793) and the crystal (858); the factor under each bar multiplies the pair value.](../../../figures/general-chemistry/chemical-bonding/ionic-crystal-energy-and-cleavage.svg)

How the ions are packed depends on their relative sizes and numbers: in caesium chloride, with a larger cation, each ion has eight neighbours instead of six.

## Worked example: the energy of sodium chloride

**From electrostatics.** For one mole of ion pairs at $r_0 = 283\unit{pm}$,

$$
E_\text{Coulomb} = -1.748\times\frac{1.389\times10^5\unit{kJ\,pm/mol}}{283\unit{pm}} = -858\unit{kJ/mol} .
$$

**From measured data.** Build the solid from the elements at $25\unit{^\circ C}$, per mole of $\mathrm{NaCl}$:

- turn solid sodium into gaseous atoms: $+107.5\unit{kJ}$;
- make gaseous chlorine atoms from $\tfrac12\,\mathrm{Cl_2}$: $+121.3\unit{kJ}$;
- ionise sodium: $+495.8\unit{kJ}$;
- add electrons to chlorine: $-348.6\unit{kJ}$.

The gaseous ions therefore lie $376.0\unit{kJ}$ above the elements. The solid lies $411.2\unit{kJ}$ below them (its enthalpy of formation is $-411.2\unit{kJ/mol}$). Assembling the crystal from its gaseous ions must release $376.0 + 411.2 = 787\unit{kJ/mol}$. This is the **lattice energy**.

**Comparison.** The electrostatic value is $9\%$ too large in magnitude, as it should be: the short-range repulsion, left out of the estimate, takes some energy back. That a model of charged spheres comes so close is strong support for it.

## Charge and size set the strength

The formula shows two controls: the product of the charges and the distance. Lithium fluoride and magnesium oxide have the structure of sodium chloride and almost the same spacing ($76 + 133 = 209\unit{pm}$ and $72 + 140 = 212\unit{pm}$), but in the oxide both charges are doubled. The estimate gives $1162$ and $4581\unit{kJ/mol}$, a ratio of nearly four, from charge alone.

## Properties that follow

- **High melting points.** Melting must loosen strong forces that extend through the whole solid. Sodium chloride melts at $801\unit{^\circ C}$; higher charges and shorter distances generally raise the melting point.
- **Brittleness.** A small sideways shift can bring like charges face to face, as in the lower left part of the figure. The halves then repel and the crystal cleaves.
- **Electrical conduction.** In the solid the ions are held in place, and conduction is usually negligible. Once the salt is molten or dissolved, the ions move and carry current.
- **Solubility in water.** Water molecules surround the ions and can repay the lattice energy. Whether they do is a close balance: sodium chloride dissolves well, silver chloride hardly at all.

## Common mistakes and limits

- **Calling $\mathrm{NaCl}$ a molecule** in the solid. Discrete ion pairs do exist in the vapour above the hot salt.
- **Believing the electron transfer is the source of the energy.** The attraction between the ions is.
- **Expecting higher charges without limit.** $\mathrm{Na^{2+}}$ does not form in salts, because the second electron of sodium comes from the core and costs $47.3\unit{eV}$.
- **Taking "ionic" and "covalent" as separate boxes.** The transfer of charge is never complete. A small, highly charged cation pulls on the electron cloud of a large anion and gives the bond some covalent character, as in lithium iodide.
- **Expecting all ionic compounds to be hard to melt.** Large ions of irregular shape pack poorly and interact weakly, and some of their salts are liquid near room temperature.

## Connections

This page uses the ionisation energies, affinities and ionic radii of [periodic trends](../atoms-and-amounts/periodic-trends.md) and the interaction of [electric charges](../../electromagnetism/electrostatics-in-vacuum/electric-charge.md). *Covalent bonding* and *Metallic bonding* describe the other two ways of holding atoms together. *Lattice energy and the Born-Haber cycle* treats the repulsion and the energy cycle in full, and *Electrolytes in solution* follows the ions into water.
