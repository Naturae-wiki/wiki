---
id: analytical-chemistry/spectroscopic-analysis/structure-determination
title: "Structure determination from combined spectra"
summary: "A worked strategy that joins mass, infrared and NMR data to find the structure of an unknown organic compound."
prerequisites: [analytical-chemistry/spectroscopic-analysis/carbon-13-and-two-dimensional-nmr, analytical-chemistry/spectroscopic-analysis/infrared-spectroscopy, analytical-chemistry/spectroscopic-analysis/mass-spectrometry, organic-chemistry/structure-of-organic-molecules/structural-isomerism]
tags: [structure-determination, nmr, mass-spectrometry, infrared, isomers]
aliases: ["Determinazione strutturale", "Elucidazione strutturale", "Metodi spettroscopici combinati"]
references:
  - title: "Chemistry 2e, Quantitative Chemical Analysis"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68716/index.cnxml"
    license: "CC-BY-4.0"
    note: "Combustion analysis as the source of elemental composition and empirical formula. The spectral values of the example are not in this source."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A flask holds a colourless liquid that nobody has labelled. No single instrument prints its structure. Each answers a different question: mass spectrometry gives the formula, infrared the functional groups, NMR the fragments and how they are joined. The skill lies in asking the questions in a useful order, and in letting each answer rule out as many candidates as possible.

## Structure determination as elimination

Think of the set of all molecules as a long list. The molecular formula cuts it to a finite one, the set of [structural isomers](../../organic-chemistry/structure-of-organic-molecules/structural-isomerism.md) of that formula. Every spectrum then crosses out the isomers that contradict it. The work is finished when one candidate is left *and* it explains every important feature of the data. Both conditions matter. A structure that fits most of the spectrum but leaves one strong signal unexplained is probably wrong, or the sample is not pure.

A practical order is the following.

1. **Formula**, from an exact mass or from elemental analysis with a molecular mass.
2. **Degree of unsaturation**, from the formula alone.
3. **Functional groups**, from the infrared spectrum and the shifts of $\mathrm{^{13}C}$.
4. **Fragments**, from the areas, shifts and splittings of the proton signals.
5. **Assembly**, from two-dimensional NMR and from the fragments in the mass spectrum.
6. **Test** of the proposal against all data, and against the isomers most like it.

## Counting rings and multiple bonds

Let a molecule contain $C$ carbon, $H$ hydrogen, $N$ nitrogen and $X$ halogen atoms, with the usual valences $4$, $3$, $1$ and $1$ for C, N, H and X, and any number of divalent oxygen atoms. Count the bonds. Each bond uses one valence at both ends, so the number of bonds, a double bond counting as two, is

$$
B=\tfrac12(4C+3N+H+X+2O),
$$

where $O$ is the number of oxygen atoms. To join $n=C+N+H+X+O$ atoms in one molecule without rings and with single bonds one needs $n-1$ bonds. Every further bond closes a ring or raises the order of a bond. The **degree of unsaturation** is the excess:

$$
U=B-(n-1)=C+1+\frac{N-H-X}{2}.
$$

Oxygen has cancelled. As a check, benzene, $\mathrm{C_6H_6}$, gives $U=7-3=4$: one ring and three double bonds in a Kekulé structure. A saturated open chain, $\mathrm{C_nH_{2n+2}}$, gives $0$. The formula counts by valence, so a nitro group or a five-valent phosphorus atom needs care.

## Worked example: the evidence

The data below are typical values for the compound that will emerge, rounded, and not a transcription of a particular published spectrum.

- **Elemental analysis:** $58.8\,\%$ carbon, $9.9\,\%$ hydrogen; no nitrogen, sulfur or halogen is found, and the rest, $31.3\,\%$, is taken as oxygen.
- **Mass spectrum:** molecular ion at $m/z=102$; prominent fragments at $57$ and $29$.
- **Infrared:** a strong band near $1740\unit{cm^{-1}}$, strong bands near $1200\unit{cm^{-1}}$, and no broad band between $3600$ and $2500\unit{cm^{-1}}$ other than C–H stretches just below $3000\unit{cm^{-1}}$.
- **Proton NMR** (in $\mathrm{CDCl_3}$): the four signals of the table.
- **Carbon-13 NMR:** five lines, near $174$, $60$, $28$, $14$ and $9$ ppm.

| $\delta_\mathrm H$ (ppm) | Relative area | Splitting |
|---|---|---|
| 4.12 | 2 | quartet |
| 2.32 | 2 | quartet |
| 1.26 | 3 | triplet |
| 1.14 | 3 | triplet |

## Worked example: the reasoning

**Formula.** In $100\unit g$ there are $58.8/12.011=4.90\unit{mol}$ of C, $9.9/1.008=9.82\unit{mol}$ of H and $31.3/15.999=1.96\unit{mol}$ of O. The ratio is $2.50:5.02:1$, that is $\mathrm{C_5H_{10}O_2}$, of mass $102$. The molecular ion confirms that the formula is not a multiple.

**Unsaturation.** $U=5+1-10/2=1$: one ring or one double bond, and no more.

**Functional group.** The band at $1740\unit{cm^{-1}}$ is a carbonyl stretch, and it uses up the single unsaturation. There is no ring and no C=C bond. The absence of a broad O–H band excludes a carboxylic acid and an alcohol. The $\mathrm{^{13}C}$ line near $174$ ppm agrees: ketones and aldehydes absorb much higher, near $200$ ppm, and esters around $170$. With two oxygen atoms and strong C–O absorption, the compound is an ester.

**Candidates.** Nine structural isomers of $\mathrm{C_5H_{10}O_2}$ are esters: four butyl methanoates, two propyl ethanoates, ethyl propanoate, methyl butanoate and methyl 2-methylpropanoate.

**Fragments.** The areas $2:2:3:3$ add up to $10$, the number of hydrogen atoms, so nothing is missing. A triplet of area 3 with a quartet of area 2 is the pattern of an isolated ethyl group, and here it occurs twice. The quartet at $4.12$ ppm belongs to a $\mathrm{CH_2}$ bound to oxygen. The one at $2.32$ ppm belongs to a $\mathrm{CH_2}$ next to a carbonyl group. Which triplet goes with which quartet can be read from a COSY experiment, or from equal couplings if they are measured precisely enough.

**Assembly.** Two ethyl groups and $\mathrm{CO_2}$ account for all the atoms: $2\,\mathrm{C_2H_5}+\mathrm{CO_2}=\mathrm{C_5H_{10}O_2}$. One ethyl is on oxygen, the other on the carbonyl carbon. The only such ester is ethyl propanoate, $\mathrm{CH_3CH_2COOCH_2CH_3}$.

![Ethyl propanoate with the proton and carbon shifts of each position in parts per million. The two curved arrows are long-range correlations of an HMBC spectrum: protons of the group on oxygen and protons of the methyl group at the other end both point to the carbonyl carbon, so the carbonyl lies between the two ethyl groups. The dashed line marks the bond whose cleavage leaves the acylium ion of mass-to-charge ratio 57.](../../../figures/analytical-chemistry/spectroscopic-analysis/ethyl-propanoate-evidence.svg)

## Testing the proposal

**Mass fragments.** Loss of the $\mathrm{OC_2H_5}$ radical, $45\unit u$, from the molecular ion leaves $\mathrm{C_2H_5CO^+}$ at $102-45=57$. Loss of CO, $28\unit u$, from this gives $\mathrm{C_2H_5^+}$ at $29$. Both are observed. A nominal mass of $57$ could also be $\mathrm{C_4H_9^+}$; an instrument of high resolution separates the two, at $57.033$ and $57.070$.

**Correlations.** The HMBC experiment connects protons with carbon atoms two or three bonds away. The protons at $4.12$ ppm, whose shift places them on a carbon bound to oxygen, reach the carbonyl carbon over three bonds, through that oxygen. This is direct evidence for the ester link, because it crosses an atom that carries no hydrogen.

**The nearest rivals.** Methyl butanoate also has formula, carbonyl band and five carbon lines in common with our compound. But its methoxy group would give a singlet of area 3 near $3.7$ ppm, and no quartet near $4.1$. Propyl ethanoate would show a singlet of area 3 near $2.0$ ppm and a triplet near $4.0$. The esters differ little in the infrared and clearly in the proton spectrum. This is why the last steps rely on NMR.

## Common mistakes and limits

- **Deciding too early.** The first structure that fits the infrared spectrum is rarely the only one. Write down the isomers and reject them by a stated reason.
- **Trusting the highest peak in the mass spectrum as the molecular ion.** With electron ionisation it can be weak or absent. A soft ionisation method, or agreement with the elemental analysis, protects from this error.
- **Taking areas as absolute numbers.** They are ratios. Areas $1:1$ may mean $3:3$ or $2:2$; the formula decides.
- **Expecting one signal for each atom.** Equivalent atoms coincide, and fewer lines than atoms is a hint of symmetry.
- **Forgetting solvents and water.** Residual signals are common in proton spectra and belong to no fragment.
- **Overlooking stereochemistry.** Enantiomers give identical spectra of all these kinds in an achiral environment. The method gives connectivity, and coupling constants or NOE data may give relative configuration; the absolute one needs other evidence.

For larger molecules the signals overlap and the number of isomers grows enormously. The logic is the same, but two-dimensional spectra carry most of the weight, and comparison with an authentic sample or a crystal structure is a valuable final test.

## Connections

The page uses together [mass spectrometry](mass-spectrometry.md), [infrared spectroscopy](infrared-spectroscopy.md) and [carbon-13 and two-dimensional NMR](carbon-13-and-two-dimensional-nmr.md), on the finite list provided by [structural isomerism](../../organic-chemistry/structure-of-organic-molecules/structural-isomerism.md). When crystals are available, *X-ray crystallography of molecules* gives the arrangement in space as well.
