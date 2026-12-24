---
id: organic-chemistry/reaction-mechanisms/carbocations-carbanions-and-radicals
title: "Carbocations, carbanions and radicals"
summary: "The short-lived carbon intermediates of organic reactions, their structures and stabilities, and the Hammond postulate."
prerequisites: [organic-chemistry/reaction-mechanisms/nucleophiles-electrophiles-and-curved-arrows, physical-chemistry/chemical-kinetics/transition-state-theory]
tags: [organic-chemistry, reactive-intermediates, carbocation, carbanion, radical, hammond-postulate]
aliases: ["Intermedi di reazione organici", "Carbocationi, carbanioni e radicali", "Postulato di Hammond"]
references:
  - title: "Carbocation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Carbocation"
    license: "CC-BY-SA-4.0"
    note: "Six valence electrons, planar shape with an empty p orbital, hyperconjugation, 1,2 shifts, NMR observation of the tert-butyl cation (Olah, 1962)."
  - title: "Bond dissociation energy"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Bond_dissociation_energy"
    license: "CC-BY-SA-4.0"
    note: "C–H dissociation energies at 298 K: methyl 439, ethyl 423, isopropyl 414, tert-butyl 404, benzyl 377, allyl 372, vinyl 464, phenyl 473 kJ/mol."
  - title: "SN1 reaction"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/SN1_reaction"
    license: "CC-BY-SA-4.0"
    note: "Alkyl groups stabilise the cation by induction and hyperconjugation; the Hammond postulate links this to faster ionisation."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Many organic reactions do not go from reactants to products in one jump. On the way they pass through species in which a carbon atom has only three bonds. These species are usually too reactive to be bottled, and often live for a tiny fraction of a second, yet they decide which product forms and how fast. There are three main kinds, which differ in the number of electrons left on carbon: the **carbocation**, the **radical** and the **carbanion**.

This page describes their shapes, explains what makes one more stable than another, and then answers a less obvious question: why should the stability of something formed *during* a reaction have any influence on its speed? The answer is the **Hammond postulate**.

## Three ways to break a bond

Take a carbon bonded to another atom X by one electron pair. When the bond breaks, the pair can go to X, be divided, or stay on carbon:

$$
\mathrm{R_3C{-}X \rightarrow R_3C^+ + X^-},\qquad
\mathrm{R_3C{-}X \rightarrow R_3C^\bullet + X^\bullet},\qquad
\mathrm{R_3C{-}X \rightarrow R_3C^- + X^+}.
$$

The first and third are **heterolytic** cleavages, drawn with a [curved arrow](nucleophiles-electrophiles-and-curved-arrows.md); the second is **homolytic**, drawn with two fishhooks. In a real carbanion formation $\mathrm{X^+}$ is usually a proton, and a base accepts it.

Count the valence electrons of carbon. Three bonds contribute six. The carbocation has nothing more: 6 electrons, formal charge $4-3=+1$. The radical has one extra electron: 7 electrons, charge $4-3-1=0$. The carbanion has a lone pair: 8 electrons, charge $4-3-2=-1$.

The consequences for reactivity follow. A carbocation is short of a pair and is a strong electrophile. A carbanion holds a pair on an atom that attracts it only moderately, so it is a nucleophile and a base. A radical is neutral, but its single electron seeks a partner.

## Shapes

![Top: a methyl cation is flat with an empty p orbital, a methyl radical is flat with one electron in the p orbital, a methyl carbanion is a pyramid with a lone pair in an orbital like sp3. Bottom: energy along a single step modelled by two crossing parabolas. When the product is 60 kJ/mol above the reactant the crossing lies at x = 0.625, late; when they are level it lies at 0.5; when the product is 60 kJ/mol below, at 0.375, early.](../../../figures/organic-chemistry/reaction-mechanisms/carbon-intermediates-and-hammond-postulate.svg)

A **carbocation** has three electron pairs around the central carbon. They stay farthest apart in a plane, at about $120^\circ$, and an empty $p$ orbital stands perpendicular to that plane. In hybridisation language the carbon is $sp^2$. A reagent can therefore approach from either face.

A simple alkyl **carbanion** has four pairs, one of them a lone pair, and is a pyramid, like the isoelectronic ammonia molecule. The pyramid usually inverts rapidly. If the charge is conjugated with a π system, as in the anion next to a carbonyl group, the carbon becomes flat, because the lone pair must lie in a $p$ orbital to overlap.

A **radical** lies between the two. The methyl radical is flat; alkyl radicals such as *tert*-butyl are slightly pyramidal, but invert with so little effort that on average they behave as if they were flat.

## What stabilises them

"Stable" needs a comparison. Here it means: *with less energy needed to make it from a similar precursor*. None of the simple alkyl species is stable in the everyday sense.

**Radicals** can be compared through the energy of homolysis of a C–H bond, $\mathrm{R{-}H \rightarrow R^\bullet + H^\bullet}$. The hydrogen atom is common to all cases, so a smaller value points to an easier radical.

| Radical | Type | C–H dissociation energy at $298\unit{K}$ ($\mathrm{kJ/mol}$) |
|---|---|---|
| phenyl | on a ring $sp^2$ carbon | 473 |
| vinyl | on an alkene $sp^2$ carbon | 464 |
| methyl | – | 439 |
| ethyl | primary | 423 |
| isopropyl | secondary | 414 |
| *tert*-butyl | tertiary | 404 |
| benzyl | next to a benzene ring | 377 |
| allyl | next to a C=C bond | 372 |

Each alkyl group on the radical carbon lowers the value: the first by 16, the second by 9 and the third by 10. Conjugation is worth much more, since in the allyl radical the odd electron is shared between two carbons.

**Carbocations** follow the same order, methyl < primary < secondary < tertiary, with larger steps. The two causes are those of [electronic effects](../structure-of-organic-molecules/electronic-effects-in-organic-molecules.md):

- *Hyperconjugation.* A C–H or C–C σ bond on the neighbouring carbon, if parallel to the empty $p$ orbital, shares its pair with it. The methyl cation has no neighbouring carbon and none of this help; *tert*-butyl has nine C–H bonds in suitable positions, some of which are aligned at any moment.
- *Resonance.* An allyl or benzyl cation spreads the charge by π overlap. A neighbouring oxygen or nitrogen with a lone pair is still more effective: $\mathrm{CH_3O{-}CH_2^+ \leftrightarrow CH_3O^+{=}CH_2}$, where in the second form every heavy atom has an octet.

The steps are larger than for radicals because a cation lacks a whole pair and carries a charge. For a radical, the donated σ pair must share the region with an electron that is already there. In solution, the solvent also stabilises cations, small ones more than large ones, and this reduces the differences measured in the gas phase. Phenyl and vinyl cations are poor: the empty orbital lies in the plane of the molecule, out of reach of its π electrons.

**Carbanions** go the other way. The charge is relieved by electron-withdrawing groups and by conjugation with acceptors, not by donors. Their order is read from the $\mathrm pK_\mathrm a$ of the C–H acid. In dimethyl sulfoxide methane has about $56$ and toluene about $43$; next to carbonyl groups the values fall much further. In solution simple alkyl groups tend to destabilise a carbanion, so tertiary alkyl anions are the least favoured. The $s$ character of the orbital matters too: alkynes, whose anion keeps its pair in an $sp$ orbital close to the nucleus, are far more acidic than alkanes.

## Fates of an intermediate

An intermediate sits in a shallow valley of the energy profile and leaves by the easiest exit. A carbocation can:

1. **capture a nucleophile**, forming a new bond;
2. **lose a proton** from a neighbouring carbon, forming an alkene;
3. **rearrange**: a hydrogen or alkyl group on the next carbon moves over *with its bonding pair* (a **1,2 shift**), and the charge moves to the carbon it left.

A rearrangement that turns a secondary cation into a tertiary one is downhill and can be faster than capture. For example, $\mathrm{(CH_3)_2CH{-}{}^+CHCH_3}$ becomes $\mathrm{(CH_3)_2{}^+C{-}CH_2CH_3}$ by a hydride shift. Carbanions and alkyl radicals do not normally undergo such shifts of hydrogen or alkyl groups. Radicals typically abstract an atom, add to a π bond, or combine with one another.

## The Hammond postulate

[Transition state theory](../../physical-chemistry/chemical-kinetics/transition-state-theory.md) says that the rate depends on the energy of the transition state, not of the intermediate. The bridge between them was proposed by George Hammond: *if two consecutive states along a reaction path, such as a transition state and an unstable intermediate, have nearly the same energy, only a small reorganisation of the structure separates them.* So:

- in a strongly **endothermic** step the transition state resembles the *products* (a **late** transition state);
- in a strongly **exothermic** step it resembles the *reactants* (an **early** one).

**A model that shows why.** Let $x$ run from 0 (reactant) to 1 (product). Describe the reactant valley by $E = Lx^2$ and the product valley by $E = L(1-x)^2+\Delta E$, where $L$ is a stiffness in $\mathrm{kJ/mol}$ and $\Delta E$ the energy of the step. Take the crossing as the transition state:

$$
Lx^2 = L(1-2x+x^2)+\Delta E \;\Rightarrow\; x^\ddagger = \frac12+\frac{\Delta E}{2L},\qquad
E^\ddagger = L\,(x^\ddagger)^2 .
$$

If $\Delta E>0$ then $x^\ddagger>\tfrac12$: late. If $\Delta E<0$, early. This is the lower panel of the figure, with $L = 240\unit{kJ/mol}$. Now ask how the barrier responds when the product changes in energy:

$$
\frac{\dd E^\ddagger}{\dd(\Delta E)} = 2L\,x^\ddagger\cdot\frac{1}{2L} = x^\ddagger .
$$

The position of the transition state is also the *fraction* of the product's stabilisation that is felt in the barrier. This is what makes intermediates useful for predicting rates.

*Checks.* At $\Delta E = 0$, $x^\ddagger=\tfrac12$ and $E^\ddagger = L/4 = 60\unit{kJ/mol}$. For $\Delta E = +60$ the barrier is $240\times0.625^2 = 93.75$, and the reverse barrier $93.75-60 = 33.75$ is exactly the one found for $\Delta E=-60$, as it must be for a path walked backwards. The formula holds for $|\Delta E|<L$, where the crossing stays between the two valleys.

## Worked example: how much selectivity?

A reagent can remove a hydrogen from a secondary or a tertiary carbon. The radicals differ by $414-404 = 10\unit{kJ/mol}$. Compare two reagents at $298\unit{K}$, $RT = 2.479\unit{kJ/mol}$, assuming that only the energies differ and that $x^\ddagger$ is the same for both positions.

- **Early transition state**, $x^\ddagger=0.2$: the barriers differ by $0.2\times10 = 2\unit{kJ/mol}$. The rate ratio per hydrogen is $e^{2/2.479} = 2.2$.
- **Late transition state**, $x^\ddagger=0.8$: they differ by $8\unit{kJ/mol}$, and the ratio is $e^{8/2.479} = 25$.

The same two radicals give weak selectivity in one case and strong in the other. A very reactive reagent, whose step is strongly exothermic, is usually also an unselective one. The formation of a carbocation from a neutral molecule is strongly endothermic, so its transition state is late and already resembles the cation. For this reason a more stable carbocation is, as a rule, formed faster.

## Common mistakes and limits

- **Confusing intermediate and transition state.** The intermediate is a minimum with full bonds and can sometimes be observed: in 1962 George Olah recorded the NMR spectrum of the *tert*-butyl cation in a very weakly nucleophilic, acidic medium. A transition state is a maximum along the path.
- **Using one order for all three.** Alkyl groups help cations and radicals, not carbanions in solution.
- **Reading the table as pure radical stability.** The C–H energy depends on both sides of the reaction, on $\mathrm{R{-}H}$ as well as on $\mathrm R^\bullet$.
- **Applying the postulate to an overall reaction.** It concerns one elementary step. Nor is it a law: when steric effects or a solvent change the transition state and the product differently, the more stable product may form more slowly.
- **Drawing primary alkyl cations freely.** In solution they are so unfavourable that reactions usually find another way, for example a concerted step.
- **Thinking that the charge sits entirely on carbon.** The $+1$ is a formal charge; part of the real charge is spread over the neighbouring hydrogens.

## Connections

The page uses the [curved arrows](nucleophiles-electrophiles-and-curved-arrows.md) and the [transition state](../../physical-chemistry/chemical-kinetics/transition-state-theory.md) to connect structure with speed. Carbocations are the centre of the *SN1 reaction*, of *electrophilic addition to alkenes* and of *electrophilic aromatic substitution*. Radicals carry the chain in the *radical halogenation of alkanes*, where the selectivity of the worked example becomes a measured fact. Carbanions return, stabilised by a carbonyl group, as *enolates*.
