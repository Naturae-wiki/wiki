---
id: biochemistry/enzymes/enzyme-cofactors
title: "Enzyme cofactors and coenzymes"
summary: "Metal ions and organic molecules, many derived from vitamins, that carry electrons, acyl groups or one-carbon units for enzymes."
prerequisites: [biochemistry/enzymes/enzyme-catalysis, general-chemistry/chemical-reactions/redox-reactions]
tags: [enzymes, cofactors, coenzymes, vitamins, redox]
aliases: ["cofattori enzimatici", "coenzimi", "gruppi prostetici"]
references:
  - title: "B Vitamins and the Brain: Mechanisms, Dose and Efficacy, A Review"
    author: "David O. Kennedy"
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC4772032/
    license: CC-BY-4.0
    note: "Which coenzyme derives from which B vitamin and the type of reaction it serves; apoenzyme and holoenzyme."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
The side chains of proteins are good at some jobs. They donate and accept protons, attack carbonyl groups and hold charges in place. They are poor at others: only a few of them can take part in electron transfer, and none makes a good handle for a two-carbon or a one-carbon fragment. Many enzymes therefore borrow a chemical tool that is not one of the twenty amino acids. Such a helper is a **cofactor**.

## The vocabulary

A cofactor is a non-protein component that an enzyme needs for its activity. The protein alone is the **apoenzyme**; with its cofactor in place it is the **holoenzyme**. Two distinctions are useful.

- *Metal ion or organic molecule.* Organic cofactors are called **coenzymes**. Some cofactors are both: haem is an organic ring that holds an iron ion.
- *Loosely or tightly bound.* A **prosthetic group** stays on its enzyme through many catalytic cycles, sometimes through a covalent bond. A loosely bound coenzyme, or **cosubstrate**, arrives and leaves in each cycle like a substrate.

The second distinction has a chemical consequence. A cosubstrate changed on one enzyme can diffuse away and be changed back on another, so it connects different reactions. A prosthetic group must be restored *before* its own enzyme can work again, and the cycle must contain a second half that does so.

In both cases the cofactor is regenerated, and a small amount serves a large flow. Suppose, for illustration, that a cell holds $0.5\unit{mmol/L}$ of a coenzyme and that the reactions using it run at $1\unit{mmol/L}$ per second in total. Each molecule must then be used and restored on average $1/0.5 = 2$ times per second, about $1.7\times10^5$ times a day. This is why traces of vitamins are enough: they are needed to replace losses, not to match the flow of substrate.

## Metal ions

Metal ions act in three main ways.

**As Lewis acids.** A cation such as $\mathrm{Zn^{2+}}$ or $\mathrm{Mg^{2+}}$ accepts an electron pair from the substrate and pulls electron density toward itself. A carbonyl group bound to it becomes a better electrophile. A water molecule bound to it loses a proton more easily, because the hydroxide left behind is stabilised by the positive charge. If the $\mathrm{p}K_\text{a}$ of the bound water falls to about 7, half of it is hydroxide at pH 7, whereas the hydroxide concentration in the surrounding water is only $10^{-7}\unit{mol/L}$. The enzyme gains a strong nucleophile at neutral pH, exactly where it is needed.

**As electron carriers.** Iron ($\mathrm{Fe^{2+}/Fe^{3+}}$) and copper ($\mathrm{Cu^+/Cu^{2+}}$) change their charge by one unit. They can pass on single electrons, which most organic molecules handle badly. The ligands supplied by the protein tune how readily the metal gives up its electron.

**As structural or charge-balancing partners.** ATP is generally used as its complex with $\mathrm{Mg^{2+}}$, which partly neutralises the phosphate chain and holds it in the right shape. In that role the metal does not change its oxidation state.

$\mathrm{Zn^{2+}}$ is a good Lewis acid that has no accessible second oxidation state in biology. It cannot start unwanted one-electron reactions, which helps to explain its use in hydrolytic enzymes.

## Nicotinamide coenzymes: a pair of electrons as hydride

Nicotinamide adenine dinucleotide, $\mathrm{NAD^+}$, consists of two nucleotides joined through their phosphates. The working part is a small one: a pyridine ring with a positive charge on its nitrogen. It accepts a **hydride ion** at carbon 4, opposite the nitrogen. A hydride, $\mathrm{H^-}$, is one proton with two electrons, so the ring gains two electrons and one hydrogen nucleus in a single step:

$$
\mathrm{NAD^+ + H^+ + 2\,e^- \rightarrow NADH}
$$

![Nicotinamide ring before and after hydride transfer. NAD+ has a positive nitrogen and an aromatic ring; the hydride adds to carbon 4, opposite the nitrogen. In NADH carbon 4 carries two hydrogens, the ring keeps two C=C bonds, and the nitrogen is neutral.](../../../figures/biochemistry/enzymes/nicotinamide-hydride-transfer.svg)

The structure explains why this works in both directions. Reduction removes the charge from the nitrogen but destroys the aromaticity of the ring; reoxidation restores the aromatic ring and the charge. The two forms do not lie too far apart in Gibbs energy, and the coenzyme can collect electrons from many substrates and hand them to others.

**Worked example.** Alcohol dehydrogenase oxidises ethanol to ethanal:

$$
\mathrm{CH_3CH_2OH + NAD^+ \rightarrow CH_3CHO + NADH + H^+}
$$

Check the balance. Ethanol, $\mathrm{C_2H_6O}$, loses two hydrogen atoms, that is $\mathrm{2\,H^+ + 2\,e^-}$. One proton and both electrons go to the coenzyme as hydride; the second proton goes to the solution. The charge is $+1$ on both sides. In terms of [oxidation numbers](../../general-chemistry/chemical-reactions/redox-reactions.md), carbon 1 of ethanol rises from $-1$ to $+1$: two electrons, as many as $\mathrm{NAD^+}$ accepts.

$\mathrm{NADP^+}$ has one more phosphate, far from the reacting ring. Its chemistry is practically the same, but enzymes can tell the two apart. Cells can thus keep two separate pools: $\mathrm{NAD^+}$ mostly oxidised, ready to accept electrons from the breakdown of nutrients, and $\mathrm{NADPH}$ mostly reduced, ready to supply them to biosynthesis.

## Flavins: one electron or two

Flavin adenine dinucleotide (FAD) and flavin mononucleotide (FMN) have a ring system of three fused rings, which takes up two electrons and two protons:

$$
\mathrm{FAD + 2\,H^+ + 2\,e^- \rightarrow FADH_2}
$$

Unlike nicotinamide, a flavin can stop half-way, as a radical delocalised over the rings. It can therefore receive two electrons together and pass them on one at a time. This makes it a natural converter between hydride carriers and one-electron carriers such as iron. Flavins are usually bound tightly, so they are prosthetic groups in most of their enzymes.

## Carriers of groups

Other coenzymes hold a piece of a molecule in an activated form.

| Coenzyme | Vitamin | What it carries or does |
| --- | --- | --- |
| $\mathrm{NAD^+}$, $\mathrm{NADP^+}$ | niacin ($\mathrm{B_3}$) | hydride |
| FAD, FMN | riboflavin ($\mathrm{B_2}$) | one or two electrons |
| Coenzyme A | pantothenate ($\mathrm{B_5}$) | acyl groups, as thioesters |
| Thiamine diphosphate | thiamine ($\mathrm{B_1}$) | aldehyde fragments, after loss of $\mathrm{CO_2}$ from 2-oxo acids |
| Pyridoxal phosphate | $\mathrm{B_6}$ | amino groups, as imines |
| Biotin | biotin ($\mathrm{B_7}$) | $\mathrm{CO_2}$ |
| Tetrahydrofolate | folate ($\mathrm{B_9}$) | one-carbon units |

Two of these show the principle.

**Coenzyme A** ends in a thiol, $\mathrm{{-}SH}$. With an acyl group it forms a thioester, $\mathrm{R{-}CO{-}S{-}CoA}$. The lone pairs of sulfur overlap less well with the carbonyl group than those of oxygen do, so a thioester is less stabilised by resonance than an ordinary ester. It reacts more readily with nucleophiles, and the hydrogens next to its carbonyl are more acidic. Acetyl-CoA can consequently act as an electrophile at the carbonyl carbon and, after loss of a proton, as a nucleophile at the methyl carbon.

**Pyridoxal phosphate** has an aldehyde that condenses with the amino group of an amino acid to give an imine. When a bond at the neighbouring carbon breaks, the electrons left behind are drawn into the positively charged pyridine ring. The coenzyme is an *electron sink*. Which bond breaks, to $\mathrm{H}$, to $\mathrm{COO^-}$ or to the side chain, is decided by the protein, which holds that bond perpendicular to the plane of the ring so that the electrons can be delocalised.

This division of labour is general. The coenzyme makes a type of reaction possible; the protein chooses the substrate, the bond and the rate.

## Vitamins are precursors

A vitamin is an organic compound that an organism needs in small amounts and cannot make sufficiently itself. Many water-soluble vitamins are the difficult part of a coenzyme, which cells then complete by adding phosphate or nucleotide units. The coincidence is only partial. Lipoic acid and haem are cofactors that human cells can make, while some vitamins, such as vitamin D, do not act as coenzymes.

## How much of the enzyme is active?

A reversibly bound cofactor obeys the same equilibrium as any ligand. If the free cofactor concentration $[\mathrm C]$ greatly exceeds that of the enzyme, the fraction of holoenzyme is

$$
\theta = \frac{[\mathrm C]}{K_\text{d} + [\mathrm C]}
$$

where $K_\text{d}$ is the dissociation constant, in $\mathrm{mol/L}$. With $K_\text{d} = 1\unit{\mu mol/L}$ and $[\mathrm C] = 10\unit{\mu mol/L}$, $\theta = 10/11 = 0.91$. The limits are sensible: $\theta \to 0$ without cofactor, and $\theta = 1/2$ at $[\mathrm C] = K_\text{d}$. A chelating agent that binds the metal ion lowers $[\mathrm C]$ and can switch off a metalloenzyme, often reversibly.

## Common mistakes

- **Calling $\mathrm{NAD^+}$ a catalyst like the enzyme.** In the single reaction it is a reactant, consumed in stoichiometric amount. It is catalytic only over the whole cycle that regenerates it.
- **Reading the plus sign as the net charge.** The $+$ in $\mathrm{NAD^+}$ marks the nicotinamide nitrogen; the two phosphates are negative, so the whole molecule is an anion at pH 7.
- **Writing $\mathrm{NADH_2}$.** The ring takes one hydrogen; the second proton goes to the solution.
- **Assuming that every enzyme needs a cofactor.** Many hydrolases work with side chains alone.

## Connections

Cofactors extend the strategies of [enzyme catalysis](enzyme-catalysis.md), adding electrophiles and electron carriers to the acids, bases and nucleophiles of the protein. In *Glycolysis* the need to regenerate $\mathrm{NAD^+}$ explains why cells ferment without oxygen. The *Citric acid cycle* fills these carriers with electrons, and *Oxidative phosphorylation* empties them onto oxygen.
