---
id: organic-chemistry/structure-of-organic-molecules/aromaticity
title: "Aromaticity"
summary: "The special stability of cyclic, planar, conjugated systems with 4n + 2 pi electrons, with benzene, aromatic ions and antiaromatic rings."
prerequisites: [organic-chemistry/structure-of-organic-molecules/electronic-effects-in-organic-molecules]
tags: [organic-chemistry, aromaticity, benzene, huckel-rule, delocalisation, antiaromaticity]
aliases: ["Aromaticità", "Regola di Hückel", "Composti aromatici"]
references:
  - title: "Aromaticity"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Aromaticity"
    license: "CC-BY-SA-4.0"
    note: "Criteria, 4n + 2 rule, aromatic ions, rectangular cyclobutadiene, non-planar cyclooctatetraene and its aromatic dianion, shifts of ring protons in NMR."
  - title: "Chemistry 2e, Standard Thermodynamic Properties for Selected Substances"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68865/index.cnxml"
    license: "CC-BY-4.0"
    note: "Enthalpies of formation of gaseous benzene, ethene, carbon and hydrogen atoms."
  - title: "Chemistry 2e, Strengths of Ionic and Covalent Bonds"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68741/index.cnxml"
    license: "CC-BY-4.0"
    note: "Average bond energies of C-H, C-C and C=C."
  - title: "Carbanion"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Carbanion"
    license: "CC-BY-SA-4.0"
    note: "Acid exponents of cyclopentadiene and propene in dimethyl sulfoxide."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
On paper benzene, $\mathrm{C_6H_6}$, is a ring with three double bonds, and one would expect it to behave as an alkene three times over. It does not. Bromine, which adds rapidly to ordinary alkenes, leaves benzene alone unless a catalyst is present, and then it *replaces* a hydrogen and keeps the ring intact. All six carbon-carbon bonds have the same length, $139\unit{pm}$. The molecule is also more stable than any estimate based on three separate double bonds.

This behaviour is called **aromaticity**. The name comes from the smell of some early examples and has nothing to do with the modern meaning. What matters is a closed loop of π electrons, with the right number of them. With the wrong number the same loop is a disadvantage.

## The criteria

A ring is **aromatic** when four conditions hold together:

1. the π system is **cyclic**;
2. it is **fully conjugated**: every atom of the ring has a $p$ orbital that takes part;
3. the ring is **planar**, or nearly so, so that the $p$ orbitals are parallel;
4. the number of π electrons is $4n+2$, where $n = 0, 1, 2, \dots$ (**Hückel's rule**).

The allowed numbers are therefore $2, 6, 10, 14, \dots$ The symbol $n$ is only a counting integer. It is not the number of atoms in the ring.

If the first three conditions hold and the number is $4n$ instead ($4, 8, 12, \dots$), the ring is **antiaromatic** and destabilised. If one of the first three fails, the ring is **non-aromatic**: it behaves like an ordinary, open-chain polyene.

**Counting the electrons.** Each atom contributes according to its state in one resonance form:

- an atom in a double bond of the ring: 1;
- an atom with a lone pair in a $p$ orbital of the π system (a carbanion, or O and N with only single bonds in the ring): 2;
- a carbocation, with an empty $p$ orbital: 0.

## Where 4n + 2 comes from

The number can be understood with a simple model. Let an electron move freely on a circle of radius $r$, the ring. A stationary wave must join up with itself after one turn, so a whole number of wavelengths $\lambda$ must fit the circumference:

$$
2\pi r = |k|\,\lambda,\qquad k = 0, \pm1, \pm2, \dots
$$

The sign of $k$ tells whether the electron runs clockwise or anticlockwise. With de Broglie's relation the momentum is $p = h/\lambda = |k|h/(2\pi r) = |k|\hbar/r$, where $h$ is the Planck constant and $\hbar = h/2\pi$. The energy is purely kinetic:

$$
E_k = \frac{p^2}{2m} = \frac{k^2\hbar^2}{2mr^2},
$$

with $m$ the electron mass. The lowest level, $k=0$, is single. All the others come in pairs, $+k$ and $-k$, with the same energy. Each level holds two electrons of opposite spin. Filling the first level takes $2$ electrons, and each complete pair of levels takes $4$ more. Closed shells therefore occur at

$$
2 + 4n \quad\text{electrons}.
$$

With $4n$ electrons the last pair of levels receives only two electrons for its four places. The two spread over two levels of equal energy, a situation as unfavourable as an open shell in an atom.

![Pi energy levels of planar rings of three to eight carbon atoms, placed at the corners of a polygon standing on one corner; the dashed line is the energy of an isolated p orbital. The cyclopropenyl cation, the cyclopentadienyl anion, benzene and the cycloheptatrienyl cation have two or six electrons and closed shells. Cyclobutadiene, with four electrons, and planar cyclooctatetraene, with eight, would have two unpaired electrons in levels at the dashed line.](../../../figures/organic-chemistry/structure-of-organic-molecules/pi-levels-of-conjugated-rings.svg)

The free electron ignores the atoms. A better treatment, the *Hückel method*, combines the $N$ atomic $p$ orbitals of the ring into $N$ molecular levels,

$$
E_k = \alpha + 2\beta\cos\frac{2\pi k}{N},
$$

where $\alpha$ is the energy of an isolated $p$ orbital and $\beta<0$ measures the interaction between neighbours. These are the levels of the figure. A geometrical trick gives them without calculation: draw the regular polygon with one corner at the bottom, and each corner marks a level. The pattern "one below, then pairs" survives, and so does the rule.

In this treatment the six electrons of benzene have a total energy $2(\alpha+2\beta)+4(\alpha+\beta) = 6\alpha+8\beta$. Three isolated double bonds would have $6(\alpha+\beta) = 6\alpha+6\beta$. The difference, $2\beta$, is the stabilisation due to delocalisation. For square cyclobutadiene the same calculation gives $2(\alpha+2\beta)+2\alpha = 4\alpha+4\beta$, exactly the value of two isolated double bonds: delocalisation gains nothing.

## How stable is benzene? A worked estimate

Compare the real molecule with an imaginary ring that has three C–C and three C=C bonds of average strength.

**Real energy of atomisation**, from tabulated enthalpies of formation at $298\unit{K}$, in $\mathrm{kJ/mol}$: $716.7$ for C(g), $218.0$ for H(g) and $82.9$ for $\mathrm{C_6H_6(g)}$. For $\mathrm{C_6H_6(g)\rightarrow 6\,C(g)+6\,H(g)}$,

$$
\Delta H = 6(716.7)+6(218.0)-82.9 = 5525\unit{kJ/mol}.
$$

**Imaginary ring**, from mean bond energies: $415$ for C–H, $345$ for C–C, $611$ for C=C:

$$
6(415)+3(345)+3(611) = 5358\unit{kJ/mol}.
$$

Real benzene is held together more strongly by about $167\unit{kJ/mol}$. Is this larger than the error of the method? Test it on ethene, which has nothing special: the enthalpies of formation give $2(716.7)+4(218.0)-52.4 = 2253$, the bond energies $4(415)+611 = 2271\unit{kJ/mol}$. The discrepancy is $18\unit{kJ/mol}$, nine times smaller and of opposite sign. The usual estimate from heats of hydrogenation is about $150\unit{kJ/mol}$. The two figures differ because each uses its own imaginary reference, but both say that the effect is large.

This number explains the reactions. An addition would destroy the closed loop and sacrifice most of the stabilisation. A substitution restores it at the end.

## Aromatic ions

The rule counts electrons, not atoms or charges, and so it also explains some unusually stable ions.

- **Cyclopentadienyl anion**, $\mathrm{C_5H_5^-}$. Cyclopentadiene has a $\mathrm{CH_2}$ group in the ring, which interrupts the conjugation: it is non-aromatic. When it loses a proton, the carbon keeps a lone pair in a $p$ orbital. The count is $4+2=6$, and the five carbons become equivalent, each with a fifth of the charge. In dimethyl sulfoxide cyclopentadiene has $\mathrm pK_\mathrm a = 18.0$ against about $44$ for propene, whose anion is delocalised but not cyclic.
- **Tropylium (cycloheptatrienyl) cation**, $\mathrm{C_7H_7^+}$. Three double bonds and an empty $p$ orbital: $6+0=6$. It is stable enough to form salts, which is rare for a carbocation.
- **Cyclopropenyl cation**, $\mathrm{C_3H_3^+}$. One double bond and an empty orbital: $2$ electrons, $n=0$. It is aromatic despite the strong angle strain.

Reversing the charge reverses the verdict. The cyclopentadienyl *cation* has 4 π electrons, and it is far harder to form.

Atoms other than carbon can take part. In furan, $\mathrm{C_4H_4O}$, oxygen gives one lone pair to the π system: $4+2=6$. Its second lone pair lies in the plane of the ring and is not counted.

## When the count is 4n

**Cyclobutadiene**, $\mathrm{C_4H_4}$, has four π electrons. Real molecules avoid the open shell by changing shape: the ring is a rectangle, with two short and two long bonds, not a square. The electrons stay mostly in two separate double bonds. Even so the molecule is extremely reactive.

**Cyclooctatetraene**, $\mathrm{C_8H_8}$, has eight. It is larger and more flexible, and escapes by leaving the plane: it takes the shape of a tub, in which neighbouring double bonds are not parallel. It is thus non-aromatic, and reacts like an ordinary alkene. If it gains two electrons, it has ten ($n=2$), and the dianion $\mathrm{C_8H_8^{2-}}$ becomes planar and aromatic. The change of shape on changing the count is good evidence for the rule.

## Checks and evidence

The free-electron model can be tested on benzene. With $r = 139\unit{pm}$ (in a regular hexagon the radius equals the side), $\hbar^2/(2mr^2) = 3.16\times10^{-19}\unit{J}$. The step from the highest filled level, $|k|=1$, to the next, $|k|=2$, is three times as large, $9.48\times10^{-19}\unit{J}$. A photon of this energy has a wavelength $hc/E\approx210\unit{nm}$, in the ultraviolet. This agrees with the fact that benzene is colourless.

A magnetic field gives another test. The π electrons circulate around the ring and create a small field of their own. Protons on the outside of the ring resonate at noticeably higher chemical shift than those of ordinary alkenes, and protons held near the axis of the ring at lower shift. This *ring current* is the most used experimental sign of aromaticity.

## Common mistakes and limits

- **Applying the rule before checking the shape.** Six electrons mean nothing if an $sp^3$ atom interrupts the ring or if the ring is not flat.
- **Counting every lone pair.** Only those in a $p$ orbital parallel to the others count, at most one pair for each atom.
- **Seeing an equilibrium between two formulas.** Benzene does not oscillate between the two drawings with alternating bonds. It has one structure, a regular hexagon.
- **Taking stable to mean inert.** Benzene burns, and reacts with strong electrophiles. It is stable compared with a hypothetical triene.
- **Extending the rule beyond its field.** It was derived for a single ring. It often works for the outer loop of fused rings such as naphthalene, with ten π electrons, but there are exceptions. In very large rings the stabilisation becomes small.

## Connections

The page builds on conjugation and charge delocalisation from [inductive and resonance effects](electronic-effects-in-organic-molecules.md) and on [resonance](../../general-chemistry/chemical-bonding/formal-charge-and-resonance.md). *Electrophilic aromatic substitution* explains how benzene reacts without losing its stability, and *heterocyclic compounds* applies the count to nitrogen, oxygen and sulfur. The *Hückel method* derives the levels of the figure, and *pericyclic reactions* use the same count for transition states that have the form of a ring.
