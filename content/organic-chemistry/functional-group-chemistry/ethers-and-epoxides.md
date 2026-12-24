---
id: organic-chemistry/functional-group-chemistry/ethers-and-epoxides
title: "Ethers and epoxides"
summary: "The low reactivity of ethers, their formation by substitution, and the ring opening of strained epoxides in acid and in base."
prerequisites: [organic-chemistry/functional-group-chemistry/alcohols-and-phenols, organic-chemistry/structure-of-organic-molecules/cycloalkanes-and-ring-strain]
tags: [organic-chemistry, ethers, epoxides, ring-opening, williamson-synthesis, regioselectivity]
aliases: ["Eteri ed epossidi", "Sintesi di Williamson", "Apertura degli epossidi"]
references:
  - title: "Epoxide"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Epoxide"
    license: "CC-BY-SA-4.0"
    note: "Strained three-membered ring, epoxides from peroxy acids and from halohydrins, attack at the less substituted carbon in base, role of cation stability in acid, glycols and epoxy glues."
  - title: "Ethylene oxide"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Ethylene_oxide"
    license: "CC-BY-SA-4.0"
    note: "Strain energy of 105 kJ/mol, ring angles about 60 degrees, SN2 opening in acid and base, glycol from water, longer glycols as by-products."
  - title: "Chemistry 2e, Alcohols and Ethers"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68847/index.cnxml"
    license: "CC-BY-4.0"
    note: "Definition and names of ethers, diethyl ether from ethanol and acid, use of ethers as solvents."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
An **ether** has an oxygen atom between two carbon groups, $\mathrm{R{-}O{-}R'}$. It is what remains of an alcohol once the reactive O–H bond has been replaced by a second C–O bond, and it is a quiet molecule. Bases, most nucleophiles, and mild oxidising and reducing agents leave it alone, which is why ethers are such common solvents. An **epoxide** has the same functional group, but its oxygen and both carbons form a ring of three atoms. It reacts with nucleophiles that an ordinary ether ignores.

The bonds are of the same kind in both. The difference is that opening the small ring releases strain. The comparison between the two families is a clear example of structure governing reactivity.

## Structure and physical properties

The oxygen of an open-chain ether is bent, with a C–O–C angle near $110^\circ$, two lone pairs and a modest dipole moment. Without an O–H bond, ether molecules cannot donate hydrogen bonds to one another. Dimethyl ether boils at $-25\unit{^\circ C}$ and its isomer ethanol at $78\unit{^\circ C}$. An ether can still *accept* hydrogen bonds and donate its lone pairs to cations, so small ethers dissolve partly in water. They also dissolve many reagents that contain lithium or magnesium, by coordinating the metal.

Simple ethers are named by the two groups (ethyl methyl ether) or, systematically, as alkoxy-substituted alkanes (methoxyethane). The simplest epoxide, $\mathrm{C_2H_4O}$, is **oxirane** or ethylene oxide, and the ring atoms are numbered from oxygen: 2-methyloxirane carries a methyl group on a ring carbon.

## Making ethers by substitution

The most general route is the **Williamson synthesis**: an [alkoxide](alcohols-and-phenols.md) displaces a halide or a tosylate in an [SN2 reaction](../reaction-mechanisms/sn2-reaction.md),

$$
\mathrm{R{-}O^- + R'{-}X \rightarrow R{-}O{-}R' + X^-}
$$

where X is the leaving group. An unsymmetrical ether can be cut at either C–O bond, and the two plans are not equivalent.

**Worked example: which half is the halide?** For the ether $\mathrm{(CH_3)_3C{-}O{-}CH_3}$ (2-methoxy-2-methylpropane) the two plans are

$$
\mathrm{(CH_3)_3CO^- + CH_3I \rightarrow (CH_3)_3COCH_3 + I^-}
$$

$$
\mathrm{CH_3O^- + (CH_3)_3CBr \rightarrow CH_2{=}C(CH_3)_2 + CH_3OH + Br^-}
$$

In the first, the electrophile is a methyl group: it is open to attack from behind and has no neighbouring hydrogen to eliminate, so the ether forms. In the second the tertiary carbon is closed to back-side attack, and the strongly basic methoxide takes a proton instead. The product is an alkene by [E2 elimination](../reaction-mechanisms/elimination-reactions.md). The rule is to put the leaving group on the less hindered carbon and the oxygen on the other. For a phenyl ether the choice is forced: phenoxide is the nucleophile, because a halide on a benzene ring does not undergo SN2.

Two other routes start in acid. Heating a primary alcohol with acid gives a symmetrical ether, as mentioned on the previous page. A tertiary carbocation, made from an alkene and acid, is captured by an alcohol.

## Why ethers are unreactive, and how they are cleaved

For a nucleophile to cleave an ether, an alkoxide $\mathrm{RO^-}$ would have to leave. It is the conjugate base of an alcohol, whose $\mathrm pK_\mathrm a$ is about $16$ or more, and so a very poor leaving group. The reaction is slow, and it is often uphill as well.

As with alcohols, acid changes the picture. Protonation gives $\mathrm{R{-}OH^+{-}R'}$, whose leaving group is a neutral alcohol. Concentrated hydrogen iodide or bromide supplies both a strong acid and a good nucleophile:

$$
\mathrm{CH_3{-}O{-}C_6H_5 + HI \rightarrow CH_3I + C_6H_5OH}
$$

Iodide attacks the methyl group by SN2. The products are iodomethane and phenol, never iodobenzene and methanol, since the bond from oxygen to the ring resists substitution. If one group is tertiary, that C–O bond breaks first by SN1.

One slow reaction of ethers matters for safety. On standing in air, many of them, diethyl ether among them, form peroxides by a radical chain at the C–H bonds next to oxygen. Such peroxides can explode when concentrated, so stored ethers are tested and never distilled to dryness.

## Epoxides: strain as stored energy

In a [three-membered ring](../structure-of-organic-molecules/cycloalkanes-and-ring-strain.md) the internal angles must be about $60^\circ$, far from the preferred value near $110^\circ$, and the bonds on the two carbons are eclipsed. The strain of oxirane is $105\unit{kJ/mol}$, close to the $115\unit{kJ/mol}$ of cyclopropane.

The strain works on both the equilibrium and the rate. Opening the ring releases it entirely, so the reaction becomes strongly favourable. In the transition state the ring is partly open and part of the strain has already gone.

**A numerical estimate.** Suppose the transition state has released one third of a strain of $105\unit{kJ/mol}$, that is $35\unit{kJ/mol}$, and that nothing else differs from an open ether. The rate constants at $298\unit{K}$, with $RT = 2.479\unit{kJ/mol}$, are then in the ratio

$$
\frac{k_\text{epoxide}}{k_\text{ether}} = e^{35/2.479} \approx 1.4\times10^{6}
$$

The fraction is an assumption, but the lesson is sound: strain can make a poor leaving group acceptable. Cyclopropane, equally strained, does not react in this way with nucleophiles, because a carbanion would be a far worse leaving group than an alkoxide. Strain needs a polar bond to act on.

Epoxides are made in two main ways. A peroxycarboxylic acid transfers one oxygen atom to an alkene in a single concerted step, so *cis* and *trans* alkenes give *cis* and *trans* epoxides respectively. Alternatively, base removes the proton of a **halohydrin**, an alcohol with a halogen on the next carbon, and the alkoxide closes the ring by an internal SN2 displacement: a Williamson synthesis inside one molecule.

## Opening the ring in base and in acid

![Two openings of 2,2-dimethyloxirane. Upper row: methoxide attacks the CH2 carbon from the side opposite to oxygen, the carbon-oxygen pair moves to oxygen, and after protonation the product is 1-methoxy-2-methylpropan-2-ol. Lower row: the ring oxygen is protonated, partial positive charge gathers on the carbon with two methyl groups, methanol attacks that carbon, and the product is 2-methoxy-2-methylpropan-1-ol.](../../../figures/organic-chemistry/functional-group-chemistry/epoxide-opening-in-base-and-acid.svg)

When the two carbons of the ring differ, the conditions decide which one the nucleophile takes.

**In base**, or with any strong nucleophile, the ring is neutral and the step is a plain SN2 reaction:

1. the nucleophile attacks the **less substituted** carbon, on the side opposite to oxygen, and the C–O pair goes to oxygen;
2. the alkoxide takes a proton from water or alcohol.

Steric hindrance governs the choice.

**In acid**, with a weak nucleophile such as water or an alcohol:

1. the ring oxygen is protonated, which makes it a much better leaving group;
2. the C–O bonds stretch before the nucleophile has formed much of its bond. The carbon that carries positive charge better, the **more substituted** one, has the longer and weaker bond, and is attacked there;
3. the new oxonium ion loses its proton, and the acid is returned.

The transition state in acid lies between SN2 and SN1. It has the regiochemistry expected for a carbocation, but the nucleophile still arrives from the side opposite to the leaving oxygen. The preference is strong when one carbon is tertiary or benzylic. When a primary carbon competes with a secondary one, as in 2-methyloxirane, acid commonly gives a mixture.

## Stereochemistry

Both openings invert the carbon that is attacked and leave the other untouched. In a ring the result is easy to see: 1,2-epoxycyclohexane (cyclohexene oxide) and water give *trans*-cyclohexane-1,2-diol, never the *cis* isomer through this mechanism.

**Worked example.** *cis*-2,3-Dimethyloxirane is a *meso* compound: it has two stereocentres, $2R,3S$, but is identical to its mirror image. Its two ring carbons are mirror images of each other and are attacked by water equally often. Inversion at one gives the $2R,3R$ diol, inversion at the other the $2S,3S$ diol: butane-2,3-diol forms as a racemic mixture, with no optical activity. The *trans* epoxide, for instance $2R,3R$, gives the $2R,3S$ diol, which is meso, whichever carbon is attacked.

Descriptors must be checked for each product, because a change of priorities can change the letter without any change in space. Here the order at each carbon is oxygen, then the other carbon bearing oxygen, then methyl, then hydrogen, both before and after, so an inversion does change the letter.

## Checks, mistakes and limits

- **A check on the count.** Opening with water adds $\mathrm{H_2O}$ to the formula: $\mathrm{C_2H_4O + H_2O \rightarrow C_2H_6O_2}$ (ethane-1,2-diol). Nothing leaves the molecule, since the leaving group stays attached by the other carbon.
- **Forgetting that the product can react.** The alcohol formed is itself a nucleophile. With little water, oxirane gives chains, $\mathrm{HOCH_2CH_2OCH_2CH_2OH}$ and longer ones. A large excess of water limits them.
- **Swapping the two rules.** Base: less substituted carbon. Acid: more substituted carbon. If the ring is symmetrical, both give the same constitution.
- **Drawing $\mathrm{RO^-}$ as an intermediate in acid**, or $\mathrm{H_3O^+}$ in base. Each mechanism uses only species that survive in its medium.
- **Extending the strain argument to larger rings.** Oxolane (tetrahydrofuran), with five atoms in the ring, has little strain and behaves as an ordinary ether.

Low-mass epoxides are toxic for the same reason that they are useful: they attach themselves to nucleophilic atoms in proteins and nucleic acids.

## Connections

The page combines [alcohols](alcohols-and-phenols.md), which supply alkoxides and the idea of activation by acid, with [ring strain](../structure-of-organic-molecules/cycloalkanes-and-ring-strain.md). Opening an epoxide with a carbon nucleophile makes a new C–C bond and appears with *organomagnesium compounds*. *Acetals* look like double ethers but break easily in acid, because one oxygen helps the other to leave. Repeated opening of epoxides leads to polyethers and epoxy resins.
