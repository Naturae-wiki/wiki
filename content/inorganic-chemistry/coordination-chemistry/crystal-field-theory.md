---
id: inorganic-chemistry/coordination-chemistry/crystal-field-theory
title: "Crystal field theory"
summary: "How ligands split the d orbitals of a metal ion, high-spin and low-spin configurations, and the crystal field stabilisation energy."
prerequisites: [inorganic-chemistry/coordination-chemistry/coordination-compounds, general-chemistry/atoms-and-amounts/valence-electrons-and-electron-configurations]
tags: [inorganic-chemistry, coordination-compounds, crystal-field, d-orbitals, high-spin, low-spin]
aliases: ["Teoria del campo cristallino", "Energia di stabilizzazione del campo cristallino", "Alto spin e basso spin"]
references:
  - title: "Chemistry 2e, Spectroscopic and Magnetic Properties of Coordination Compounds"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68844/index.cnxml"
    license: "CC-BY-4.0"
    note: "Splitting in octahedral and tetrahedral fields, spectrochemical series, high and low spin, absorption maximum of hexaaquatitanium(III) at 499 nm."
  - title: "Crystal field theory"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Crystal_field_theory"
    license: "CC-BY-SA-4.0"
    note: "Work of Bethe (1929) and Van Vleck, spectrochemical series, effect of the oxidation state, ratio 4/9, stabilisation 2/5 and 3/5 of the splitting."
  - title: "Chemistry 2e, Standard Thermodynamic Properties for Selected Substances"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68865/index.cnxml"
    license: "CC-BY-4.0"
    note: "Enthalpies of formation of the aqueous ions of Mn, Fe, Co, Ni, Cu and Zn used in the test with hydration."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Iron(II) has six d electrons. In $\mathrm{[Fe(H_2O)_6]^{2+}}$ four of them are unpaired and the ion is attracted by a magnet. In $\mathrm{[Fe(CN)_6]^{4-}}$ all are paired and the attraction is gone. The metal, its charge and the octahedral shape are the same. What the ligands have changed is the energy of the d orbitals relative to one another.

In a free ion the five 3d orbitals have equal energy. Bring six ligands near, each presenting negative charge to the metal. The energy of every d electron rises, but not equally: an electron in an orbital that points at the ligands is repelled more than one in an orbital that points between them. **Crystal field theory** follows this idea and no other. It treats the ligands as point charges and asks what they do to the d electrons. The approach was started by Hans Bethe in 1929 for ions in crystals, hence the name.

## The octahedral splitting

Put the metal at the origin and the six ligands on the axes, at distance $a$. The five d orbitals fall into two sets.

- $d_{z^2}$ and $d_{x^2-y^2}$ have their lobes *along* the axes, toward the ligands. They are called the $e_g$ set.
- $d_{xy}$, $d_{xz}$ and $d_{yz}$ have their lobes *between* the axes. They are the $t_{2g}$ set.

The labels come from the symmetry of the octahedron; the number of orbitals in the sets is two and three. The $e_g$ electrons end at higher energy, and the gap is the **octahedral splitting** $\Delta_o$ (also written $10Dq$). It is an energy per electron, usually quoted per mole in $\mathrm{kJ/mol}$ or as a wavenumber in $\mathrm{cm^{-1}}$, with $1000\unit{cm^{-1}} = 11.96\unit{kJ/mol}$.

**Where the two levels lie.** Imagine first that the charge of the ligands is spread evenly over a sphere. All five orbitals rise by the same amount, to a mean level that we take as zero. Concentrating the charge on the six points of the octahedron redistributes the energy but, to first order, does not change the sum over the five orbitals:

$$
3E_t + 2E_e = 0, \qquad E_e - E_t = \Delta_o .
$$

Substituting $E_e = E_t+\Delta_o$ gives $5E_t = -2\Delta_o$, so

$$
E_t = -\tfrac25\Delta_o, \qquad E_e = +\tfrac35\Delta_o .
$$

**How big is it?** For six point charges $-Ze$ the electrostatic calculation gives

$$
\Delta_o = \frac53\,\frac{Ze^2}{4\pi\varepsilon_0}\,\frac{\langle r^4\rangle}{a^5},
$$

where $\varepsilon_0$ is the electric constant and $\langle r^4\rangle$ the mean fourth power of the distance of the d electron from the nucleus. The dimensions are those of $e^2/(4\pi\varepsilon_0 a)$, an energy, as they should be. The formula shows a strong dependence on distance. Its numerical values are poor, and in practice $\Delta_o$ is measured, usually from the light the complex absorbs.

## What makes the splitting large or small

- **The ligand.** Ligands can be put in an order of increasing $\Delta_o$ that is nearly the same for all metals, the **spectrochemical series**:

$$
\mathrm{I^- < Br^- < Cl^- < F^- < H_2O < NH_3 < en < NO_2^- < CN^- < CO}
$$

- **The charge of the metal.** Going from $+2$ to $+3$ pulls the ligands closer and increases the splitting.
- **The row.** For the same group, charge and ligands, $\Delta_o$ increases clearly from 3d to 4d to 5d.

The ligands on the left are called *weak-field*, those on the right *strong-field*.

## High spin or low spin

Fill the levels with the $n$ d electrons of the ion. One, two or three electrons go into $t_{2g}$ with parallel spins, by Hund's rule. The fourth has a choice. It can enter $e_g$ and pay $\Delta_o$, or pair with an electron in $t_{2g}$ and pay the **pairing energy** $P$, the cost of the extra repulsion and of the lost exchange stabilisation.

![Left: an octahedral ion with six d electrons. For a small splitting the electrons occupy both sets, with four unpaired; for a large splitting all six pair in the lower set. Right: crystal field stabilisation in units of the splitting against the number of d electrons. The high-spin curve has two humps, at 3 and 8; the low-spin branch, dashed, peaks at 6. Squares: hydration data of iron(II), cobalt(II), nickel(II) and copper(II), scaled by one common factor, follow the second hump.](../../../figures/inorganic-chemistry/coordination-chemistry/crystal-field-splitting-and-stabilisation.svg)

- If $\Delta_o < P$ the electrons spread out: **high spin**.
- If $\Delta_o > P$ they pair in $t_{2g}$: **low spin**.

The comparison is the same for all four configurations in which the choice exists, $\mathrm{d^4}$ to $\mathrm{d^7}$. For $\mathrm{d^6}$, low spin moves *two* electrons down and creates *two* more pairs, so it costs $2P$ and gains $2\Delta_o$. For $\mathrm{d^1}$ to $\mathrm{d^3}$ and $\mathrm{d^8}$ to $\mathrm{d^{10}}$ there is only one arrangement of lowest energy.

| | $\mathrm{d^4}$ | $\mathrm{d^5}$ | $\mathrm{d^6}$ | $\mathrm{d^7}$ |
|---|---|---|---|---|
| high spin | $t_{2g}^3e_g^1$ | $t_{2g}^3e_g^2$ | $t_{2g}^4e_g^2$ | $t_{2g}^5e_g^2$ |
| unpaired | 4 | 5 | 4 | 3 |
| low spin | $t_{2g}^4$ | $t_{2g}^5$ | $t_{2g}^6$ | $t_{2g}^6e_g^1$ |
| unpaired | 2 | 1 | 0 | 1 |

## Crystal field stabilisation energy

The **crystal field stabilisation energy** (CFSE) is the energy gained with respect to the mean level. With $n_t$ electrons in $t_{2g}$ and $n_e$ in $e_g$,

$$
\mathrm{CFSE} = \left(\tfrac25\,n_t - \tfrac35\,n_e\right)\Delta_o ,
$$

here counted positive when the complex is stabilised (many books give it the opposite sign). When two configurations with different numbers of pairs are compared, $P$ must be added for each extra pair.

For high spin the CFSE is $0$ for $\mathrm{d^0}$, $\mathrm{d^5}$ and $\mathrm{d^{10}}$, where the five orbitals are equally occupied, and $\tfrac65\Delta_o$ for $\mathrm{d^3}$ and $\mathrm{d^8}$. The result is the two-humped curve of the figure.

## Other geometries

**Tetrahedral.** Four ligands sit on alternate corners of a cube around the metal, and none lies on an axis. Now $d_{xy}$, $d_{xz}$ and $d_{yz}$ come closer to them than the other two. The order is reversed: a lower pair, called $e$, and an upper trio, $t_2$ (without the g, since a tetrahedron has no centre of symmetry). For the same point charges at the same distance the splitting is

$$
\Delta_t = \tfrac49\,\Delta_o .
$$

It is so small that nearly all tetrahedral complexes of the first d series are high spin.

**Square planar.** Take the octahedron and remove the two ligands on the $z$ axis. The orbitals with a $z$ component fall, and $d_{x^2-y^2}$, which points at the four remaining ligands, stands far above the others. An ion with eight d electrons can leave that one orbital empty and fill the other four. This is why strong-field $\mathrm{d^8}$ ions such as $\mathrm{Pt^{2+}}$ prefer the square plane.

## Worked examples

**Splitting from a colour.** The ion $\mathrm{[Ti(H_2O)_6]^{3+}}$ has one d electron, and its absorption is strongest near $499\unit{nm}$. If the light lifts the electron from $t_{2g}$ to $e_g$, the splitting is one photon per ion:

$$
\Delta_o = \frac{N_\mathrm{A}hc}{\lambda} = \frac{6.022\times10^{23}\times6.626\times10^{-34}\times2.998\times10^{8}}{499\times10^{-9}} = 240\unit{kJ/mol},
$$

or $20\,000\unit{cm^{-1}}$. The CFSE is $\tfrac25\times240 = 96\unit{kJ/mol}$, comparable with a weak chemical bond.

**Two iron(II) complexes.** Take a pairing energy $P=200\unit{kJ/mol}$ and splittings of $120$ and $390\unit{kJ/mol}$ for a weak-field and a strong-field ligand (round, illustrative numbers). Low spin minus high spin costs $2P-2\Delta_o$. In the weak field this is $400-240=+160\unit{kJ/mol}$, and high spin wins. In the strong field it is $400-780=-380\unit{kJ/mol}$, and low spin wins, as found for water and cyanide.

**Octahedron or tetrahedron for cobalt(II)?** In a weak octahedral field $\mathrm{d^7}$ has CFSE $(\tfrac25\times5-\tfrac35\times2)\Delta_o = 0.80\,\Delta_o$. In a tetrahedron it is $e^4t_2^3$, with $(\tfrac35\times4-\tfrac25\times3)\Delta_t = 1.2\,\Delta_t = 0.53\,\Delta_o$. The octahedron is favoured by only $0.27\,\Delta_o$. For $\mathrm{d^8}$ nickel(II) the advantage is $1.2\,\Delta_o-0.8\,\Delta_t = 0.84\,\Delta_o$. This agrees with experience: tetrahedral complexes are common for cobalt(II) and much rarer for nickel(II).

## A test: hydration of the ions

When gaseous $\mathrm{M^{2+}}$ ions enter water they become high-spin complexes $\mathrm{[M(H_2O)_6]^{2+}}$ and release the CFSE as part of the hydration heat. From enthalpies of formation, atomisation enthalpies and ionisation energies one finds the enthalpy change of $\mathrm{M^{2+}(g)\rightarrow M^{2+}(aq)}$, up to a constant that is the same for all $+2$ ions. The values are $-2730$ (Mn), $-2830$ (Fe), $-2903$ (Co), $-2984$ (Ni), $-2976$ (Cu) and $-2924\unit{kJ/mol}$ (Zn).

Manganese(II) and zinc(II), $\mathrm{d^5}$ and $\mathrm{d^{10}}$, have no CFSE. A straight line between them shows the smooth effect of shrinking size. The ions in between lie below the line by $61$, $95$, $138$ and $91\unit{kJ/mol}$. Theory predicts $0.4$, $0.8$, $1.2$ and $0.6$ times $\Delta_o$. A single value $\Delta_o\approx123\unit{kJ/mol}$ reproduces the four numbers within $17\unit{kJ/mol}$, although each ion has in truth its own $\Delta_o$. (Tables of formation enthalpies disagree by about $10\unit{kJ/mol}$ for aqueous cobalt(II) and nickel(II); the pattern does not depend on it.) The same data give a warning: the CFSE is only a few per cent of the total. It explains differences between neighbours, not why complexes hold together.

## Common mistakes and limits

- **Thinking that the splitting binds the ligands.** The attraction between metal and ligands does; the splitting is a correction.
- **Letting the ligand donate electrons into the diagram.** Only the d electrons of the metal ion are counted: $\mathrm{Fe^{3+}}$ has five, whatever its ligands.
- **Comparing $\Delta_o$ with $P$ for $\mathrm{d^3}$ or $\mathrm{d^8}$.** In an octahedron there is nothing to decide.
- **Forgetting the pairing energy** when high-spin and low-spin energies are compared.
- **Believing in point charges.** Neutral $\mathrm{CO}$ gives a much larger splitting than the ion $\mathrm{F^-}$. No electrostatic model can explain this order; covalent bonding is needed.

## Connections

The page starts from the d counts of [electron configurations](../../general-chemistry/atoms-and-amounts/valence-electrons-and-electron-configurations.md) and from the geometries of [coordination compounds](coordination-compounds.md). *Ligand field theory* keeps the splitting but derives it from molecular orbitals, and so explains the spectrochemical series. *Colour and electronic spectra of complexes* uses $\Delta_o$ to interpret absorption, *Magnetism of complexes* counts the unpaired electrons predicted here, the *Jahn-Teller effect* treats configurations with an unevenly filled level, and *Ligand substitution reactions* uses the CFSE to explain why some complexes react slowly.
