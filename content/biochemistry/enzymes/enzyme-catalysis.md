---
id: biochemistry/enzymes/enzyme-catalysis
title: "Enzyme catalysis"
summary: "How active sites lower activation energies by binding the transition state, by proximity, and by acid-base and covalent catalysis."
prerequisites: [physical-chemistry/chemical-kinetics/catalysis, biochemistry/biomolecules/protein-tertiary-and-quaternary-structure]
tags: [enzymes, catalysis, active-site, transition-state, serine-proteases]
aliases: [catalisi enzimatica, sito attivo]
references:
  - title: "Chemistry 2e, Catalysis"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68795/index.cnxml"
    license: "CC-BY-4.0"
    note: "Active site, enzyme-substrate complex as an intermediate, lock-and-key and induced-fit models, specificity of enzymes."
  - title: "An investigation into the applicability of the semiempirical method PM7 for modeling the catalytic mechanism in the enzyme chymotrypsin"
    author: "James J. P. Stewart"
    url: "https://doi.org/10.1007/s00894-017-3326-8"
    license: "CC-BY-4.0"
    note: "Catalytic triad of chymotrypsin, tetrahedral intermediates, water attack, hydrogen bonds of the oxyanion hole, passive role of the aspartate."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Most reactions of a living cell would take hours, years or far longer at the temperature and pH of the cell. Enzymes, most of them proteins, bring them to the time scale of life. They obey the rules of every [catalyst](../../physical-chemistry/chemical-kinetics/catalysis.md): they open another path, they come back unchanged at the end of a cycle, and they leave the equilibrium where it was. What needs explaining is how a folded chain of amino acids can do this so well.

The short answer is that an enzyme is a mould, but not a mould of its substrate. It fits best the strained, short-lived arrangement of atoms halfway between substrate and product. A site that grips this arrangement tightly makes it less costly to reach.

## The active site

The reactant of an enzymatic reaction is called the **substrate**, $\mathrm{S}$. It binds in the **active site**, usually a cleft that takes up a small part of the protein, and forms the **enzyme-substrate complex** $\mathrm{ES}$:

$$
\mathrm{E + S \rightleftharpoons ES \rightarrow E + P}
$$

The side chains that line the site are often far apart in the amino acid sequence; the [tertiary structure](../biomolecules/protein-tertiary-and-quaternary-structure.md) brings them together. This is why an enzyme that unfolds loses its activity although no covalent bond of the chain has been broken.

Binding uses hydrogen bonds, charges, dispersion forces and the release of water from non-polar surfaces. In the older **lock-and-key** picture the site has the shape of the substrate from the start. In the **induced fit** picture the protein changes shape as the substrate binds, closing around it and bringing the reactive groups into place. Both explain why an enzyme acts on few substrates; neither, alone, explains why the reaction is fast.

## Binding the transition state

Compare two routes from the same starting point. Without enzyme, $\mathrm{S}$ reaches its transition state $\mathrm{S^\ddagger}$ with rate constant $k_0$. In the active site, $\mathrm{ES}$ reaches $\mathrm{ES^\ddagger}$ with rate constant $k_\text{cat}$. Both are first order, in $\mathrm{s^{-1}}$. Let $K_S$ be the dissociation constant of $\mathrm{ES}$ and $K_\text{TS}$ that of $\mathrm{ES^\ddagger}$ into $\mathrm{E}$ and $\mathrm{S^\ddagger}$, both dimensionless (concentrations divided by $c^\circ = 1\unit{mol/L}$).

Going from $\mathrm{E + S}$ to $\mathrm{ES^\ddagger}$ costs the same standard Gibbs energy whether the substrate binds first and is activated later, or the reverse, because Gibbs energy is a state function:

$$
RT\ln K_S + \Delta^\ddagger G^\circ_\text{cat} = \Delta^\ddagger G^\circ_0 + RT\ln K_\text{TS}
$$

By transition state theory, with the transmission coefficients set to one, $\Delta^\ddagger G^\circ_0 - \Delta^\ddagger G^\circ_\text{cat} = RT\ln(k_\text{cat}/k_0)$. Substituting,

$$
\frac{k_\text{cat}}{k_0} = \frac{K_S}{K_\text{TS}}
$$

The enzyme speeds up the reaction by exactly the factor by which it binds the transition state more tightly than the substrate. If it bound both equally well, $\mathrm{ES}$ would be stabilised as much as $\mathrm{ES^\ddagger}$, and the bound substrate would react no faster than the free one.

**Example.** Take illustrative values at $298.15\unit{K}$: $k_0 = 1.0\times10^{-7}\unit{s^{-1}}$ (a half-life of $80$ days), $k_\text{cat} = 100\unit{s^{-1}}$ (a half-life of $7\unit{ms}$ for the complex) and $K_S = 1.0\times10^{-4}$. The acceleration is $10^9$, so $K_\text{TS} = 10^{-13}$. The Eyring equation gives barriers of $113.0$ and $61.6\unit{kJ/mol}$, a difference of $51.4\unit{kJ/mol}$. As a check, $RT\ln10 = 5.71\unit{kJ/mol}$, and nine powers of ten make $9\times5.71 = 51.4\unit{kJ/mol}$. A few well-placed hydrogen bonds and charges can supply an energy of this size.

![Standard Gibbs energy levels computed from the example. Dashed: without enzyme. Solid: with enzyme. Left: the transition state is bound much more tightly than the substrate, and the bound substrate must climb only 62 kJ/mol. Right: both are bound equally, and the climb from ES is still 113 kJ/mol, as without enzyme.](../../../figures/biochemistry/enzymes/transition-state-binding-energy-profile.svg)

The argument has a practical consequence. A stable molecule that resembles the transition state in shape and charge, a **transition-state analogue**, should bind far more tightly than the substrate and block the enzyme. Many strong inhibitors work in this way.

The equation says how much stabilisation is needed, not how the site provides it. The next sections describe the main contributions, which usually act together.

## Proximity and orientation

Two molecules that react in solution must first meet, and in the right orientation. In doing so they lose freedom of translation and rotation, and the entropy lost is part of the barrier. An enzyme with two substrates holds them side by side. The entropy is still lost, but it is lost on binding, and paid for by the favourable contacts with the site.

The gain is often expressed by an **effective concentration**. If the reaction between groups held together has the first-order constant $k_\text{intra}$, in $\mathrm{s^{-1}}$, and the same reaction between free molecules the constant $k_\text{inter}$, in $\mathrm{L\,mol^{-1}\,s^{-1}}$, the ratio $k_\text{intra}/k_\text{inter}$ is in $\mathrm{mol/L}$. It is the concentration of one partner that would make the free reaction equally fast. With $k_\text{intra} = 2\unit{s^{-1}}$ and $k_\text{inter} = 0.004\unit{L\,mol^{-1}\,s^{-1}}$ it is $500\unit{mol/L}$, well above the $55\unit{mol/L}$ of pure water. No solution can be so concentrated: the number measures the advantage of being held in place.

## Acid-base catalysis

Many reactions create a charge that is unstable in water unless a proton moves at the right moment. At pH 7 the concentrations of $\mathrm{H_3O^+}$ and $\mathrm{OH^-}$ are only about $10^{-7}\unit{mol/L}$. An active site instead carries its own acids and bases, a few hundred picometres from the bond that reacts: the side chains of aspartate, glutamate, histidine, cysteine, tyrosine and lysine. They donate or accept the proton during the slow step, so this is **general** acid-base catalysis.

A good base must be present in its deprotonated form. For a group whose acid form has constant $K_\text{a}$ the deprotonated fraction is $1/(1+10^{\mathrm{p}K_\text{a}-\mathrm{pH}})$. If a histidine has $\mathrm{p}K_\text{a} = 6.5$, the fraction at pH 7 is $0.76$: both forms are abundant, so the same residue can take up a proton in one step and give it back in the next. This is one reason why histidine is so common in active sites. The surroundings can also shift the $\mathrm{p}K_\text{a}$ of a side chain by several units. Because the reactive groups must be in the correct forms, the rate of many enzymes passes through a maximum as pH changes.

## Covalent catalysis: the serine proteases

In **covalent catalysis** a nucleophile of the enzyme forms a temporary bond with the substrate. One difficult step is replaced by two easier ones. The hydrolysis of a peptide bond by chymotrypsin shows this together with the other effects. Three residues work together, the **catalytic triad**: a serine, a histidine and an aspartate.

1. **Binding.** The peptide lies in the site, with a large non-polar side chain in a pocket. The pocket selects which peptide bond is cut.
2. **Attack.** Histidine, as a base, takes the proton of the serine $\mathrm{OH}$ while the serine oxygen attacks the carbonyl carbon. The aspartate stabilises the positive charge that appears on the histidine. The carbon becomes tetrahedral and its oxygen negative.
3. **First product leaves.** Histidine, now an acid, gives the proton to the nitrogen of the peptide bond. The $\mathrm{C{-}N}$ bond breaks, the amine departs, and the other half of the substrate remains bound to serine as an ester, the **acyl-enzyme**.
4. **Water attacks.** Histidine takes a proton from a water molecule, which attacks the ester. A second tetrahedral intermediate forms.
5. **Second product leaves.** Histidine returns the proton to the serine oxygen, the carboxylic acid is released, and the enzyme is as it was in step 1.

In steps 2 and 4 the negative oxygen sits in the **oxyanion hole**, where two backbone $\mathrm{N{-}H}$ groups donate hydrogen bonds to it. They fit the tetrahedral geometry better than the planar carbonyl group of the substrate. Here the abstract statement of the previous section becomes visible: the site binds the transition state, which resembles the tetrahedral intermediate, better than it binds the substrate.

Metal ions offer a further means. An ion such as $\mathrm{Zn^{2+}}$ can polarise a carbonyl group, stabilise a negative charge, or make a bound water molecule more acidic.

## Common mistakes and limits

- **"The better an enzyme binds its substrate, the faster it works."** Tight binding of $\mathrm{S}$ alone deepens the well from which $\mathrm{ES}$ must climb.
- **"An enzyme makes an unfavourable reaction go."** It changes neither $\Delta_rG$ nor the equilibrium constant, and it speeds up the reverse reaction by the same factor. Cells drive unfavourable reactions by coupling them to favourable ones.
- **"The enzyme does not react."** In covalent catalysis it does, and is regenerated later in the cycle.
- **Reading $K_\text{TS}$ as a measured constant.** A transition state lives too briefly to be at equilibrium with free enzyme in a test tube. $K_\text{TS}$ is defined through the thermodynamic cycle, and the relation assumes the same chemical step with and without enzyme. When the mechanism changes, as with the acyl-enzyme, the ratio $k_\text{cat}/k_0$ is still meaningful, but it no longer compares the same transition state.
- **Adding up the effects.** Proximity, proton transfer and charge stabilisation are different views of one lowered barrier, and cannot in general be separated into independent factors.

## Connections

The page applies the ideas of [catalysis](../../physical-chemistry/chemical-kinetics/catalysis.md) and [transition state theory](../../physical-chemistry/chemical-kinetics/transition-state-theory.md) to the folded proteins of [tertiary and quaternary structure](../biomolecules/protein-tertiary-and-quaternary-structure.md). How the rate depends on the concentration of substrate, and how $k_\text{cat}$ is measured, is the subject of *Michaelis-Menten kinetics*. Molecules that block the active site belong to *enzyme inhibition*, and the metal ions and organic helpers of many enzymes to *enzyme cofactors and coenzymes*.
