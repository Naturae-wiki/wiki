---
id: general-chemistry/chemical-bonding/valence-bond-theory-and-hybridisation
title: "Valence bond theory and hybridisation"
summary: "Bonds as overlaps of atomic orbitals, sigma and pi bonds, and the sp, sp2 and sp3 hybrid orbitals that describe the geometry of simple molecules."
prerequisites: [general-chemistry/chemical-bonding/vsepr-theory]
tags: [valence-bond-theory, hybridisation, sigma-bond, pi-bond, orbital-overlap]
aliases: ["Teoria del legame di valenza", "Ibridazione degli orbitali", "Orbitali ibridi"]
references:
  - title: "Chemistry 2e, Valence Bond Theory"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68744/index.cnxml"
    license: "CC-BY-4.0"
    note: "Overlap of half-filled orbitals, sigma and pi bonds, length and energy of the hydrogen molecule."
  - title: "Chemistry 2e, Hybrid Atomic Orbitals"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68745/index.cnxml"
    license: "CC-BY-4.0"
    note: "The sp, sp2 and sp3 sets, link with the number of domains, angles of water, ammonia and hydrogen sulfide."
  - title: "Chemistry 2e, Strengths of Ionic and Covalent Bonds"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68741/index.cnxml"
    license: "CC-BY-4.0"
    note: "Average energies of the C-C, C=C and C≡C bonds (345, 611 and 837 kJ/mol)."
  - title: "Orbital hybridisation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Orbital_hybridisation"
    license: "CC-BY-SA-4.0"
    note: "20% s character in water, two ionisation energies of methane, minor role of d orbitals, Pauling 1931."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A Lewis structure draws a bond as a line, and [VSEPR](vsepr-theory.md) tells in which direction the line points. Neither says what the shared pair of electrons is doing. **Valence bond theory** answers with orbitals: a covalent bond forms when an orbital of one atom overlaps an orbital of another, and two electrons of opposite spin share the region where they overlap. The better the overlap, the stronger the bond.

This picture works directly for $\mathrm{H_2}$, but runs into trouble with carbon. Its valence orbitals are one $2s$ and three $2p$ at right angles to each other, while methane has four identical bonds at $109.5^\circ$. The way out, proposed by Linus Pauling in 1931, is to describe the bonded atom with mixtures of its $s$ and $p$ orbitals. These **hybrid orbitals** point where the bonds are.

## Overlap, sigma bonds and pi bonds

Take two hydrogen atoms, each with one electron in a $1s$ orbital. As they approach, the orbitals begin to share the same region of space, and the electron pair is attracted by both nuclei. The energy falls until the repulsions between the nuclei and between the electrons balance the gain, at $74\unit{pm}$, where the molecule lies $436\unit{kJ/mol}$ below the separated atoms.

Two kinds of overlap must be distinguished.

- In a **sigma bond** ($\sigma$) the orbitals meet head-on, and the electron density is concentrated along the line joining the nuclei. It can be made from two $s$ orbitals, an $s$ and a $p$, two $p$ orbitals pointing at each other, or hybrids. It is symmetric around the bond axis, so turning one end of the molecule leaves the overlap unchanged.
- In a **pi bond** ($\pi$) two parallel $p$ orbitals overlap side by side. The electron density lies on both sides of a plane that contains the axis, and is zero on that plane.

In the usual description a single bond is a $\sigma$ bond, a double bond is one $\sigma$ and one $\pi$, and a triple bond is one $\sigma$ and two $\pi$.

## Building hybrid orbitals

Let $s$ be the $2s$ orbital and $p_i$ a $2p$ orbital pointing along the unit vector $\vec u_i$. Both are normalised, and they are orthogonal: the overlap $\langle s|p_i\rangle$, the integral of their product over all space, is zero. A hybrid pointing along $\vec u_i$ is

$$
h_i = \frac{s + \lambda\,p_i}{\sqrt{1+\lambda^2}}
$$

where the pure number $\lambda$ sets the proportion of $p$. The fraction $1/(1+\lambda^2)$ is the **s character** and $\lambda^2/(1+\lambda^2)$ the **p character**. In front of the atom $s$ and $\lambda p_i$ have the same sign and add up; behind it they have opposite signs and partly cancel. The result has one large lobe that reaches toward the neighbour and overlaps well with it, as the first panel of the figure shows.

Two different hybrids on the same atom must be orthogonal, so that they describe independent electron pairs. A $p$ orbital behaves like a vector: the overlap of two $p$ orbitals that make an angle $\theta$ is $\langle p_i|p_j\rangle = \vec u_i\cdot\vec u_j = \cos\theta$. Then

$$
\langle h_i|h_j\rangle = \frac{\langle s|s\rangle + \lambda^2\langle p_i|p_j\rangle}{1+\lambda^2} = \frac{1+\lambda^2\cos\theta}{1+\lambda^2} = 0
\quad\Rightarrow\quad
\cos\theta = -\frac{1}{\lambda^2}
$$

The angle between two equivalent hybrids is fixed by their composition. The three classical cases are:

| Mixed orbitals | Name | $\lambda^2$ | s character | Angle | $p$ orbitals left | Domains |
|---|---|---|---|---|---|---|
| $s + p$ | $sp$ | 1 | 50% | 180° | 2 | 2 |
| $s + 2p$ | $sp^2$ | 2 | 33.3% | 120° | 1 | 3 |
| $s + 3p$ | $sp^3$ | 3 | 25% | 109.5° | 0 | 4 |

The number of hybrids equals the number of orbitals mixed, and the last column matches the electron domains of VSEPR. In practice the hybridisation of a light main-group atom is read from the number of domains, not the other way round.

![Top: the angular shape of one sp hybrid, with a large front lobe and a small back lobe, and the directions of the sp, sp2 and sp3 sets. Bottom left: the angle between two equivalent hybrids rises from 90 to 180 degrees as their s character goes from 0 to 50 per cent; water, ammonia and hydrogen sulfide are placed at their measured bond angles. Bottom right: ethene, with a sigma bond along the axis and a pi bond above and below the plane of the atoms.](../../../figures/general-chemistry/chemical-bonding/hybrid-orbitals-and-bond-angle.svg)

## Methane, ethene and ethyne

**Methane.** Carbon has four domains. Its four $sp^3$ hybrids hold one electron each, and each overlaps the $1s$ orbital of a hydrogen atom: four equal $\sigma$ bonds at $109.5^\circ$. The free atom has the configuration $2s^2 2p^2$ with only two unpaired electrons, and bringing one $2s$ electron to $2p$ costs energy. Four bonds instead of two more than repay it. This is a way of balancing the account, not a sequence of events that an atom goes through.

**Ethene**, $\mathrm{H_2C{=}CH_2}$. Each carbon has three domains and uses three $sp^2$ hybrids in one plane, two for hydrogen and one for the other carbon. The fourth electron is in the $p$ orbital that was left out, perpendicular to the plane. The two $p$ orbitals overlap side by side and form the $\pi$ bond. If one $\mathrm{CH_2}$ group is turned by an angle $\varphi$ around the axis, the overlap falls in proportion to $\cos\varphi$ and vanishes at $90^\circ$. This is why ethene is flat and why rotation about a double bond is blocked at ordinary temperatures, while single bonds turn easily.

**Ethyne**, $\mathrm{HC{\equiv}CH}$. Each carbon has two domains and two $sp$ hybrids in a line. Two $p$ orbitals remain on each atom and make two $\pi$ bonds in perpendicular planes.

**Worked example: ethanenitrile, $\mathrm{CH_3CN}$.** The $\mathrm{CH_3}$ carbon has four domains ($sp^3$), the other carbon has two ($sp$). Nitrogen has a bond and a lone pair, two domains, and is described as $sp$ with the lone pair pointing away from carbon. The $\sigma$ bonds are three C–H, one C–C and one C–N, five in all; the triple bond adds two $\pi$ bonds. Check: $5 + 2 = 7$ electron pairs in bonds, plus one lone pair, make $16$ electrons, equal to the valence electrons $2\times4 + 3\times1 + 5$.

## Checks with measured quantities

**Bond energies.** Average values are $345$, $611$ and $837\unit{kJ/mol}$ for C–C, C=C and C≡C. The first $\pi$ bond adds $266\unit{kJ/mol}$ and the second $226\unit{kJ/mol}$, both less than the $\sigma$ bond. Side-by-side overlap is weaker than head-on overlap at these distances.

**Bond angles.** The formula also works backwards. The angle in water is $104.5^\circ$, so

$$
\lambda^2 = -\frac{1}{\cos104.5^\circ} = 3.99, \qquad \text{s character} = \frac{1}{1+3.99} = 20\%
$$

The hybrids of the O–H bonds have less $s$ than the ideal $25\%$. The $s$ orbital must be used up in total, so the two lone pairs share the other $60\%$, about $30\%$ each. For ammonia ($107.3^\circ$) the same calculation gives $23\%$ in each bond and $31\%$ in the lone pair. In both molecules the lone pairs have more $s$ character: $s$ electrons are held closer to the nucleus, which suits a pair attracted by one nucleus only. In $\mathrm{H_2S}$ the angle of $92.1^\circ$ corresponds to only $3.5\%$: the bonds use nearly pure $p$ orbitals of sulfur.

## Limits and common mistakes

- **Hybridisation does not cause the shape.** The angles result from the minimum of the total energy. Hybrids are a choice of orbitals adapted to a geometry that is already known, from experiment or from VSEPR.
- **Integer labels are ideal cases.** Water is "$sp^3$" only approximately, as the $20\%$ shows, and for the heavier elements the labels lose much of their meaning.
- **$sp^3d$ and $sp^3d^2$.** Older texts use them for $\mathrm{PCl_5}$ and $\mathrm{SF_6}$. Calculations find that $d$ orbitals contribute little to the bonds of main-group elements, so these labels are best read as names of geometries.
- **Counting $\pi$ bonds as domains.** Hybrids hold $\sigma$ bonds and lone pairs. The $\pi$ bonds use the $p$ orbitals left over.
- **Lone pairs next to a $\pi$ bond.** The nitrogen of an amide has three $\sigma$ bonds and a lone pair, which would suggest $sp^3$. The lone pair is delocalised toward the C=O group, which needs a $p$ orbital parallel to the others, so the nitrogen is nearly planar and closer to $sp^2$.
- **Equal bonds, different energies.** The four bonds of methane are equivalent, yet its valence electrons have two different ionisation energies, not one. Combining the four localised bonds according to the symmetry of the molecule explains it, but the simple picture of four identical pairs does not.

## Connections

This page gives an orbital description of the shapes found with VSEPR. *Molecular orbitals of diatomic molecules* starts instead from orbitals spread over the whole molecule, and explains facts that localised pairs miss, such as the paramagnetism of oxygen. *Organic molecules and functional groups* uses $sp$, $sp^2$ and $sp^3$ carbon constantly, the *Hückel method* treats the $\pi$ electrons left out of the hybrids, and *allotropes of carbon* contrasts the $sp^3$ network of diamond with the $sp^2$ layers of graphite.
