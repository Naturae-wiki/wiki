---
id: biochemistry/biomolecules/peptide-bond-and-primary-structure
title: "Peptide bond and primary structure"
summary: "The planar amide link between amino acids, the direction of a chain, and how sequences are determined."
prerequisites: [biochemistry/biomolecules/amino-acids, general-chemistry/chemical-bonding/formal-charge-and-resonance]
tags: [peptide-bond, primary-structure, protein-sequencing, resonance, mass-spectrometry]
aliases: ["Legame peptidico", "Struttura primaria delle proteine"]
references:
  - title: "Chemistry 2e, Amines and Amides"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68849/index.cnxml"
    license: "CC-BY-4.0"
    note: "Amide formation from a carboxylic acid and an amine with loss of water; amino acids linked by peptide bonds into proteins."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A protein is written the way a word is: letters from a fixed alphabet, one after another, read in one direction. The letters are [amino acids](amino-acids.md), and the join between two neighbours is always the same small group of atoms, the peptide bond. The order of the letters is the **primary structure** of the protein.

The join is more than a hinge. The electrons of the peptide bond are shared over three atoms, which makes the link flat and stiff. A protein chain is therefore best pictured as a series of rigid plates connected at the corners, and this picture is the starting point for everything about how the chain folds.

## Joining two amino acids

When the carboxyl group of one amino acid is joined to the amino group of the next, one molecule of water is lost:

$$
\mathrm{H_3N^+{-}CHR_1{-}COO^- + H_3N^+{-}CHR_2{-}COO^- \rightarrow H_3N^+{-}CHR_1{-}CO{-}NH{-}CHR_2{-}COO^- + H_2O}
$$

The new $\mathrm{CO{-}NH}$ link is an amide; between α-amino acids it is called a **peptide bond**. What remains of each amino acid in the chain is a **residue**, $\mathrm{{-}NH{-}CHR{-}CO{-}}$. A chain of $n$ residues has $n-1$ peptide bonds, if it is linear.

In dilute aqueous solution the equilibrium of this reaction lies on the side of the separate amino acids. Cells therefore do not simply mix the two: they first convert the carboxyl group into a more reactive ester, at the expense of ATP, and the ribosome then joins the pieces. The reverse reaction, hydrolysis, is favourable but very slow in neutral water without a catalyst. Proteins last because the barrier is high, not because they are at equilibrium.

## Why the link is planar

The peptide bond has two important [resonance forms](../../general-chemistry/chemical-bonding/formal-charge-and-resonance.md). In the first, carbon is doubly bonded to oxygen and nitrogen keeps its lone pair. In the second, the lone pair has moved into a $\mathrm{C{=}N}$ double bond and oxygen carries the negative charge:

![Two resonance forms of a trans peptide bond. In the left form curved arrows move the lone pair of nitrogen into the bond to carbon and the pair of the C=O bond onto oxygen. The right form has a C=N double bond, a positive nitrogen and a negative oxygen. The six atoms in each frame are coplanar.](../../../figures/biochemistry/biomolecules/peptide-bond-resonance.svg)

The real structure is a single one, between the two drawings. The form without formal charges has the larger weight, but the other contributes enough to have visible effects:

- **Length.** The C–N bond measures about $133\unit{pm}$, shorter than the bond from nitrogen to $\mathrm{C_\alpha}$, about $146\unit{pm}$, which is a normal single bond.
- **Planarity.** The π overlap is lost if the bond is twisted by $90^\circ$. Six atoms stay close to one plane: $\mathrm{C_\alpha}$, C and O of one residue, and N, H and $\mathrm{C_\alpha}$ of the next.
- **No basic nitrogen.** The lone pair is engaged, so in water near pH 7 the peptide nitrogen is not protonated and the backbone link carries no net charge.
- **Polarity.** Oxygen is a good acceptor of hydrogen bonds and the N–H group a good donor.

Small departures from planarity, by some degrees, are common in real proteins.

## Trans and cis

A flat link can have the two $\mathrm{C_\alpha}$ atoms on opposite sides of the C–N bond (**trans**, torsion angle $\omega \approx 180^\circ$) or on the same side (**cis**, $\omega \approx 0^\circ$). The distance between the $\mathrm{C_\alpha}$ atoms follows from the geometry of the plate. Take bonds of 152.5, 133 and $146\unit{pm}$ and angles of $117^\circ$ at C and $122^\circ$ at N. With C at the origin and N on the $x$ axis, the coordinates give

$$
d_\text{trans} \approx 382\unit{pm}, \qquad d_\text{cis} \approx 280\unit{pm}
$$

In the cis form the groups on the two $\mathrm{C_\alpha}$ atoms are crowded together, so trans is strongly preferred. Published surveys of protein structures (figures quoted by Exarchos and co-workers, [BMC Bioinformatics 2011, 12, 142](https://doi.org/10.1186/1471-2105-12-142)) find cis in only $0.03\%$ of the bonds that do not precede proline. When the next residue is proline, the figure rises to $5.2\%$: the ring of proline puts a carbon atom on the nitrogen where other residues have hydrogen, and the trans form is crowded too.

If, as a rough estimate, these fractions are treated as equilibrium populations at $298\unit{K}$, then for the change trans → cis $\Delta G^\circ = RT\ln(x_\text{trans}/x_\text{cis})$ gives

$$
\begin{aligned}
\text{before proline:}\quad & 2.479\unit{kJ/mol}\times\ln\frac{0.948}{0.052} = 7.2\unit{kJ/mol}\\
\text{other residues:}\quad & 2.479\unit{kJ/mol}\times\ln\frac{0.9997}{0.0003} = 20\unit{kJ/mol}
\end{aligned}
$$

These are effective values, since the rest of the fold also influences the choice.

## Direction of the chain

The two ends of a linear chain are different. One residue has a free amino group, the **N-terminus**; the other a free carboxyl group, the **C-terminus**. By convention sequences are written and numbered from N to C, which is also the direction in which ribosomes build them. Gly-Ala and Ala-Gly are therefore two different compounds, constitutional isomers with the same formula.

The number of possible sequences grows quickly. With 20 choices at each position there are $20^n$ chains of length $n$: 3.2 million for $n = 5$, and about $1.3\times10^{130}$ for $n = 100$. Natural proteins are a tiny sample of these.

## Reading a sequence

**Edman degradation.** A reagent, phenyl isothiocyanate, binds to the free amino group. In anhydrous acid the first residue is then cut off as a cyclic derivative, while the other peptide bonds survive. The derivative is identified and the cycle starts again on the shortened chain. The limit is the yield. If each cycle succeeds with probability 0.98, the fraction of chains still in step after 50 cycles is $0.98^{50} = 0.36$, and the signal of the wrong residues grows. Long proteins must first be cut into shorter, overlapping peptides.

**Tandem mass spectrometry.** A protonated peptide is selected by mass and broken by collisions, mostly at one of its peptide bonds. The fragments that contain the C-terminus are called $y$ ions. Successive members of the series differ by exactly one residue, so the *differences* spell the sequence. For the peptide Gly-Ala-Phe-Ser-Lys the singly charged ions computed from monoisotopic masses are:

| Ion | Residues contained | $m/z$ | Difference |
|---|---|---|---|
| $y_1$ | K | 147.11 | |
| $y_2$ | SK | 234.14 | 87.03 (Ser) |
| $y_3$ | FSK | 381.21 | 147.07 (Phe) |
| $y_4$ | AFSK | 452.25 | 71.04 (Ala) |
| whole, $\mathrm{[M+H]^+}$ | GAFSK | 509.27 | 57.02 (Gly) |

**DNA sequencing.** Most known protein sequences were not read from the protein at all, but translated from the sequence of its gene. The direct methods remain necessary to see what happens later, such as cutting of the chain or chemical modification of side chains.

## Common mistakes and limits

- **"The peptide bond rotates freely."** Of the three backbone bonds of a residue, it is the other two, N–$\mathrm{C_\alpha}$ and $\mathrm{C_\alpha}$–C, that act as swivels.
- **Adding the masses of free amino acids.** Each peptide bond costs one water, about $18.02\unit{g/mol}$. The mass of a linear chain is the sum of the residues plus one water.
- **Confusing leucine and isoleucine in a spectrum.** They are isomers with equal residue mass, so the differences above cannot separate them.
- **Taking the sequence as the whole covalent structure.** Disulfide bridges and modifications must be specified too.

## Connections

The page uses the zwitterions and side chains of [amino acids](amino-acids.md) and the weighting of [resonance forms](../../general-chemistry/chemical-bonding/formal-charge-and-resonance.md). The rigid plates, their two swivels, and the donor and acceptor on each of them are the ingredients of *protein secondary structure*. The chemistry of amides in general belongs to *nucleophilic acyl substitution*, and the way a cell reads the order of residues from a messenger RNA to *genetic code and translation*.
