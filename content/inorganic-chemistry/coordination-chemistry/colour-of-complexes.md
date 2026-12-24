---
id: inorganic-chemistry/coordination-chemistry/colour-of-complexes
title: "Colour and electronic spectra of complexes"
summary: "The d-d and charge-transfer transitions that colour complexes, their selection rules and intensities, and the splitting read from a spectrum."
prerequisites: [inorganic-chemistry/coordination-chemistry/crystal-field-theory, analytical-chemistry/spectroscopic-analysis/beer-lambert-law]
tags: [inorganic-chemistry, coordination-compounds, electronic-spectra, charge-transfer, selection-rules, colour]
aliases: ["Colore dei complessi", "Spettri elettronici dei complessi", "Transizioni d-d e a trasferimento di carica"]
references:
  - title: "Transition metal"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Transition_metal"
    license: "CC-BY-SA-4.0"
    note: "Ligand-to-metal and metal-to-ligand transitions with examples, Laporte rule and vibronic coupling, d-d absorptivities 5 to 500, about 0.04 L/(mol cm) for hexaaquamanganese(II)."
  - title: "Chemistry 2e, Spectroscopic and Magnetic Properties of Coordination Compounds"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68844/index.cnxml"
    license: "CC-BY-4.0"
    note: "Complementary colours, band of hexaaquatitanium(III) from 450 to 600 nm with maximum at 499 nm, colourless d10 copper(I) complexes."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Dissolve a manganese(II) salt in water and the solution looks almost colourless, unless it is very concentrated. Dissolve a pinch of permanganate, and a whole jug turns purple. Both contain manganese surrounded by oxygen atoms. Both absorb visible light. The difference is in how *likely* each ion is to absorb a photon that passes by, and it is a factor of many thousands.

A spectrum of a complex therefore holds two kinds of information. The **position** of a band gives the energy of a transition, and from it the splitting $\Delta_o$ of [crystal field theory](crystal-field-theory.md). The **height** of the band tells what kind of transition it is.

## From absorption to colour

A solution looks coloured when it removes part of the visible spectrum, roughly $400$ to $750\unit{nm}$, and lets the rest through. The eye sees the complement of what is missing. The ion $\mathrm{[Ti(H_2O)_6]^{3+}}$ absorbs from about $450$ to $600\unit{nm}$, blue to orange; violet and red pass, and the solution is purple.

How much light is removed is described by the [Beer-Lambert law](../../analytical-chemistry/spectroscopic-analysis/beer-lambert-law.md),

$$
A=\varepsilon\,c\,l ,
$$

with $A$ the absorbance (a pure number), $c$ the concentration in $\mathrm{mol/L}$, $l$ the path in $\mathrm{cm}$ and $\varepsilon$ the **molar absorption coefficient** in $\mathrm{L/(mol\,cm)}$. The value of $\varepsilon$ at the top of a band is the usual measure of its strength.

The position is given as a wavelength $\lambda$ or as a wavenumber $\tilde\nu=1/\lambda$. Only the second is proportional to energy: $E=N_\mathrm Ahc\,\tilde\nu$ per mole, and $1000\unit{cm^{-1}}$ corresponds to $11.96\unit{kJ/mol}$.

## Two families of transitions

**d–d transitions.** An electron moves from one d level to another, in an octahedron from $t_{2g}$ to $e_g$. It stays on the metal. The energy depends directly on $\Delta_o$, so it changes with the ligand and with the oxidation state. At least one d electron and one vacancy in the d shell are needed. Ions with $\mathrm{d^0}$ or $\mathrm{d^{10}}$ have no such bands, and for this reason many complexes of copper(I) and zinc(II) are colourless.

**Charge-transfer transitions.** An electron moves between the metal and a ligand.

- *Ligand to metal* (LMCT): from a filled ligand orbital to an empty or half-empty metal orbital. It needs little energy when the metal is in a high oxidation state, hungry for electrons. In permanganate, $\mathrm{MnO_4^-}$, and chromate, $\mathrm{CrO_4^{2-}}$, the metal is $\mathrm{d^0}$ and has no d electron to excite. Their intense colours come from electrons that move from oxygen to the metal.
- *Metal to ligand* (MLCT): from a filled metal orbital to an empty $\pi^*$ orbital of the ligand. It is favoured by a metal in a low oxidation state and a ligand that is easily reduced, such as 2,2'-bipyridine. The red colour of its iron(II) complex has this origin.

![Left: the three types of transition on a schematic orbital diagram, drawn as arrows from ligand to metal, between metal d levels, and from metal to empty ligand orbitals. Right: energies of the triplet states of an octahedral ion with eight d electrons against the splitting, computed for a repulsion parameter of 893 per centimetre. Three arrows at a splitting of 8600 per centimetre, drawn slightly apart, are the three bands of the worked example.](../../../figures/inorganic-chemistry/coordination-chemistry/transitions-and-d8-levels.svg)

## Selection rules and where they come from

For a transition from state $\psi_i$ to $\psi_f$, the strength of absorption is proportional to the square of the **transition dipole moment**

$$
\vec\mu_{fi}=\int\psi_f^*\,\hat{\vec\mu}\,\psi_i\,\dd\tau ,\qquad \hat{\vec\mu}=-e\sum_k\vec r_k ,
$$

where the sum runs over the electrons and $\dd\tau$ stands for integration over all their coordinates. Two rules say when it is zero.

**Spin rule.** The operator $\hat{\vec\mu}$ contains positions, not spins. If the total spin of the two states is different, the spin parts are orthogonal and the integral vanishes. *Transitions that change the number of unpaired electrons are forbidden.*

**Laporte rule.** Take a complex with a centre of inversion, and replace every $\vec r$ by $-\vec r$. The integral over all space does not change its value. The integrand does change: all d orbitals are even (they contain products of two coordinates), so $\psi_i$ and $\psi_f$ keep their sign, while $\hat{\vec\mu}$ is odd. The integral equals its own opposite, so it is zero. *In a centrosymmetric complex, d–d transitions are forbidden.*

And yet these bands are seen, weakly, because neither rule is exact.

- **Vibrations** move the atoms, and some of them destroy the centre of inversion for an instant. In the distorted complex the d orbitals contain a little $p$ character, and the integral is no longer zero. This is **vibronic coupling**.
- **Spin-orbit coupling** mixes states of different spin slightly. The spin rule is broken a little, and more for heavy metals.
- **No centre to begin with.** A tetrahedron has none, so tetrahedral complexes absorb more strongly than octahedral ones. The deep blue of the ion $\mathrm{[CoCl_4]^{2-}}$, against the pale pink of $\mathrm{[Co(H_2O)_6]^{2+}}$, is the familiar case.

Charge-transfer transitions between orbitals of opposite parity and equal spin suffer from neither ban. They also displace the electron over a whole bond length, which makes $\vec\mu_{fi}$ large.

| Transition | Example | Typical $\varepsilon$ in $\mathrm{L/(mol\,cm)}$ |
|---|---|---|
| d–d, both rules against | $\mathrm{[Mn(H_2O)_6]^{2+}}$ | about 0.04 |
| d–d, spin allowed | most octahedral and tetrahedral ions | 5 to 500, higher end without a centre |
| charge transfer, allowed | $\mathrm{MnO_4^-}$ | thousands or more |

High-spin manganese(II) explains the opening of the page. It has one electron in each d orbital, all parallel. Any d–d jump must pair two of them, so every d–d transition is forbidden twice.

## Reading the splitting from a spectrum

**One d electron.** For $\mathrm{[Ti(H_2O)_6]^{3+}}$ the band *is* the splitting: $499\unit{nm}$ corresponds to $20\,000\unit{cm^{-1}}$, or $240\unit{kJ/mol}$.

**Several d electrons.** The electrons also repel each other, and how much they do depends on which orbitals they occupy. An ion can then have more bands than the single gap suggests. For octahedral $\mathrm{d^3}$ and $\mathrm{d^8}$ there are three spin-allowed bands. Their states carry symbols such as $^3T_{2g}$, in which the superscript is $2S+1$, with $S$ the total spin ($S=1$ for two unpaired electrons), and the letter gives the degeneracy ($A$ one, $T$ three). With the ground state $^3A_{2g}$ of $\mathrm{d^8}$ as zero, the energies are

$$
E_1=\Delta_o,\qquad
E_{2,3}=\tfrac12\left[15B+3\Delta_o\mp\sqrt{225B^2+\Delta_o^2-18B\Delta_o}\right].
$$

Here $B$, the **Racah parameter**, is an energy that measures the repulsion between d electrons. The last two come from two states of the same symmetry that mix, which is why a square root appears, as in any two-level problem. The figure shows the three curves. The general charts of this kind are called *Tanabe-Sugano diagrams*.

The first band gives the splitting at once. The other two give $B$: adding them removes the root, $E_2+E_3=15B+3\Delta_o$.

**Worked example.** A green solution of an octahedral $\mathrm{d^8}$ ion has bands at $1163$, $719$ and $395\unit{nm}$ (invented data, of the size found for nickel(II) in water). In wavenumbers they are $8600$, $13\,900$ and $25\,300\unit{cm^{-1}}$. Then

$$
\Delta_o=8600\unit{cm^{-1}}=103\unit{kJ/mol},\qquad
B=\frac{13\,900+25\,300-3\times8600}{15}=893\unit{cm^{-1}} .
$$

*Check.* We have used three data to find two numbers, so one test is left. Putting $\Delta_o$ and $B$ back into the formula gives $E_2=14\,230$ and $E_3=24\,970\unit{cm^{-1}}$. Both are within $3\%$ of the data, so the assignment is reasonable. The colour also fits: the ion absorbs in the red and in the violet and lets green through.

In complexes $B$ is smaller than in the free ion. The d electrons repel each other less because they have more room: their orbitals extend partly onto the ligands. This is evidence of covalent bonding that comes straight from a spectrum.

## Intensity in numbers

What concentration gives an absorbance of $0.5$ in a $1\unit{cm}$ cell? From $c=A/(\varepsilon l)$:

- $\varepsilon=5$, a weak d–d band: $c=0.10\unit{mol/L}$;
- $\varepsilon=0.04$, a doubly forbidden band: $c=12.5\unit{mol/L}$, more than one can dissolve in practice;
- $\varepsilon=2500$, a charge-transfer band: $c=2\times10^{-4}\unit{mol/L}$.

This explains the pale manganese(II) and the purple jug. It also says how to classify an unknown band: first find $\varepsilon$, then discuss the energy.

**A test of vibronic coupling.** If vibrations give the band its strength, more vibration should mean more strength. For an oscillator of wavenumber $\tilde\nu_v$ the mean square displacement is proportional to $\coth(hc\tilde\nu_v/2k_\mathrm BT)$, with $k_\mathrm B$ the Boltzmann constant. For $\tilde\nu_v=200\unit{cm^{-1}}$ at $298\unit{K}$ the argument is $0.483$ and the factor $2.23$; near $0\unit{K}$ it is $1$. So the band should lose about half of its area on cooling, but not disappear, because the zero-point motion remains. A decrease on cooling is a recognised sign of a Laporte-forbidden band.

## Common mistakes and limits

- **Matching the colour seen with the light absorbed.** They are complementary. A complex that looks green absorbs red, and often violet too.
- **Converting widths or differences in nanometres.** Energies add in wavenumbers, not in wavelengths.
- **Explaining every colour with d electrons.** Permanganate and chromate have none.
- **Reading "forbidden" as "absent".** It means weak.
- **Taking any first band as $\Delta_o$.** This holds for high-spin $\mathrm{d^1}$, $\mathrm{d^3}$, $\mathrm{d^4}$, $\mathrm{d^6}$, $\mathrm{d^8}$ and $\mathrm{d^9}$ octahedral ions. For $\mathrm{d^2}$ and high-spin $\mathrm{d^7}$ the first band is not exactly the splitting, because the ground state too is shifted by mixing.
- **Expecting lines.** Bands are thousands of $\mathrm{cm^{-1}}$ wide. The bonds vibrate, and $\Delta_o$ depends strongly on distance: with the $a^{-5}$ law, a change of $2\%$ in the bond length $a$ changes it by $10\%$.

## Connections

The page uses the splitting of [crystal field theory](crystal-field-theory.md) and the [Beer-Lambert law](../../analytical-chemistry/spectroscopic-analysis/beer-lambert-law.md). *Ligand field theory* supplies the ligand orbitals needed for charge transfer, and *molecular symmetry in chemistry* generalises the parity argument. The *Jahn-Teller effect* explains why the bands of titanium(III) and copper(II) are broad and lopsided, and *magnetism of complexes* tests the same electron configurations by another route.
