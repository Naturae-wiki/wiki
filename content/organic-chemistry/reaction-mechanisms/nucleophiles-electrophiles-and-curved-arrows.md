---
id: organic-chemistry/reaction-mechanisms/nucleophiles-electrophiles-and-curved-arrows
title: "Nucleophiles, electrophiles and curved arrows"
summary: "The language of organic mechanisms, with electron-rich and electron-poor sites and arrows that follow electron pairs."
prerequisites: [organic-chemistry/structure-of-organic-molecules/electronic-effects-in-organic-molecules, physical-chemistry/chemical-kinetics/elementary-reactions-and-mechanisms, general-chemistry/equilibrium-acids-and-bases/lewis-acids-and-bases]
tags: [organic-chemistry, reaction-mechanisms, nucleophile, electrophile, curved-arrows]
aliases: ["Nucleofili ed elettrofili", "Frecce curve nei meccanismi di reazione", "Formalismo delle frecce curve"]
references:
  - title: "Arrow pushing"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Arrow_pushing"
    license: "CC-BY-SA-4.0"
    note: "Start and end of curved arrows, half-headed arrows for single electrons, SN1, SN2 and carbonyl addition, credit to Robinson (paper of 1922)."
  - title: "Chemistry 2e, Aldehydes, Ketones, Carboxylic Acids, and Esters"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68848/index.cnxml"
    license: "CC-BY-4.0"
    note: "Polarity of the carbonyl group and attack of Lewis bases on its carbon, giving an unstable intermediate."
  - title: "Chemistry 2e, Lewis Acids and Bases"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68813/index.cnxml"
    license: "CC-BY-4.0"
    note: "Donors and acceptors of electron pairs, coordinate bond, displacement of one base by another."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Organic chemistry knows thousands of reactions, many with the name of a person. Learning them one by one would be hopeless. Most of them, however, are built from a few elementary events, and in most of these events one thing happens: a pair of electrons moves from a place where electrons are plentiful to a place where they are scarce. This page introduces the vocabulary for the two places, **nucleophile** and **electrophile**, and the notation for the movement, the **curved arrow**.

## Two partners

A **nucleophile** ("nucleus-loving") is a species that forms a new bond by giving both of its electrons. An **electrophile** ("electron-loving") is a species that forms a new bond by accepting both electrons from its partner. These are the [Lewis base and Lewis acid](../../general-chemistry/equilibrium-acids-and-bases/lewis-acids-and-bases.md) seen by an organic chemist, who usually applies the words when the bond formed is to carbon and the question is how *fast* it forms.

**Where to find a nucleophile.** Look for an electron pair that is available:

- a lone pair, on a neutral atom ($\mathrm{H_2O}$, $\mathrm{NH_3}$, amines, alcohols) or on an anion ($\mathrm{OH^-}$, $\mathrm{Br^-}$, $\mathrm{CN^-}$);
- a π bond, as in alkenes and aromatic rings;
- a σ bond between carbon or hydrogen and a less electronegative element, such as C–Mg, C–Li or B–H.

**Where to find an electrophile.** Look for an atom that can receive a pair:

- an atom with an empty orbital: a carbocation $\mathrm{R_3C^+}$, boron in $\mathrm{BF_3}$, a metal ion;
- an atom with a partial positive charge in a polar bond, which can receive the new pair if an old one leaves: the carbon of $\mathrm{C{-}Br}$ or $\mathrm{C{=}O}$, the hydrogen of $\mathrm{H{-}Br}$;
- an atom in a weak, polarisable bond, such as $\mathrm{Br_2}$ near an electron-rich molecule.

The [inductive and resonance effects](../structure-of-organic-molecules/electronic-effects-in-organic-molecules.md) help to find the sites. In propenal, $\mathrm{CH_2{=}CH{-}CHO}$, the form $\mathrm{{}^+CH_2{-}CH{=}CH{-}O^-}$ shows a second electrophilic carbon, at the far end of the double bond, besides that of the carbonyl group.

Many molecules are both. In methanol oxygen is a nucleophile and the OH hydrogen an electrophile. The role depends on the partner.

## The rules of the curved arrow

A curved arrow shows the movement of **one electron pair**. The use goes back to Robert Robinson in the 1920s.

1. **The tail** starts at an electron pair: a lone pair, a π bond or a σ bond. It never starts at a positive charge or at an empty atom.
2. **The head** ends where the pair goes: at an atom, where the pair becomes a lone pair or begins a new bond, or between two atoms, where it becomes a bond.
3. **Second-period atoms never exceed eight electrons.** If an arrow brings a pair to an atom that already has an octet, another arrow must take a pair away.
4. **The total charge is the same** before and after the step.
5. **A chain of arrows points in one direction.** Two arrows never meet head to head or part from the same pair.

The arrows describe electrons. The atoms follow as a consequence, and no arrow is drawn for them. A *half-headed* arrow (fishhook) shows a single electron and is used for radical reactions.

To compute the charges after a step, count. If an atom gives a lone pair to a new bond, its formal charge rises by one, because it now owns one electron of the pair instead of two. If an atom receives a bonding pair as its own lone pair, its charge falls by one. An atom that loses its share of a bond without compensation gains $+1$.

## Four patterns

![Four elementary steps with curved arrows. 1: a lone pair of hydroxide attacks the carbon of bromomethane while the carbon-bromine pair leaves with bromine. 2: hydroxide attacks the carbonyl carbon of ethanal and the pi pair moves on to oxygen, which becomes negative. 3: the pi pair of 2-methylpropene takes the proton of hydrogen bromide, giving a tertiary carbocation and bromide. 4: the carbon-chlorine pair of 2-chloro-2-methylpropane leaves with chlorine, giving the same carbocation and chloride.](../../../figures/organic-chemistry/reaction-mechanisms/four-patterns-of-electron-flow.svg)

A large part of polar organic chemistry combines the steps of the figure.

**1. Nucleophile and σ bond.** Carbon in bromomethane is partly positive but already has eight electrons. Two arrows are needed: the lone pair goes to carbon, and the C–Br pair goes to bromine, the **leaving group**. A good leaving group is one that is stable with the extra pair, in general the conjugate base of a strong acid, such as $\mathrm{Br^-}$ or $\mathrm{I^-}$. Hydroxide is a poor one.

**2. Nucleophile and π bond.** The carbonyl carbon accepts the pair, and the π pair retreats on to oxygen. Nothing leaves, because carbon and oxygen are still joined by the σ bond.

**3. π bond as nucleophile.** The pair of the double bond forms a bond between one of its carbons and hydrogen. The *other* carbon loses its share and becomes positive. Which one becomes positive is decided by the stability of the carbocation. Here the hydrogen goes to the $\mathrm{CH_2}$ end, and the charge stays on the carbon with three alkyl groups, which stabilise it.

**4. Ionisation.** A bond breaks without an external attack, and the more electronegative atom takes both electrons. This happens when the cation is stabilised and the solvent is polar.

A fifth common event, **proton transfer**, is pattern 1 with hydrogen in the place of carbon: a base takes $\mathrm H^+$, and the pair of the old bond stays on the atom that loses it.

## Worked example: hydration of ethanal in base

In water containing hydroxide ions, ethanal is partly converted into its hydrate:

$$
\mathrm{CH_3CHO + H_2O \rightleftharpoons CH_3CH(OH)_2}.
$$

**Step 1, addition.** The carbonyl carbon is the electrophile and hydroxide the nucleophile (pattern 2):

$$
\mathrm{CH_3CHO + OH^- \rightleftharpoons CH_3CH(OH)O^-}.
$$

Count the electrons around the reacting atoms. The carbonyl carbon has four bonds before (counting C=O as two) and four after: its formal charge is $4-4=0$ in both cases. The hydroxide oxygen starts with three lone pairs and one bond, charge $6-6-1=-1$, and ends with two lone pairs and two bonds, charge $6-4-2=0$. The carbonyl oxygen goes from two lone pairs and two bonds, $0$, to three lone pairs and one bond, $6-6-1=-1$. The total is $-1$ on each side.

**Step 2, proton transfer.** The negative oxygen takes a proton from water:

$$
\mathrm{CH_3CH(OH)O^- + H_2O \rightleftharpoons CH_3CH(OH)_2 + OH^-}.
$$

**Sum.** The ion $\mathrm{CH_3CH(OH)O^-}$ is formed and consumed: it is an [intermediate](../../physical-chemistry/chemical-kinetics/elementary-reactions-and-mechanisms.md). Hydroxide is consumed and formed again: it is a catalyst. Adding the two steps and cancelling both gives the overall equation, as it should.

Why does hydroxide react faster than water, which also has lone pairs? Its oxygen carries a full negative charge and holds its pairs less tightly.

## Reading the kinetics

If a curved-arrow drawing represents one elementary step, it predicts a rate law. Pattern 1 needs one particle of each reactant, so $v = k[\mathrm{OH^-}][\mathrm{CH_3Br}]$. Pattern 4 needs only one, so $v = k[\mathrm{R{-}Cl}]$.

**With numbers.** Let a nucleophile Nu, present in large excess at $0.50\unit{mol/L}$, react by pattern 1 with $k = 2.5\times10^{-4}\unit{L\,mol^{-1}\,s^{-1}}$ (a value chosen for illustration). As $[\mathrm{Nu}]$ hardly changes, the electrophile disappears by an apparent first-order law with constant

$$
k' = k[\mathrm{Nu}] = 2.5\times10^{-4}\times0.50 = 1.25\times10^{-4}\unit{s^{-1}},
$$

and a half-life $\ln2/k' = 5.5\times10^3\unit{s}$, about $1.5$ hours. Doubling $[\mathrm{Nu}]$ would halve it. For a reaction that starts with a slow pattern 4 step, changing $[\mathrm{Nu}]$ would leave it practically unchanged. An experiment can thus reject a mechanism drawn on paper.

## What makes a nucleophile fast

A nucleophile is ranked by the rate of its reaction with a reference electrophile. Some trends hold widely.

- **Charge.** An anion is more nucleophilic than its conjugate acid: $\mathrm{OH^-}$ more than $\mathrm{H_2O}$.
- **Electronegativity.** Within a period, atoms that hold their pair less tightly react faster: $\mathrm{NH_3}$ more than $\mathrm{H_2O}$.
- **Size.** Down a group, larger and more polarisable atoms are usually faster in water and alcohols: $\mathrm{I^-}$ more than $\mathrm{Cl^-}$. There small anions are held in a tight shell of hydrogen bonds. In solvents that cannot donate hydrogen bonds the order can be reversed.
- **Bulk.** Large groups around the donor atom hinder the approach to carbon more than the approach to a small, exposed proton.

**Nucleophilicity is not basicity.** Basicity is an *equilibrium* property, measured toward the proton. Nucleophilicity is a *rate*, usually toward carbon. They often run parallel, but iodide is a very weak base and a good nucleophile.

## Checks and common mistakes

Three questions detect most wrong mechanisms. Does each arrow start from a pair? Does any carbon end with five bonds? Is the total charge conserved?

- **Drawing the arrow from $\mathrm{H^+}$ to the base.** The proton has no electrons to give. The arrow goes from the base to the proton.
- **Attacking an atom with an octet and moving nothing else.** This gives pentavalent carbon.
- **Choosing the site by formal charge.** In $\mathrm{NH_4^+}$ nitrogen has a formal $+1$ but cannot accept a pair: it has a full octet and no pair that can leave it conveniently. The electrophilic sites are the hydrogens.
- **Mixing the conditions.** In strong acid no step should produce a strong base such as $\mathrm{OH^-}$ or $\mathrm{RO^-}$, and in strong base no step should produce a strong acid.
- **Confusing arrows.** $\rightarrow$ is a reaction, $\rightleftharpoons$ an equilibrium, $\leftrightarrow$ resonance. The curved arrow belongs to electrons.

A drawing that follows all the rules is possible, not proven. The notation is a method of accounting for electrons, and does not show energies, speeds or the timing of the movements inside a step. Nor does it cover everything: radical reactions need single electrons, and in some reactions electrons move round a ring with no clear donor and acceptor.

## Connections

The page gives a dynamic form to [Lewis acids and bases](../../general-chemistry/equilibrium-acids-and-bases/lewis-acids-and-bases.md) and uses [elementary steps](../../physical-chemistry/chemical-kinetics/elementary-reactions-and-mechanisms.md) to connect drawings with rates. *Carbocations, carbanions and radicals* describes the intermediates. Pattern 1 becomes the *SN2 reaction*, pattern 4 opens the *SN1 reaction*, pattern 3 begins *electrophilic addition to alkenes*, and pattern 2 is the core of the chemistry of the *carbonyl group*.
