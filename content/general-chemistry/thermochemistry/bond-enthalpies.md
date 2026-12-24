---
id: general-chemistry/thermochemistry/bond-enthalpies
title: "Bond enthalpies"
summary: "The energy needed to break a bond in a gas-phase molecule, its relation to bond length and order, and estimates of reaction enthalpies from average values."
prerequisites: [general-chemistry/thermochemistry/hess-law-and-enthalpies-of-formation, general-chemistry/chemical-bonding/covalent-bonding-and-lewis-structures]
tags: [thermochemistry, bond-enthalpy, bond-order, bond-length, atomisation]
aliases: ["entalpia di legame", "energia di legame", "energia di dissociazione di legame"]
references:
  - title: "Chemistry 2e, Strengths of Ionic and Covalent Bonds"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68741/index.cnxml"
    license: "CC-BY-4.0"
    note: "Definition of bond energy, first and average C-H values in methane, average bond energies and lengths, the broken minus formed rule."
  - title: "Chemistry 2e, Standard Thermodynamic Properties for Selected Substances"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68865/index.cnxml"
    license: "CC-BY-4.0"
    note: "Formation enthalpies of gaseous atoms and molecules, used for the atomisation enthalpies and to test the estimates."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A chemical reaction breaks some bonds and makes others. If each bond had a price, the enthalpy of a reaction could be read from the structures alone: pay for the bonds broken, collect for the bonds formed. Bond enthalpies are these prices. The idea explains at a glance why a reaction is exothermic, and gives a quick estimate when no table of formation enthalpies helps.

The prices are not quite fixed, though. A carbon-hydrogen bond in methane does not cost the same as one in ethanol, because each bond feels the rest of its molecule. So there are two different quantities under similar names: the exact cost of breaking *one particular* bond, and an *average* cost for a type of bond. Keeping them apart is the main point of this page.

## Bond dissociation enthalpy: one definite bond

The **bond dissociation enthalpy** $D(\mathrm{X{-}Y})$ is the standard enthalpy of the reaction in which one bond of a gaseous molecule is broken, one electron of the pair going to each fragment, with the products also gaseous:

$$
\mathrm{X{-}Y(g) \rightarrow X(g) + Y(g)} \qquad D(\mathrm{X{-}Y}) = \Delta_\mathrm{r}H^\circ > 0
$$

It is expressed in $\mathrm{kJ/mol}$ and tabulated at $298.15\unit{K}$. For diatomic molecules it is an unambiguous property. From [formation enthalpies](hess-law-and-enthalpies-of-formation.md), with $+217.97\unit{kJ/mol}$ for a gaseous hydrogen atom,

$$
D(\mathrm{H{-}H}) = 2\times 217.97 - 0 = 435.9\unit{kJ/mol}
$$

In spectroscopy one meets a slightly different *dissociation energy*, referred to $0\unit{K}$ instead of $298\unit{K}$. For most bonds the two differ by a few $\mathrm{kJ/mol}$, so they should not be mixed in accurate work.

## Average bond enthalpies: what a table lists

Methane has four equivalent bonds, but they do not cost the same when broken in sequence. The first requires $439\unit{kJ/mol}$ and leaves $\mathrm{CH_3}$, a different species with its own shape and its own bond strengths. The *total* for all four is well defined. Going from the molecule to its atoms,

$$
\mathrm{CH_4(g) \rightarrow C(g) + 4\,H(g)} \qquad \Delta_\mathrm{at}H^\circ = 716.68 + 4(217.97) - (-74.6) = 1663.2\unit{kJ/mol}
$$

This is the **atomisation enthalpy**. Divided by four, it gives the average bond enthalpy in methane, $415.8\unit{kJ/mol}$, some $23\unit{kJ/mol}$ below the cost of the first bond.

Tables go one step further and average over many molecules. Typical values, all in $\mathrm{kJ/mol}$, are:

| Bond | $D$ | Bond | $D$ | Bond | $D$ |
|---|---|---|---|---|---|
| $\mathrm{H{-}H}$ | $436$ | $\mathrm{C{-}C}$ | $345$ | $\mathrm{N{-}N}$ | $160$ |
| $\mathrm{C{-}H}$ | $415$ | $\mathrm{C{=}C}$ | $611$ | $\mathrm{N{\equiv}N}$ | $946$ |
| $\mathrm{O{-}H}$ | $464$ | $\mathrm{C{\equiv}C}$ | $837$ | $\mathrm{O{=}O}$ | $498$ |
| $\mathrm{C{-}O}$ | $350$ | $\mathrm{C{=}O}$ | $741$ | $\mathrm{F{-}F}$ | $160$ |

Values for $\mathrm{H_2}$, $\mathrm{N_2}$, $\mathrm{O_2}$ and $\mathrm{F_2}$ belong to single molecules. The others are compromises, and different books give figures that differ by several $\mathrm{kJ/mol}$.

## Bond order and bond length

For the same two atoms, a higher bond order means more electron density between the nuclei, stronger attraction, and a bond that is shorter and harder to break. From single to triple, a carbon-carbon bond shrinks from $154$ to $134$ to $120\unit{pm}$ while its enthalpy rises from $345$ to $611$ to $837\unit{kJ/mol}$. The left panel of the figure shows the trend for two pairs of atoms.

![Left: average bond enthalpy against bond length for carbon-carbon bonds (circles, solid line) and carbon-oxygen bonds (squares, dashed line); in both families shorter bonds of higher order are stronger. Right: hydrogenation of ethyne through free gaseous atoms, computed from average bond enthalpies: 2539 kJ/mol to break all bonds, 2835 kJ/mol released on forming those of ethane, net minus 296 kJ/mol.](../../../figures/general-chemistry/thermochemistry/bond-enthalpy-trends-and-cycle.svg)

The enthalpy is not proportional to the order. A double carbon-carbon bond is worth less than two single ones ($611 < 690$), because the second pair, in a pi bond, overlaps less well. This is why adding a molecule across a double bond is often exothermic. Nitrogen goes the other way: its triple bond ($946$) is far stronger than three single ones ($480$), which helps to explain why $\mathrm{N_2}$ is so common a product of reactions of nitrogen compounds.

Nor does "shorter is stronger" hold between different elements. The bond in $\mathrm{F_2}$ is shorter than that in $\mathrm{Cl_2}$, yet it is weaker ($160$ against $243\unit{kJ/mol}$). The usual explanation is the repulsion between lone pairs on the two small fluorine atoms, which are forced close together.

## Estimating a reaction enthalpy

Use Hess's law with free gaseous atoms as the intermediate state. For a reaction among gases:

1. Break every bond of the reactants. The cost is the sum of their bond enthalpies.
2. Form every bond of the products from the same atoms. This releases the sum of theirs.

The atoms cancel because the equation is balanced, so

$$
\Delta_\mathrm{r}H^\circ \approx \sum_\text{broken} D - \sum_\text{formed} D
$$

The order is *reactants minus products*, opposite to the rule for formation enthalpies: a bond enthalpy measures how far a molecule lies *below* its atoms, and a formation enthalpy how far a compound lies *above* its elements. Bonds present on both sides with the same table value cancel and may be left out. The sign $\approx$ is there only because the $D$ are averages; with the true atomisation enthalpies of each molecule the relation is exact.

**Example: hydrogenation of ethyne.** In $\mathrm{HC{\equiv}CH(g) + 2\,H_2(g) \rightarrow H_3C{-}CH_3(g)}$, one $\mathrm{C{\equiv}C}$ and two $\mathrm{H{-}H}$ bonds are broken, and one $\mathrm{C{-}C}$ and four $\mathrm{C{-}H}$ are formed:

$$
\Delta_\mathrm{r}H^\circ \approx (837 + 2\times436) - (345 + 4\times415) = 1709 - 2005 = -296\unit{kJ/mol}
$$

Formation enthalpies give $-84.0 - 227.4 = -311.4\unit{kJ/mol}$. The estimate is off by $15\unit{kJ/mol}$, about $5\,\%$: good enough to know the sign and the size.

**Example: burning propane, and why the estimate fails.** For $\mathrm{C_3H_8(g) + 5\,O_2(g) \rightarrow 3\,CO_2(g) + 4\,H_2O(g)}$, break two $\mathrm{C{-}C}$, eight $\mathrm{C{-}H}$ and five $\mathrm{O{=}O}$ bonds ($6500\unit{kJ/mol}$), and form six $\mathrm{C{=}O}$ and eight $\mathrm{O{-}H}$ bonds ($8158\unit{kJ/mol}$):

$$
\Delta_\mathrm{r}H^\circ \approx 6500 - 8158 = -1658\unit{kJ/mol}
$$

The value from formation enthalpies is $-2044\unit{kJ/mol}$, so the estimate misses by almost $400$. The culprit is the $\mathrm{C{=}O}$ entry, an average suited to compounds such as aldehydes and ketones. Carbon dioxide is special, since its electrons are delocalised over the whole molecule. Its own average follows from its atomisation:

$$
D(\mathrm{C{=}O\ in\ CO_2}) = \tfrac12\,[\,716.68 + 2(249.17) - (-393.51)\,] = 804\unit{kJ/mol}
$$

With $804$ in place of $741$ the estimate becomes $-2036\unit{kJ/mol}$, within $0.4\,\%$ of the correct value. Small errors per bond add up when many bonds of one kind are formed.

## Checks and limits

**A diatomic case.** If only diatomic molecules take part, the $D$ are exact and so is the result. For $\mathrm{H_2 + Cl_2 \rightarrow 2\,HCl}$ the rounded values give $436 + 243 - 2\times432 = -185\unit{kJ/mol}$, against $2\times(-92.3) = -184.6\unit{kJ/mol}$ from formation enthalpies.

**Gases only.** Bond enthalpies ignore forces between molecules. If a substance is liquid or solid, its enthalpy of vaporisation or sublimation must be included: $44\unit{kJ}$ for each mole of water at $298\unit{K}$.

**Strain and delocalisation.** Average values assume an ordinary bond. They fail for small strained rings, for benzene, and for ions with several resonance forms. The failure is itself useful: the gap between estimate and measurement tells how much a molecule is stabilised or strained relative to the simple picture.

## Common mistakes

- **"Energy is stored in bonds and released when they break."** Breaking a bond always costs energy. A combustion is exothermic because the bonds formed are, in total, stronger than those broken.
- **Counting molecules instead of bonds.** One mole of water has two moles of $\mathrm{O{-}H}$ bonds, and four moles of water have eight.
- **Forgetting the Lewis structure.** One must know that $\mathrm{N_2}$ has a triple bond before looking up a value; the [Lewis structure](../chemical-bonding/covalent-bonding-and-lewis-structures.md) comes first.
- **Trusting the last digit.** With averages, a result within about $10\unit{kJ/mol}$ of zero does not even fix the sign.
- **Reading strength as lack of reactivity.** The energy of the weakest bond influences how easily a reaction starts, but the rate depends on the whole path, not on $D$ alone.

## Connections

This page uses Hess's law with atoms as the reference in place of elements. Bond orders are derived more deeply in *molecular orbitals of diatomic molecules*. The strength of a bond to hydrogen is one of the factors in *acid strength and molecular structure*, and the ease of splitting a bond into two radicals controls *radical* reactions. For ionic solids there are no separate molecules to take apart, and the *lattice energy* takes the place of the bond enthalpy.
