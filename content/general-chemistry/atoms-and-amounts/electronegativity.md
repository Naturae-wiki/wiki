---
id: general-chemistry/atoms-and-amounts/electronegativity
title: "Electronegativity"
summary: "The tendency of a bonded atom to attract electrons, measured on the Pauling, Mulliken and Allred-Rochow scales, and the polarity of bonds that follows from it."
prerequisites: [general-chemistry/atoms-and-amounts/periodic-trends]
tags: [general-chemistry, electronegativity, bond-polarity, pauling-scale, mulliken-scale]
aliases: ["Elettronegatività"]
references:
  - title: "Electronegativity"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Electronegativity"
    license: "CC-BY-SA-4.0"
    note: "Definition, bases of the three scales and their authors, Pauling values, hydrogen reference 2.20, dependence on oxidation state and hybridisation. Formulas were not readable in the copy opened."
  - title: "Chemistry 2e, Covalent Bonding"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68738/index.cnxml"
    license: "CC-BY-4.0"
    note: "Electronegativity against electron affinity, polar bonds and partial charges, trends in the table, limits of classifying bonds by the difference (HF, manganese(II) iodide)."
  - title: "Chemistry 2e, Strengths of Ionic and Covalent Bonds"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68741/index.cnxml"
    license: "CC-BY-4.0"
    note: "Bond energies of H-H, F-F, Cl-Cl, H-F, H-Cl and Cl-F used in the worked examples."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
When two identical atoms share a pair of electrons, neither has an advantage and the pair is spread evenly between them. When the atoms differ, one usually pulls the shared electrons closer. In hydrogen chloride the electrons spend more time near chlorine, which becomes slightly negative and leaves hydrogen slightly positive. **Electronegativity** is the tendency of an atom *in a bond* to attract the shared electrons. It gives chemists a single number per element with which to guess the direction and, roughly, the size of this imbalance.

The words "in a bond" matter. Ionisation energy and electron affinity are properties of isolated gaseous atoms and can be measured directly. Electronegativity describes an atom inside a molecule, so there is no single experiment that defines it. Several scales exist, each built on a different measurable quantity. Their usefulness comes from the fact that they largely agree.

## Pauling's scale: extra bond energy

Linus Pauling (1932) started from bond energies. Suppose atoms A and B formed a bond shared perfectly evenly. One would expect its energy to be about the average of the A–A and B–B bond energies. Bonds between different elements are generally stronger than this. Pauling attributed the excess to the partial charges: an uneven bond gains the attraction between its positive and negative ends.

Let $D(\mathrm{AB})$ be the energy needed to break one mole of A–B bonds in the gas phase, in $\mathrm{kJ/mol}$. The excess is

$$
\Delta = D(\mathrm{AB}) - \frac{D(\mathrm{AA}) + D(\mathrm{BB})}{2} .
$$

Pauling found that $\Delta$ itself is not additive along a series of elements, but its square root nearly is: when B lies between A and C, the value for A and C is close to the sum of those for A and B and for B and C. This is just what is needed to write it as a difference of two numbers, one for each element:

$$
|\chi_\mathrm{A} - \chi_\mathrm{B}| = \sqrt{\frac{\Delta}{96.49\unit{kJ/mol}}} .
$$

The divisor is $1\unit{eV}$ per bond expressed per mole. It makes the **Pauling electronegativity** $\chi$ dimensionless and gives numbers of convenient size. Only differences are defined, so one value must be fixed by convention: hydrogen is given $\chi = 2.20$. Tabulated values are averages over many bonds.

| H | Li | B | C | N | O | F | Na | Al | Si | S | Cl | Br | I | Cs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2.20 | 0.98 | 2.04 | 2.55 | 3.04 | 3.44 | 3.98 | 0.93 | 1.61 | 1.90 | 2.58 | 3.16 | 2.96 | 2.66 | 0.79 |

## Mulliken's scale: ionisation energy and electron affinity

Robert Mulliken (1934) asked a question about free atoms. Take A and B far apart and move one electron completely from one to the other. With $I$ the first ionisation energy and $A$ the electron affinity (positive when energy is released), the cost at large separation is

$$
\text{A gives to B: } I_\mathrm{A} - A_\mathrm{B}, \qquad \text{B gives to A: } I_\mathrm{B} - A_\mathrm{A} .
$$

Neither direction is favoured when the two costs are equal, that is, when $I_\mathrm{A} + A_\mathrm{A} = I_\mathrm{B} + A_\mathrm{B}$. The quantity that decides the contest is therefore the sum $I + A$, and the **Mulliken electronegativity** is

$$
\chi_\text{M} = \frac{I + A}{2},
$$

an energy, usually in $\mathrm{eV}$. An atom that holds its own electrons tightly and also welcomes an extra one scores high.

For hydrogen, $I = 13.60$ and $A = 0.75\unit{eV}$; for chlorine, $12.97$ and $3.61\unit{eV}$. Moving an electron from H to Cl costs $13.60 - 3.61 = 9.99\unit{eV}$; the opposite costs $12.97 - 0.75 = 12.22\unit{eV}$. Chlorine is the negative end, in agreement with $\chi_\text{M} = 8.29$ against $7.18\unit{eV}$.

## The Allred-Rochow scale: force on a bonding electron

A. Louis Allred and Eugene Rochow (1958) took the word "attract" literally and used the electrostatic force on an electron at the edge of the atom. With $Z_\text{eff}$ the [effective nuclear charge](periodic-trends.md) and $r$ the covalent radius,

$$
F = \frac{1}{4\pi\varepsilon_0}\,\frac{Z_\text{eff}\,e^2}{r^2},
$$

where $e$ is the elementary charge and $\varepsilon_0$ the vacuum permittivity. For chlorine, with $Z_\text{eff} = 6.10$ and $r = 102\unit{pm}$, this gives $F = 1.35\times10^{-7}\unit{N}$; for sodium, with $2.20$ and $166\unit{pm}$, only $1.8\times10^{-8}\unit{N}$. The published scale is a linear function of this kind of ratio, $Z_\text{eff}/r^2$, with constants chosen to match Pauling's numbers; there $Z_\text{eff}$ is taken for an electron added to the valence shell, which makes it $0.35$ smaller than here.

This version shows most directly why the trend runs as it does. Along a period $Z_\text{eff}$ rises and $r$ falls, so electronegativity increases. Down a main group $Z_\text{eff}$ changes little and $r$ grows, so it generally decreases. The highest value belongs to fluorine, the lowest to the heavy alkali metals.

## Do the scales agree?

![Two graphs comparing scales for 27 main-group elements. Left: the Mulliken value, half the sum of ionisation energy and electron affinity, rises almost linearly with the Pauling value. Right: the Allred-Rochow force also rises, with more scatter, and fluorine lies well above the fitted line. In both panels hydrogen, the open circle, lies far above the dashed line, which was fitted without it.](../../../figures/general-chemistry/atoms-and-amounts/electronegativity-scales-compared.svg)

The three quantities come from unrelated data: bond energies, atomic energies, and sizes with shielding. Leaving out hydrogen, the correlation coefficient with Pauling's scale is $0.96$ for the Mulliken values and $0.91$ for the force. That agreement is the best evidence that electronegativity captures something real. The scatter shows its limits: a difference of one or two tenths between two elements should not carry an argument. Hydrogen is the clearest outlier, as a small atom with no core electrons.

## Bond polarity

In a bond between atoms of different electronegativity, the more electronegative one carries a partial negative charge, written $\delta-$, and the other a partial positive charge, $\delta+$:

$$
\overset{\delta+}{\mathrm{H}}-\overset{\delta-}{\mathrm{Cl}}, \qquad \overset{\delta+}{\mathrm{C}}-\overset{\delta-}{\mathrm{O}}, \qquad \overset{\delta-}{\mathrm{N}}-\overset{\delta+}{\mathrm{H}} .
$$

As the difference $\Delta\chi$ grows, the bond passes gradually from evenly shared, through **polar covalent**, toward ionic. There is no sharp border. Textbooks quote limits such as $0.4$ and $1.8$, but the difference alone does not decide. Hydrogen fluoride has $\Delta\chi = 3.98 - 2.20 = 1.78$ and consists of molecules; sodium iodide has $\Delta\chi = 2.66 - 0.93 = 1.73$ and is an ionic crystal. The kind of elements counts too: a metal with a non-metal is often ionic, two non-metals share electrons, and two metals, both of low electronegativity, form a metallic bond.

## Worked example: hydrogen, chlorine and fluorine

The bond energies are $D(\mathrm{HH}) = 436$, $D(\mathrm{FF}) = 160$, $D(\mathrm{ClCl}) = 243$, $D(\mathrm{HF}) = 569$, $D(\mathrm{HCl}) = 432$ and $D(\mathrm{ClF}) = 255\unit{kJ/mol}$. For hydrogen chloride,

$$
\Delta = 432 - \frac{436 + 243}{2} = 92.5\unit{kJ/mol}, \qquad |\Delta\chi| = \sqrt{\frac{92.5}{96.49}} = 0.98 .
$$

In the same way, chlorine monofluoride gives $\Delta = 53.5\unit{kJ/mol}$ and $|\Delta\chi| = 0.74$, and hydrogen fluoride gives $\Delta = 271\unit{kJ/mol}$ and $|\Delta\chi| = 1.68$.

**Check of additivity.** Going from hydrogen to fluorine through chlorine gives $0.98 + 0.74 = 1.72$, close to the direct $1.68$. The excess energies themselves do not add: $92.5 + 53.5 = 146$, far from $271$. The square root is essential.

**Check against the table.** With hydrogen at $2.20$, chlorine comes out at $3.18$ (tabulated $3.16$) and fluorine at $3.88$ (tabulated $3.98$).

The method has a weak spot. For hydrogen iodide $D = 295$ and the average is $293\unit{kJ/mol}$, so $\Delta$ is only $2\unit{kJ/mol}$ and $|\Delta\chi| = 0.14$ instead of the tabulated $0.46$. When the excess is a small difference between large numbers, errors in them dominate. Using the geometric mean $\sqrt{D(\mathrm{AA})\,D(\mathrm{BB})}$ in place of the average gives $0.64$ here and avoids negative excesses in most cases.

## Common mistakes and limits

- **Confusing electronegativity with electron affinity.** Chlorine has a larger electron affinity than fluorine but a smaller electronegativity.
- **Treating it as a fixed property of the element.** It grows with the oxidation state of the atom, and for carbon it increases in the order $\mathrm{sp^3}$, $\mathrm{sp^2}$, $\mathrm{sp}$ of its hybridisation. A table gives a typical value.
- **Mixing scales in one difference.** Mulliken values are energies; Pauling values are pure numbers.
- **Reading $\delta-$ as a full charge.** It is a fraction of $e$.
- **Concluding that a molecule is polar because its bonds are.** The shape decides whether the bond polarities cancel.

## Connections

This page combines the ionisation energies, affinities and radii of [periodic trends](periodic-trends.md). *Covalent bonding and Lewis structures* describes the shared pairs whose balance is discussed here, *Molecular polarity* adds bond polarities as vectors, and *Oxidation numbers* go to the extreme, assigning each shared pair entirely to the more electronegative atom.
