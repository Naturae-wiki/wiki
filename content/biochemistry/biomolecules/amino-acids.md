---
id: biochemistry/biomolecules/amino-acids
title: "Amino acids"
summary: "The building blocks of proteins, their side chains and chirality, and how their charge changes with pH up to the isoelectric point."
prerequisites: [general-chemistry/equilibrium-acids-and-bases/polyprotic-acids, organic-chemistry/structure-of-organic-molecules/chirality-and-enantiomers]
tags: [amino-acids, zwitterion, isoelectric-point, side-chains, chirality]
aliases: ["Amminoacidi", "Punto isoelettrico"]
references:
  - title: "IPC – Isoelectric Point Calculator"
    author: "Lukasz P. Kozlowski"
    url: "https://doi.org/10.1186/s13062-016-0159-9"
    license: "CC-BY-4.0"
    note: "Seven ionisable side chains, typical pKa sets (2.34 and 9.69 for the two terminal groups), definition of pI, charge from the Henderson-Hasselbalch equation, dependence of pKa on conditions."
  - title: "Chemistry 2e, Relative Strengths of Acids and Bases"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68813/index.cnxml"
    license: "CC-BY-4.0"
    note: "Amino acids contain an amine and a carboxylic acid group and can act as an acid or as a base (glycine)."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Proteins are long chains built from a small alphabet. The letters are amino acids: molecules that carry an amino group, which can accept a proton, and a carboxylic acid group, which can give one away. Every letter has the same connecting part, so any of them can follow any other in a chain. What distinguishes one from the next is a side group that may be oily, polar, acidic or basic.

Two ideas make their chemistry manageable. First, an amino acid is an acid and a base at once, and in water it is mostly an ion with two opposite charges. Second, its net charge is set by the pH of the solution, and passes through zero at one characteristic value, the isoelectric point.

## The common skeleton

The amino acids of proteins are **α-amino acids**: the amino group and the carboxyl group are attached to the same carbon atom, called $\mathrm{C_\alpha}$. In the uncharged form the general formula is

$$
\mathrm{H_2N{-}CHR{-}COOH}
$$

where $\mathrm{R}$ is the **side chain**. The standard genetic code specifies twenty of them, each with a three-letter and a one-letter symbol. In nineteen the amino group is a primary amine. In proline the side chain bends back and closes a five-membered ring on the nitrogen, which is therefore a secondary amine.

The atoms of the side chain are labelled with Greek letters moving away from $\mathrm{C_\alpha}$: $\beta$, $\gamma$, $\delta$, $\varepsilon$. The second amino group of lysine, on the fifth carbon counted from the one next to the carboxyl group, is thus an $\varepsilon$-amino group.

## Side chains sorted by behaviour

A useful classification asks how the side chain interacts with water near pH 7.

| Class | Examples | Feature of the side chain |
|---|---|---|
| non-polar | alanine, valine, leucine, isoleucine, methionine, phenylalanine | hydrocarbon or thioether, poorly solvated by water |
| polar, uncharged | serine, threonine, asparagine, glutamine | hydroxyl or amide, forms hydrogen bonds |
| acidic | aspartic acid, glutamic acid | second carboxyl group, mostly $\mathrm{COO^-}$ |
| basic | lysine, arginine | mostly protonated, charge $+1$ |
| intermediate | histidine | imidazole, $\mathrm{p}K_\text{a}$ about 6, partly protonated |

Glycine, whose side chain is a single hydrogen atom, fits no class well. Tyrosine and tryptophan are largely hydrophobic but can also form hydrogen bonds. Cysteine carries a thiol, $\mathrm{SH}$, and two cysteines can be oxidised to a **disulfide**, $\mathrm{S{-}S}$, a covalent bridge. The boundaries are conventions, and textbooks draw them in slightly different places.

## Chirality: the L series

In every standard amino acid except glycine, $\mathrm{C_\alpha}$ carries four different groups: $\mathrm{NH_3^+}$, $\mathrm{COO^-}$, $\mathrm{R}$ and $\mathrm{H}$. It is a stereocentre, and the molecule is [chiral](../../organic-chemistry/structure-of-organic-molecules/chirality-and-enantiomers.md). Ribosomes build proteins from one series, called **L**. The letters L and D compare the arrangement with that of a reference sugar, glyceraldehyde; they do not say in which direction the substance rotates polarised light.

A memory aid gives the L arrangement: look at $\mathrm{C_\alpha}$ with the hydrogen pointing towards you; going clockwise you read $\mathrm{CO}$, $\mathrm{R}$, $\mathrm{N}$.

In the R/S system, most L-amino acids are $S$. For alanine the priorities are $\mathrm{N} > \mathrm{COO^-} > \mathrm{CH_3} > \mathrm{H}$, and the L form is $S$. L-cysteine is $R$, although its groups are arranged in space in the same way: the sulfur atom gives $\mathrm{CH_2SH}$ priority over the carboxylate, so two labels swap. Isoleucine and threonine have a second stereocentre in the side chain. D-amino acids do exist in nature, for instance in bacterial cell walls.

## A molecule with two charges

A carboxylic acid with $\mathrm{p}K_\text{a}$ near 2 stands beside an ammonium group with $\mathrm{p}K_\text{a}$ near 9.7. Between these two pH values the first has lost its proton and the second has kept it. The dominant form is therefore

$$
\mathrm{H_3N^+{-}CHR{-}COO^-}
$$

called a **zwitterion**: charged in two places, neutral overall. The charges explain why amino acids are crystalline solids that usually decompose on heating instead of melting at a low temperature, and why most dissolve better in water than in non-polar solvents.

The two groups also influence each other. The positive ammonium group stabilises the nearby carboxylate, so the carboxyl group of alanine ($\mathrm{p}K_\text{a} = 2.34$) is a stronger acid than ethanoic acid ($\mathrm{p}K_\text{a}$ about 4.7).

## Net charge and the isoelectric point

Take an amino acid whose side chain does not ionise. Its fully protonated form is a [diprotic acid](../../general-chemistry/equilibrium-acids-and-bases/polyprotic-acids.md):

$$
\mathrm{H_2A^+} \rightleftharpoons \mathrm{HA} + \mathrm{H^+}\quad (K_\text{a1}), \qquad
\mathrm{HA} \rightleftharpoons \mathrm{A^-} + \mathrm{H^+}\quad (K_\text{a2})
$$

Here $\mathrm{HA}$ is the zwitterion, and $h = [\mathrm{H_3O^+}]$ is divided by $1\unit{mol/L}$. The fractions of the three forms are

$$
\alpha_+ = \frac{h^2}{D}, \quad \alpha_0 = \frac{K_\text{a1}h}{D}, \quad \alpha_- = \frac{K_\text{a1}K_\text{a2}}{D}, \qquad D = h^2 + K_\text{a1}h + K_\text{a1}K_\text{a2}
$$

The mean net charge, in units of the elementary charge $e$, is $q = \alpha_+ - \alpha_-$. The **isoelectric point** $\mathrm{pI}$ is the pH at which $q = 0$. Then $h^2 = K_\text{a1}K_\text{a2}$, and taking $-\log_{10}$ of both sides

$$
\mathrm{pI} = \frac{\mathrm{p}K_\text{a1} + \mathrm{p}K_\text{a2}}{2}
$$

Below the pI the net charge is positive, above it negative. In an electric field a positive ion moves to the cathode and a negative one to the anode; at the pI there is no net drift.

### Alanine

With $\mathrm{p}K_\text{a}$ values 2.34 and 9.69,

$$
\mathrm{pI} = \frac{2.34 + 9.69}{2} = 6.015 \approx 6.0
$$

At that pH the fractions are $\alpha_+ = \alpha_- = 2.1\times10^{-4}$ and $\alpha_0 = 0.9996$. So zero *mean* charge does not mean that no ions of net charge are left: they are few, and they balance.

### Lysine

Lysine has three groups: carboxyl (2.18), α-ammonium (8.95) and ε-ammonium (10.53). From low to high pH the charge goes through $+2$, $+1$, $0$, $-1$. The neutral form lies between the second and third loss, so those are the two values to average:

$$
\mathrm{pI} \approx \frac{8.95 + 10.53}{2} = 9.74
$$

The rule is general: **average the two constants on either side of the neutral form**. It neglects the other steps, which is safe when they lie several units away, as 2.18 does here. For an acidic amino acid the two lowest values are used, and the pI falls near 3.

![Mean net charge of free alanine (solid line) and lysine (dashed line) against pH, computed from their pKa values. Alanine stays near zero over a wide plateau and has its isoelectric point at 6.01. Lysine keeps a charge near plus one until pH 8 and crosses zero at 9.74.](../../../figures/biochemistry/biomolecules/alanine-and-lysine-net-charge.svg)

The figure also shows a check at the extremes. As $h \to \infty$ every group is protonated and the charge tends to $+1$ for alanine and $+2$ for lysine; as $h \to 0$ both tend to $-1$.

## Common mistakes and limits

- **Writing $\mathrm{H_2N{-}CHR{-}COOH}$ as the species in water.** At no pH is it the main form: where the pH is low enough for $\mathrm{COOH}$ to keep its proton, the amino group is protonated too, and where the amino group is free, the carboxyl group has long lost its proton.
- **Averaging all the $\mathrm{p}K_\text{a}$ values.** For lysine this would give 7.2, far from 9.74.
- **Confusing pI with $\mathrm{p}K_\text{a}$.** At a $\mathrm{p}K_\text{a}$ one group is half ionised and buffers well. Alanine at its pI is a poor buffer.
- **Using the same constants in a protein.** Inside a chain most α-groups are tied up in peptide bonds, and the $\mathrm{p}K_\text{a}$ of a side chain shifts with its surroundings. The values also depend on temperature and ionic strength.

## Connections

The page builds on the species fractions of [polyprotic acids](../../general-chemistry/equilibrium-acids-and-bases/polyprotic-acids.md). The next step is to join the carboxyl group of one amino acid to the amino group of another, in *peptide bond and primary structure*. The classes of side chains return in *protein tertiary and quaternary structure*, where they decide which parts of a chain hide from water. The removal of the amino group is part of *amino acid and nitrogen metabolism*. Differences in net charge are what electrophoresis and ion-exchange chromatography use to separate proteins.
