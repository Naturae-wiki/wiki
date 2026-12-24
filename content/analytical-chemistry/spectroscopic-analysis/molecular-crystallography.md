---
id: analytical-chemistry/spectroscopic-analysis/molecular-crystallography
title: "X-ray crystallography of molecules"
summary: "From a crystal to atomic positions, with diffraction data, the phase problem, refinement, and how to judge a published structure."
prerequisites: [condensed-matter-physics/crystal-structure/bragg-and-laue-diffraction, condensed-matter-physics/crystal-structure/structure-factor, general-chemistry/chemical-bonding/valence-bond-theory-and-hybridisation]
tags: [crystallography, x-ray-diffraction, phase-problem, structure-refinement, molecular-structure]
aliases: ["Cristallografia a raggi X", "Diffrazione di raggi X da cristallo singolo"]
references:
  - title: "Chemistry 2e, Lattice Structures in Crystalline Solids"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68773/index.cnxml"
    license: "CC-BY-4.0"
    note: "Bragg equation and the use of a diffractometer to obtain unit cells and distances."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Spectra tell which groups a molecule contains and which atoms are neighbours. A crystal can tell more: the position of every atom, and with it bond lengths, angles and the arrangement in space. The method needs a single crystal, often a few tenths of a millimetre across. Its result is a drawing that looks like a photograph of the molecule. It is not one. It is a model fitted to intensities, and a reader needs to know how it was obtained to know how far to trust it.

## What is measured

X-rays are scattered by electrons. In a crystal the waves from all cells add up in the directions of the [Bragg and Laue conditions](../../condensed-matter-physics/crystal-structure/bragg-and-laue-diffraction.md) and nearly cancel elsewhere. The crystal is rotated in the beam, so that one set of planes after another satisfies the condition, and a detector records the spots, called **reflections**.

Two kinds of information come out.

- **The directions** give the edges and angles of the unit cell, and hence its volume $V$. The symmetry of the pattern and its systematic absences limit the possible *space groups*, the sets of symmetry operations of the crystal.
- **The intensities**, after corrections for geometry, polarisation and absorption, are proportional to $|F_{hkl}|^2$, where $F_{hkl}$ is the [structure factor](../../condensed-matter-physics/crystal-structure/structure-factor.md) of the reflection with integer indices $h,k,l$. They depend on what is inside the cell.

The **resolution** of a data set is the smallest spacing $d_\text{min}$ of the planes measured. From Bragg's law $d_\text{min}=\lambda/(2\sin\theta_\text{max})$, with $\lambda$ the wavelength and $\theta_\text{max}$ the largest Bragg angle. A small number means fine detail.

## From structure factors to electron density

The electron density $\rho(x,y,z)$, in electrons per unit volume, repeats from cell to cell, so it can be written as a Fourier series. With $x,y,z$ in fractions of the cell edges, set

$$
\rho(x,y,z)=\sum_{h'k'l'}C_{h'k'l'}\,e^{2\pi\mathrm i(h'x+k'y+l'z)} .
$$

The structure factor is the sum of the waves scattered by all the electrons of one cell:

$$
F_{hkl}=V\int_0^1\!\!\int_0^1\!\!\int_0^1\rho(x,y,z)\,e^{-2\pi\mathrm i(hx+ky+lz)}\,\dd x\,\dd y\,\dd z .
$$

Insert the series. The integral of $e^{2\pi\mathrm i(h'-h)x}$ over one period is $1$ if $h'=h$ and $0$ otherwise, and the same holds for the other two indices. One term survives, and $F_{hkl}=V\,C_{hkl}$. Therefore

$$
\rho(x,y,z)=\frac1V\sum_{hkl}F_{hkl}\,e^{2\pi\mathrm i(hx+ky+lz)},\qquad F_{hkl}=|F_{hkl}|\,e^{\mathrm i\phi_{hkl}} .
$$

If all $F_{hkl}$ were known, the peaks of $\rho$ would be the atoms. But the intensities give the moduli $|F_{hkl}|$ and not the phases $\phi_{hkl}$. This is the **phase problem**.

![Electron density of a one-dimensional cell with a carbon, a nitrogen and an oxygen atom, summed from the terms with index 0 to 10. Left: with the right phases, three peaks stand at the atomic positions (dashed lines). Right: with the same moduli and all phases set to zero, a large false peak appears at the corners of the cell and the maxima no longer mark the atoms. The vertical scale is the same.](../../../figures/analytical-chemistry/spectroscopic-analysis/phase-problem-in-one-dimension.svg)

The figure shows that the phases matter: the moduli on the right are perfect, and the map is still useless.

## Solving the phase problem

The missing phases can be recovered because we know something about the density before measuring. It is nowhere negative, and it is concentrated in a small number of compact atoms. Most sets of phases violate this.

**Heavy atoms and the Patterson function.** A Fourier series with coefficients $|F_{hkl}|^2$ needs no phases. Its peaks lie at the *vectors between* atoms, with heights roughly proportional to the product of the two atomic numbers. A few heavy atoms dominate the map and can be located. Their calculated phases are a first approximation for all reflections.

**Direct methods.** For strong reflections, the requirement of a density made of positive, separate atoms creates probable relations among phases, for example that $\phi_{h}$ is close to $\phi_{k}+\phi_{h-k}$ when all three are strong ($h$ and $k$ stand here for whole sets of three indices). Trial phases are improved with these relations.

**Iterative methods.** A computer starts from random phases, calculates the map, modifies it to respect what is known, for example by keeping its strongest peaks, calculates new phases, and combines them with the measured moduli. The cycle is repeated until the map settles.

For small molecules with data to about $100\unit{pm}$ or better this step is often automatic. For proteins, with thousands of atoms and usually lower resolution, one uses a similar known structure, or changes in intensity caused by heavy or resonantly scattering atoms.

## Refinement

The first map gives approximate positions. The model is then improved by least squares. Each atom has three coordinates and one or, more often, six **displacement parameters**, which describe how its density is smeared by vibration and by small differences between cells. The programme adjusts them to minimise

$$
\sum_{hkl}w_{hkl}\left(F_\text o^2-F_\text c^2\right)^2,
$$

where $F_\text o^2$ is the observed and $F_\text c^2$ the calculated squared modulus on a common scale, and $w_{hkl}$ is a weight that is larger for more precise data. The agreement is summarised by

$$
R_1=\frac{\sum\big||F_\text o|-|F_\text c|\big|}{\sum|F_\text o|} .
$$

If four reflections have $|F_\text o|=100,50,30,20$ and $|F_\text c|=96,52,29,22$, then $R_1=(4+2+1+2)/200=4.5\%$. Values of a few per cent are common for good crystals of small molecules.

**Hydrogen atoms** are a weak point. Hydrogen has one electron, and in a bond its density is shifted toward the partner. X-ray distances to hydrogen therefore come out shorter than the distance between nuclei. In many structures the hydrogen atoms are placed by calculation and ride on their neighbours. Neutrons, scattered by nuclei, locate them better.

## Worked example: is the problem well posed?

Imagine a compound $\mathrm{C_4H_6O_6}$, $M=150.09\unit{g/mol}$, with an orthorhombic cell of edges $0.600$, $0.800$ and $1.500\unit{nm}$.

**Molecules in the cell.** The volume is $V=0.720\unit{nm^3}=7.20\times10^{-22}\unit{cm^3}$. With $Z$ molecules the density is $ZM/(N_\text AV)$, with $N_\text A$ the Avogadro constant. For $Z=4$ it is $1.38\unit{g/cm^3}$, a reasonable value for such a solid; $Z=2$ and $Z=8$ would give $0.69$ and $2.77\unit{g/cm^3}$, which are not.

**Data.** There is one reciprocal lattice point per volume $1/V$ (in the convention without $2\pi$). The points with $d\ge d_\text{min}$ fill a sphere of radius $1/d_\text{min}$, so their number is about

$$
\frac{4\pi}{3}\frac{V}{d_\text{min}^3}=\frac{4\pi}3\cdot\frac{0.720}{0.080^3}\approx5890
$$

for $d_\text{min}=80\unit{pm}$. In an orthorhombic crystal, reflections that differ in the signs of $h,k,l$ are equivalent (neglecting small resonant effects), so about $5890/8\approx740$ are independent. With molybdenum radiation, $\lambda=71.07\unit{pm}$, they require angles up to $\theta=26.4^\circ$.

**Parameters.** Ten non-hydrogen atoms with nine parameters each make $90$. There are about eight observations for each parameter, so the fit is well overdetermined. At $d_\text{min}=160\unit{pm}$ the data would be eight times fewer, about one per parameter, and the refinement would need extra information on normal bond lengths.

## How to judge a published structure

Look first at the chemistry. Distances and angles should match the [hybridisation](../../general-chemistry/chemical-bonding/valence-bond-theory-and-hybridisation.md) drawn: about $154\unit{pm}$ and angles near $109.5^\circ$ for single bonds between saturated carbon atoms, about $134\unit{pm}$ and $120^\circ$ around a C=C bond. An unusual value is a discovery or an error.

Then read the numbers.

- **Resolution, completeness and data per parameter** limit everything else.
- **$R_1$** measures agreement, not truth. A wrong element or a missed symmetry can still give a modest value.
- **Displacement ellipsoids** that are very large, very small or strongly elongated suggest disorder or a wrongly assigned element.
- **The residual density**, the map of the difference between observed and calculated, should have no large peaks.
- **Standard uncertainties** stand in brackets: $136.2(4)\unit{pm}$ means $136.2\pm0.4\unit{pm}$. Against $138.1(5)\unit{pm}$ the difference is $1.9\unit{pm}$ with an uncertainty $\sqrt{0.4^2+0.5^2}=0.64\unit{pm}$, three times smaller: probably real, not certain.
- **The Flack parameter** concerns chiral crystals. Near $0$, with a small uncertainty, the model has the correct handedness; near $1$ it should be inverted.

The results are archived in a standard file, the CIF, best together with the reflection data, so that others can repeat the refinement.

## Limits and common mistakes

- **Forgetting that the result is an average** over all cells and over the time of the experiment. A group with two orientations appears as two partly occupied positions.
- **Assuming that the crystal represents the sample.** One selected crystal may not be typical of the powder; comparing the measured powder pattern with the calculated one is a test.
- **Transferring the conformation to solution.** Packing and hydrogen bonds in the solid can favour a shape that is not dominant in solution.
- **Expecting to distinguish neighbours in the periodic table easily.** Nitrogen and oxygen differ by one electron, and the chemistry has to help.

## Connections

The method joins the [structure factor](../../condensed-matter-physics/crystal-structure/structure-factor.md) of solid-state physics to molecular geometry, and it tests the predictions of [valence bond theory](../../general-chemistry/chemical-bonding/valence-bond-theory-and-hybridisation.md). When no crystal can be grown, *structure determination from combined spectra* reaches the connectivity by another path.
