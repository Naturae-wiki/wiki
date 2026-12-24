---
id: inorganic-chemistry/transition-metals-and-organometallics/organometallic-catalysis
title: "Homogeneous catalysis by metal complexes"
summary: "Catalytic cycles for alkene hydrogenation, hydroformylation and olefin metathesis, built from the elementary organometallic steps."
prerequisites: [inorganic-chemistry/transition-metals-and-organometallics/organometallic-reactions, physical-chemistry/chemical-kinetics/catalysis]
tags: [organometallic-chemistry, homogeneous-catalysis, hydrogenation, hydroformylation, olefin-metathesis]
aliases: [catalisi omogenea, idroformilazione, metatesi delle olefine]
references:
  - title: "Electrifying Hydroformylation Catalysts Exposes Voltage-Driven C-C Bond Formation"
    author: "Joy S. Zeng, Emma L. Cosner, Spencer P. Delgado-Kukuczka, Chenyu Jiang, Jason S. Adams, Yuriy Román-Leshkov, Karthish Manthiram"
    url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC11191585/"
    license: "CC-BY-4.0"
    note: "Scale (over 10 million tonnes a year) and usual temperature of hydroformylation, rhodium(I) as the expected state, hydrogenation as a side path."
  - title: "Chemistry 2e, Standard Thermodynamic Properties for Selected Substances"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68865/index.cnxml"
    license: "CC-BY-4.0"
    note: "Enthalpies and Gibbs energies of formation of ethene and ethane at 298.15 K."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Mixed at room temperature, ethene and hydrogen do nothing noticeable. Yet the reaction

$$
\mathrm{C_2H_4(g) + H_2(g) \rightarrow C_2H_6(g)}
$$

has $\Delta_rH^\circ = -84.0-52.4 = -136.4\unit{kJ/mol}$ and $\Delta_rG^\circ = -100.4\unit{kJ/mol}$ at $298.15\unit{K}$. The obstacle is the path, not the energy balance. A dissolved metal complex can provide another path: it opens the hydrogen molecule, holds the two hydrogen atoms next to the alkene, passes them over one at a time, and returns to its starting form.

Catalysis is **homogeneous** when the catalyst and the reactants are in the same phase, usually a solution. Each metal atom is then a well-defined molecule, and changing its ligands changes its activity and selectivity in a way that can be studied step by step. This page follows three cycles, built from the [elementary organometallic steps](organometallic-reactions.md).

## Hydrogenation with Wilkinson's complex

The complex $\mathrm{[RhCl(PPh_3)_3]}$, with rhodium(I), $\mathrm{d^8}$ and 16 valence electrons, hydrogenates many alkenes in solution under mild conditions. In the solution it loses one phosphine and gives the 14-electron species $\mathrm{[RhClL_2]}$, with $\mathrm{L = PPh_3}$, perhaps with a solvent molecule loosely bound. The cycle is:

1. **Oxidative addition.** $\mathrm{[RhClL_2] + H_2 \rightarrow [Rh(H)_2ClL_2]}$. Rhodium passes from $+1$ to $+3$, with 16 electrons.
2. **Binding.** The alkene takes the vacant site: 18 electrons.
3. **Migratory insertion.** One hydride moves to a carbon of the alkene. An alkyl forms: 16 electrons.
4. **Reductive elimination.** The alkyl and the second hydride, cis to each other, join. The alkane leaves and $\mathrm{[RhClL_2]}$ is back, with 14 electrons.

Both hydrogen atoms arrive from the metal, on the face of the double bond that is bound to it, so the overall addition is **syn**. The complex also distinguishes between substrates: crowded alkenes, with three or four substituents, bind weakly to a metal surrounded by large phosphines and react slowly. In a molecule with two different double bonds the less substituted one is reduced first. If chiral phosphines replace $\mathrm{PPh_3}$, the two faces of an alkene are no longer equivalent, and one enantiomer of the product can be favoured.

## Hydroformylation

**Hydroformylation** adds carbon monoxide and hydrogen to an alkene and gives an aldehyde with one more carbon atom:

$$
\mathrm{RCH{=}CH_2 + CO + H_2 \rightarrow RCH_2CH_2CHO}
$$

The linear product is written here; the branched isomer $\mathrm{RCH(CH_3)CHO}$ forms as well. More than 10 million tonnes of aldehydes a year are made in this way, typically at $90$ to $120\,^\circ\mathrm{C}$, as intermediates for detergents and plastics. Cobalt and rhodium carbonyl hydrides are the usual catalysts. The figure shows the cycle for rhodium with phosphine ligands.

![Hydroformylation cycle for the fragment Rh(CO)L2, read clockwise from the top. Steps 1, 3 and 5 bring in alkene, carbon monoxide and hydrogen; steps 2 and 4 are insertions; step 6 releases the linear aldehyde. The valence count alternates between 16 and 18, and rhodium is in state III only after step 5.](../../../figures/inorganic-chemistry/transition-metals-and-organometallics/rhodium-hydroformylation-cycle.svg)

Check the first node. In $\mathrm{[RhH(CO)L_2]}$ rhodium(I) brings 8 electrons, the hydride 2, the carbonyl 2, the two phosphines 4: in all 16. After step 5 rhodium(III) brings 6, two hydrides 4, the acyl 2, the carbonyl 2 and the phosphines 4: in all 18.

**Linear or branched.** The choice is made in step 2. If the hydride goes to the inner carbon, the metal ends on the terminal carbon and the aldehyde is linear. If it goes to the terminal carbon, the product is branched. Bulky ligands disfavour the more crowded branched alkyl. When the two products come from competing irreversible paths, their ratio is

$$
\frac{n_\text{lin}}{n_\text{br}} = e^{\Delta\Delta^\ddagger G/RT}
$$

where $\Delta\Delta^\ddagger G$, in $\mathrm{J/mol}$, is the Gibbs energy of activation of the branched path minus that of the linear one. A ratio of $10$ at $373.15\unit{K}$ needs only $RT\ln10 = 7.1\unit{kJ/mol}$, and a ratio of $20$ needs $9.3\unit{kJ/mol}$. Small changes in a ligand can therefore change the selectivity a great deal.

**Side reactions** are read off the same cycle. If hydrogen meets the alkyl after step 2, before $\mathrm{CO}$, the alkane forms. If the branched alkyl, with the metal on the second carbon, undergoes beta-hydride elimination toward the third, the double bond moves along the chain.

## Why more carbon monoxide can slow the reaction

$\mathrm{CO}$ is a reactant, yet it can inhibit. It also binds to the active 16-electron hydride and gives an 18-electron complex with no free site:

$$
\mathrm{[RhH(CO)_2L_2] \rightleftharpoons [RhH(CO)L_2] + CO}
$$

Let $K_d = [\mathrm{A}][\mathrm{CO}]/[\mathrm{D}]$, in $\mathrm{mol/L}$, be the dissociation constant, with $\mathrm{A}$ the active species and $\mathrm{D}$ the dormant one. Assume that these two contain nearly all the rhodium, $c_\mathrm{Rh} = [\mathrm{A}]+[\mathrm{D}]$, and that the capture of the alkene by $\mathrm{A}$, with constant $k$, limits the rate. Then $[\mathrm{D}] = [\mathrm{A}][\mathrm{CO}]/K_d$, and

$$
c_\mathrm{Rh} = [\mathrm{A}]\left(1+\frac{[\mathrm{CO}]}{K_d}\right)
\quad\Rightarrow\quad
v = k[\mathrm{A}][\text{alkene}] = \frac{k\,K_d\,c_\mathrm{Rh}[\text{alkene}]}{K_d+[\mathrm{CO}]}
$$

**Example.** With illustrative values $K_d = 1.0\times10^{-3}\unit{mol/L}$ and $[\mathrm{CO}] = 0.010\unit{mol/L}$, the active fraction is $1/11 = 9.1\%$. Doubling $[\mathrm{CO}]$ lowers it to $1/21 = 4.8\%$, and the rate falls to $52\%$ of its value. For $[\mathrm{CO}]\gg K_d$ the rate goes as $1/[\mathrm{CO}]$; for $[\mathrm{CO}]\ll K_d$ it would not depend on it. The model fails when $\mathrm{CO}$ is so scarce that step 3 becomes slow, because then more $\mathrm{CO}$ helps. Excess phosphine inhibits for a similar reason, but it also protects the catalyst from decomposition and can improve the selectivity.

## Olefin metathesis

**Olefin metathesis** exchanges the two halves of carbon-carbon double bonds:

$$
\mathrm{2\,RCH{=}CH_2 \rightleftharpoons RCH{=}CHR + CH_2{=}CH_2}
$$

The catalyst is a **metal carbene** (alkylidene), a complex with a double bond $\mathrm{M{=}C}$, commonly of ruthenium, molybdenum or tungsten. Here the essential step is a different one, a cycloaddition:

1. an alkene binds and joins the $\mathrm{M{=}C}$ bond, forming a four-membered ring of one metal and three carbon atoms, a **metallacyclobutane**;
2. the ring opens across the other pair of bonds, releasing a new alkene and leaving a new carbene.

For a terminal alkene, one turn consists of two such exchanges:

$$
\mathrm{M{=}CHR + CH_2{=}CHR \rightarrow M{=}CH_2 + RCH{=}CHR}
$$

$$
\mathrm{M{=}CH_2 + CH_2{=}CHR \rightarrow M{=}CHR + CH_2{=}CH_2}
$$

The sum is the overall equation, and the carbene is recovered.

The bonds broken and formed are of similar kinds, so $\Delta_rH^\circ$ is often close to zero and the mixture tends toward a statistical one. Suppose the halves $\mathrm{CH_2}$ and $\mathrm{CHR}$, equal in number, pair at random. The fractions of $\mathrm{CH_2{=}CH_2}$, $\mathrm{RCH{=}CH_2}$ and $\mathrm{RCH{=}CHR}$ are $\tfrac14$, $\tfrac12$ and $\tfrac14$: only half of the starting alkene is converted, and

$$
K = \frac{\tfrac14\cdot\tfrac14}{\left(\tfrac12\right)^2} = \frac14
$$

To go further, the equilibrium must be displaced. Ethene is a gas and can be removed. In **ring-closing metathesis** a diene gives a ring and ethene, two molecules from one, with a gain in entropy. In **ring-opening metathesis polymerisation** the driving force is the relief of the strain of a cyclic alkene.

## Measuring a catalyst

If $2.0\times10^{-4}\unit{mol}$ of a complex converts $0.80\unit{mol}$ of alkene in $4.0$ hours, the [turnover number](../../physical-chemistry/chemical-kinetics/catalysis.md) is $4000$ and the mean turnover frequency is $4000/(4.0\times3600\unit{s}) = 0.28\unit{s^{-1}}$.

## Common mistakes and limits

- **Calling the compound in the bottle "the catalyst".** Wilkinson's complex enters the cycle only after losing a phosphine. It is a precursor.
- **Taking an isolated complex for an intermediate.** The species that accumulates is often dormant, or the one before the slowest step. A proposed cycle must also agree with the rate law.
- **Expecting a better catalyst to improve equilibrium.** In metathesis it reaches the statistical mixture sooner, and nothing more.
- **Ignoring separation.** A dissolved catalyst is hard to recover from the product, a serious cost with rhodium. Solid catalysts avoid this problem, though their active sites are less uniform.

## Connections

The steps come from [reactions of organometallic complexes](organometallic-reactions.md), and resting states and turnover from [catalysis](../../physical-chemistry/chemical-kinetics/catalysis.md). *Cross-coupling reactions* use a palladium cycle with one more step, transmetalation. *Asymmetric synthesis* develops the use of chiral ligands, and *heterogeneous catalysis* treats solid surfaces.
