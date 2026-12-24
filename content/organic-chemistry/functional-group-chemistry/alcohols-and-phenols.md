---
id: organic-chemistry/functional-group-chemistry/alcohols-and-phenols
title: "Alcohols and phenols"
summary: "Structure, hydrogen bonding and acidity of the hydroxyl group, and its conversion by oxidation, dehydration and substitution."
prerequisites: [organic-chemistry/reaction-mechanisms/elimination-reactions, organic-chemistry/structure-of-organic-molecules/acidity-of-organic-compounds, general-chemistry/chemical-bonding/hydrogen-bonding]
tags: [organic-chemistry, alcohols, phenols, hydroxyl-group, dehydration, leaving-group]
aliases: ["Alcoli e fenoli", "Gruppo ossidrilico", "Disidratazione degli alcoli"]
references:
  - title: "Alcohol (chemistry)"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Alcohol_(chemistry)"
    license: "CC-BY-SA-4.0"
    note: "Range of acid exponents in water, boiling points, miscibility, ease of dehydration, chlorides and bromides from alcohols, tosylates, oxidation through the hydrate."
  - title: "Chemistry 2e, Standard Thermodynamic Properties for Selected Substances"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68865/index.cnxml"
    license: "CC-BY-4.0"
    note: "Enthalpies of formation and entropies of gaseous ethanol, ethene and water used in the dehydration example."
  - title: "Chemistry 2e, Alcohols and Ethers"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68847/index.cnxml"
    license: "CC-BY-4.0"
    note: "Definition of alcohols, formation of diethyl ether from ethanol and acid, dehydration to ethene."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Replace one hydrogen of an alkane by an OH group and the molecule changes character. It mixes with water, boils much higher, can give away a proton or accept one, and becomes a starting point for making almost every other family of oxygen compounds. An **alcohol** has a hydroxyl group on a saturated ($sp^3$) carbon. A **phenol** has it directly on an aromatic ring. The group is written in the same way in both, but the ring changes its behaviour so much that the two families are kept apart.

One idea organises the reactions. The hydroxyl group has three places where something can happen: the O–H bond, which can lose a proton; the lone pairs of oxygen, which can accept one or attack an electrophile; and the C–O bond, which can break, but only after the OH group has been turned into something better at leaving.

## Structure and classes

Oxygen in methanol has two bonds and two lone pairs, with a C–O–H angle close to tetrahedral. The C–O bond is about $143\unit{pm}$ long, and both C–O and O–H are polar with $\delta-$ on oxygen.

Alcohols are classified by the number of carbon atoms attached to the carbon that bears the OH:

- **primary**, $\mathrm{RCH_2OH}$: one (methanol, with none, is usually treated together with them);
- **secondary**, $\mathrm{R_2CHOH}$: two;
- **tertiary**, $\mathrm{R_3COH}$: three.

The class counts, because it fixes how stable a carbocation at that carbon would be, how accessible the carbon is, and how many hydrogens it has to lose in an oxidation.

In phenol, $\mathrm{C_6H_5OH}$, the oxygen is bonded to an $sp^2$ carbon and one of its lone pairs is conjugated with the ring. This makes the C–O bond shorter and stronger than in an alcohol, and pushes electron density to the *ortho* and *para* carbons.

## Hydrogen bonding

An OH group can donate one [hydrogen bond](../../general-chemistry/chemical-bonding/hydrogen-bonding.md) and accept up to two. The effect on boiling points is large. Ethanol, with a molar mass of $46\unit{g/mol}$, boils at $78\unit{^\circ C}$. Diethyl ether, with $74\unit{g/mol}$ and no O–H, boils at $35\unit{^\circ C}$, and hexane, with $86\unit{g/mol}$, at $69\unit{^\circ C}$.

Methanol, ethanol and the propanols mix with water in every proportion. As the alkyl chain grows, the part of the molecule that cannot form hydrogen bonds, and disturbs those of water, takes over: butan-1-ol is only moderately soluble, and long-chain alcohols are nearly insoluble.

## Acidity: alcohols against phenols

The hydroxyl hydrogen is weakly acidic. In water the acid exponents $\mathrm pK_\mathrm a$ are about $16$ for simple alcohols such as ethanol, somewhat higher for bulky ones, and about $10$ for phenol. The [page on acidity](../structure-of-organic-molecules/acidity-of-organic-compounds.md) explains the six units: in the phenoxide ion $\mathrm{C_6H_5O^-}$ the charge is partly spread over the ring, while in the ethoxide ion $\mathrm{C_2H_5O^-}$ it stays on one oxygen.

**Worked example.** The ratio of the ionised form to the neutral one follows from the definition of $K_\mathrm a$:

$$
\frac{[\mathrm{A^-}]}{[\mathrm{HA}]} = \frac{K_\mathrm a}{[\mathrm{H^+}]} = 10^{\,\mathrm{pH}-\mathrm pK_\mathrm a}
$$

At $\mathrm{pH}=12$ the ratio is $10^{2}$ for phenol, so $100/101 = 99\%$ is present as phenoxide. For ethanol it is $10^{-4}$: one molecule in ten thousand. A phenol that is poorly soluble in water therefore dissolves in dilute sodium hydroxide as its salt, and an alcohol of similar size does not. To convert an alcohol fully into its **alkoxide**, one needs a much stronger base, such as hydride ion, or an alkali metal, which reduces the hydrogen:

$$
\mathrm{2\,C_2H_5OH + 2\,Na \rightarrow 2\,C_2H_5ONa + H_2}
$$

Substituents tune phenols strongly. Electron-withdrawing groups at *ortho* and *para* positions, which can take up the negative charge by resonance, lower the exponent: a nitro group in *para* brings it to about 7.

An alcohol is also a weak *base*. A strong acid protonates its oxygen to an **oxonium ion**, $\mathrm{ROH_2^+}$. This step opens the next section.

## Breaking the C–O bond

A [good leaving group](../reaction-mechanisms/nucleophiles-electrophiles-and-curved-arrows.md) is the conjugate base of a strong acid. Hydroxide is the conjugate base of water, a very weak acid, so $\mathrm{OH^-}$ practically never leaves from an alcohol. There are two ways round the obstacle.

**1. Protonate it.** The leaving group is then neutral water, whose conjugate acid $\mathrm{H_3O^+}$ is strong.

![Mechanism in acid for 2-methylpropan-2-ol. Step 1: a lone pair of the alcohol oxygen takes a proton from the hydronium ion. Step 2: water leaves with the carbon-oxygen pair, slowly, giving the tertiary carbocation. Step 3a: chloride gives its electron pair to the positive carbon, forming 2-chloro-2-methylpropane. Step 3b: water removes a proton from a methyl group and the carbon-hydrogen pair becomes the double bond of 2-methylpropene.](../../../figures/organic-chemistry/functional-group-chemistry/acid-activation-of-an-alcohol.svg)

The figure follows a tertiary alcohol. After losing water, the carbocation has two fates. A nucleophile that adds to it completes an [SN1 substitution](../reaction-mechanisms/sn1-reaction.md):

$$
\mathrm{(CH_3)_3COH + HCl \rightarrow (CH_3)_3CCl + H_2O}
$$

Loss of a proton from a neighbouring carbon completes an [E1 elimination](../reaction-mechanisms/elimination-reactions.md), called **dehydration**. Chloride ions in high concentration favour the first. An acid with a poorly nucleophilic anion, such as sulfuric acid, together with heat, favours the second.

A primary alcohol does not follow this path, because a primary carbocation is too high in energy. Its oxonium ion is attacked directly by a nucleophile such as bromide in an [SN2 step](../reaction-mechanisms/sn2-reaction.md), or loses water and a neighbouring proton in one E2 step.

**2. Convert it in advance.** Strong acid may damage the rest of the molecule, and carbocations rearrange. Reagents that attach the oxygen to phosphorus or sulfur avoid both problems. Thionyl chloride, $\mathrm{SOCl_2}$, gives chlorides, and phosphorus tribromide gives bromides:

$$
\mathrm{3\,ROH + PBr_3 \rightarrow 3\,RBr + H_3PO_3}
$$

4-Toluenesulfonyl chloride gives a **tosylate**, $\mathrm{ROTs}$, whose leaving group is the anion of a strong sulfonic acid. In forming the tosylate the C–O bond is not touched, so a stereocentre at that carbon keeps its configuration. The following SN2 reaction inverts it, once.

These methods suit primary and secondary alcohols. They do not work for phenol: back-side attack on a ring carbon is impossible, a phenyl cation is very unstable, and the C–O bond is strengthened by conjugation.

## Dehydration: which way does it go?

Ease of dehydration follows carbocation stability: tertiary alcohols react at mild temperatures, primary ones need strong heating. When different alkenes can form, the more substituted one usually prevails (Zaitsev). The reaction is the reverse of the acid-catalysed hydration of an alkene, so the acid only speeds up the approach to equilibrium.

**Worked example.** For $\mathrm{C_2H_5OH(g) \rightleftharpoons C_2H_4(g) + H_2O(g)}$, standard data at $298\unit{K}$ give

$$
\Delta_\text{r}H^\circ = 52.4 - 241.8 + 234.8 = +45.4\unit{kJ/mol},\qquad
\Delta_\text{r}S^\circ = 219.3 + 188.8 - 281.6 = +126.5\unit{J\,mol^{-1}\,K^{-1}}
$$

Treating both as independent of temperature, $\Delta_\text{r}G^\circ = \Delta_\text{r}H^\circ - T\Delta_\text{r}S^\circ$ vanishes at

$$
T = \frac{45.4\times10^{3}}{126.5} = 359\unit{K}
$$

At $500\unit{K}$, $\Delta_\text{r}G^\circ = 45.40 - 63.25 = -17.85\unit{kJ/mol}$ and $K = e^{17.85/(0.008314\times500)} \approx 73$. If $x$ is the fraction converted, starting from pure ethanol at a total pressure of $1\unit{bar}$, the partial pressures are $x/(1+x)$ for each product and $(1-x)/(1+x)$ for ethanol, so $K = x^2/(1-x^2)$ and $x = \sqrt{K/(1+K)} = 0.99$. Heat favours the alkene because one molecule becomes two. In dilute aqueous acid near room temperature, the large excess of water pushes the same equilibrium towards the alcohol.

At moderate temperature another reaction competes: one ethanol molecule attacks the oxonium ion of another and gives diethyl ether. Elimination, with its larger entropy of activation, gains as the temperature rises.

## Oxidation

Oxidation of an alcohol to a carbonyl compound removes the hydrogen of the OH group and one hydrogen from the carbon that bears it. The class of the alcohol therefore decides the result:

| Alcohol | Hydrogens on the C–OH carbon | Product |
|---|---|---|
| primary | 2 | aldehyde, then carboxylic acid |
| secondary | 1 | ketone |
| tertiary | 0 | no reaction without breaking C–C bonds |

An aldehyde goes on easily to the acid in the presence of water, which adds to it and forms a new C–OH carbon that still has a hydrogen. Reagents used without water stop at the aldehyde. Phenols have no hydrogen on the C–OH carbon, but the electron-rich ring itself is easily oxidised, and 1,4-dihydroxybenzene loses two hydrogens to give a *quinone*.

## Common mistakes and limits

- **Letting $\mathrm{OH^-}$ leave.** In acid the leaving group is water. In base the C–O bond of a simple alcohol stays intact, and the alcohol only loses a proton.
- **Using a strong nucleophile together with strong acid.** Basic nucleophiles such as $\mathrm{CN^-}$ or $\mathrm{NH_3}$ are protonated and lose their reactivity. A tosylate, which needs no acid, solves the conflict.
- **Treating phenols as aromatic alcohols.** Benzyl alcohol, $\mathrm{C_6H_5CH_2OH}$, is an alcohol. Its OH is on an $sp^3$ carbon, and its acidity is that of an alcohol.
- **Reading the thermodynamic example as a rate.** Ethanol vapour at $500\unit{K}$ does not decompose at a useful speed without a catalyst.
- **Assuming a clean product.** Carbocations, secondary ones above all, can rearrange, and they often give mixtures of substitution and elimination.

## Connections

The page applies [substitution](../reaction-mechanisms/sn1-reaction.md) and [elimination](../reaction-mechanisms/elimination-reactions.md) to a group that must first be activated. *Ethers and epoxides* starts from alkoxides and from the ether side reaction. The *carbonyl group* is reached by oxidation, and *oxidation and reduction in organic chemistry* discusses the reagents. The electron-rich ring of phenols belongs to *electrophilic aromatic substitution*, and the reaction of alcohols with acids to form esters to *nucleophilic acyl substitution*.
