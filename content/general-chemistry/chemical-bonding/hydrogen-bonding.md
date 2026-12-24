---
id: general-chemistry/chemical-bonding/hydrogen-bonding
title: "Hydrogen bonding"
summary: "The directional attraction between a hydrogen atom bound to an electronegative atom and a lone pair, and its consequences for water, ice and biomolecules."
prerequisites: [general-chemistry/chemical-bonding/intermolecular-forces]
tags: [hydrogen-bond, intermolecular-forces, water, ice, base-pairing]
aliases: ["legame a idrogeno", "legame idrogeno", "ponte idrogeno"]
references:
  - title: "Chemistry 2e, Intermolecular Forces"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68761/index.cnxml"
    license: "CC-BY-4.0"
    note: "Extrapolated boiling points of ammonia, water and HF, boiling points of propane, dimethyl ether and ethanol, number of hydrogen bonds in the DNA base pairs."
  - title: "Chemistry 2e, Phase Transitions"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68768/index.cnxml"
    license: "CC-BY-4.0"
    note: "Enthalpies of fusion and vaporisation of water; enthalpy of sublimation as their approximate sum."
  - title: "Hydrogen bond"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Hydrogen_bond"
    license: "CC-BY-SA-4.0"
    note: "Definition, energies of typical hydrogen bonds, infrared shift, contributions to the bond, lifetime and number in liquid water, pattern in the alpha helix."
  - title: "Properties of water"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Properties_of_water"
    license: "CC-BY-SA-4.0"
    note: "Densities of ice and water at 0 °C, density maximum near 4 °C, up to four hydrogen bonds per molecule, open lattice of ice."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Going up group 16 from hydrogen telluride to hydrogen sulfide, the boiling points of the hydrides fall steadily, as the molecules become smaller and their dispersion forces weaker. Continuing the trend, water should boil near $-80\unit{^\circ C}$. It boils at $100\unit{^\circ C}$ instead. The 180 degrees of difference are the mark of the **hydrogen bond**, an attraction stronger than the usual [intermolecular forces](intermolecular-forces.md) and, much more sharply directed in space.

## The idea in words

Hydrogen has one electron. When it is bound to a strongly electronegative atom such as oxygen, that electron is drawn away towards its partner, and hydrogen has no inner shell to cover the nucleus. What remains on the outer side is a small, poorly shielded region of positive charge. A lone pair on another atom can come very close to it and is strongly attracted.

A hydrogen bond therefore involves three atoms. The **donor** X is the electronegative atom that carries the hydrogen; the hydrogen sits in the middle; the **acceptor** Y has a lone pair. We write

$$
\mathrm{X{-}H\cdots Y},
$$

with a line for the covalent bond and dots for the hydrogen bond. The names donor and acceptor refer to the hydrogen, not to the electron pair. A water molecule can be a donor twice, through its two hydrogens, and an acceptor twice, through its two lone pairs.

## Precise statement

A hydrogen bond is an attractive interaction between a hydrogen atom of a group $\mathrm{X{-}H}$, where X is more electronegative than H, and an electron-rich atom or group Y, in the same or in another molecule, for which there is evidence of bond formation. The evidence is of several kinds:

- **Distance.** H and Y are closer than the sum of their van der Waals radii.
- **Direction.** The angle $\mathrm{X{-}H\cdots Y}$ is usually near $180^\circ$ when the bond is strong.
- **Spectrum.** The $\mathrm{X{-}H}$ bond is usually slightly weakened, and its stretching vibration moves to lower frequency in the infrared.
- **Energy.** Separating the partners costs more than for ordinary dipoles of the same size.

The strongest common cases have X and Y among N, O and F. Typical energies, in the gas phase, are

| Bond | Energy ($\mathrm{kJ/mol}$) |
|---|---|
| $\mathrm{O{-}H\cdots N}$ | 29 |
| $\mathrm{O{-}H\cdots O}$ | 21 |
| $\mathrm{N{-}H\cdots N}$ | 13 |
| $\mathrm{N{-}H\cdots O}$ | 8 |

These depend on the molecules that carry the groups, so they are guides and not constants. An $\mathrm{O{-}H}$ covalent bond takes about $464\unit{kJ/mol}$: the hydrogen bond between two water molecules has about one twentieth of that strength. At $298\unit{K}$, it is also about eight times the thermal energy $RT=2.48\unit{kJ/mol}$, where $R$ is the gas constant. That is strong enough to shape a liquid, and weak enough to break and form again continually. In liquid water a given hydrogen bond lasts of the order of ten picoseconds.

## Where the attraction and its direction come from

Most of the attraction in ordinary hydrogen bonds is electrostatic. A simple model shows it. Place negative charges on the oxygen atoms and positive ones on the hydrogens of two water molecules, add a short-range repulsion and a dispersion term, and compute the energy with the oxygens $275\unit{pm}$ apart. The left panel of the figure shows the result as the donor $\mathrm{O{-}H}$ bond is tilted away from the line between the oxygens.

![Left: energy of two water molecules in a point-charge model, against the angle between the donor bond and the line joining the oxygens; the attraction is greatest for a nearly straight hydrogen bond and is lost beyond about 50 degrees. Right: adenine and thymine joined by two hydrogen bonds, drawn as dotted lines, one from nitrogen to oxygen and one from nitrogen to nitrogen.](../../../figures/general-chemistry/chemical-bonding/hydrogen-bond-angle-and-base-pair.svg)

In the straight arrangement the hydrogen stands between the two oxygens. The attraction $\mathrm{H\cdots O}$ acts over a much shorter distance than the repulsion $\mathrm{O\cdots O}$, and wins. When the bond is tilted, the hydrogen moves away while the oxygens stay where they are, and the balance turns to repulsion. In this model the energy is about $-28\unit{kJ/mol}$ when straight and zero near $52^\circ$. The model charges are chosen for liquid water and overestimate the energy of an isolated pair, about $21\unit{kJ/mol}$, but the angular dependence is the point.

Electrostatics is not everything. The lone pair of Y also mixes slightly with the antibonding orbital of $\mathrm{X{-}H}$, which transfers a little charge, favours the straight geometry and explains why $\mathrm{X{-}H}$ is weakened. Dispersion adds its share. In the ion $\mathrm{[F{-}H{-}F]^-}$ the sharing goes much further. There the bond energy is about $160\unit{kJ/mol}$ and the hydrogen lies midway between the fluorines.

## Consequences for boiling points

| Hydride | Expected from heavier members | Measured |
|---|---|---|
| $\mathrm{NH_3}$ | about $-120\unit{^\circ C}$ | $-33\unit{^\circ C}$ |
| $\mathrm{H_2O}$ | about $-80\unit{^\circ C}$ | $100\unit{^\circ C}$ |
| $\mathrm{HF}$ | about $-110\unit{^\circ C}$ | $19.5\unit{^\circ C}$ |

The hydrogen bonds of $\mathrm{HF}$ are stronger than those of water, yet water boils higher. The reason is a count. In a liquid of $N$ molecules each hydrogen bond needs one hydrogen and one lone pair. Water has two of each per molecule and can form up to $2N$ bonds. HF has one hydrogen, ammonia one lone pair, and both are limited to about $N$.

The effect shows also in molecules of similar size. Propane boils at $-42\unit{^\circ C}$, dimethyl ether, which is polar but has no hydrogen on oxygen, at $-25\unit{^\circ C}$, and ethanol, which has an $\mathrm{O{-}H}$ group, at $78\unit{^\circ C}$. Ethanol and dimethyl ether have the same molecular formula.

## Worked example: ice

**Energy of one hydrogen bond.** In ice every molecule is surrounded by four others, donating two hydrogen bonds and accepting two. Each bond is shared by two molecules, so there are $4/2=2$ per molecule. Melting takes $6.0\unit{kJ/mol}$ and vaporisation about $44\unit{kJ/mol}$, so taking the crystal apart into single molecules takes about $50\unit{kJ/mol}$. If the hydrogen bonds accounted for all of it, each would be worth

$$
\frac{50\unit{kJ/mol}}{2}=25\unit{kJ/mol},
$$

close to the $21\unit{kJ/mol}$ quoted for a pair. Part of the energy is due to other forces, so this is only an estimate. Note that melting costs just $6.0/50=12\%$ of the total: liquid water keeps most of its hydrogen bonds, though many are bent and all of them are short-lived.

**Why ice floats.** Four neighbours at the corners of a tetrahedron make an open structure. If $d$ is the distance between neighbouring oxygens, a tetrahedral network has a volume $8d^3/(3\sqrt3)$ per molecule. The density of ice at $0\unit{^\circ C}$ is $0.917\unit{g/cm^3}$, and the mass of one molecule is $18.015/(6.022\times10^{23})\unit{g}=2.992\times10^{-23}\unit{g}$. Hence the volume per molecule is $3.26\times10^{-23}\unit{cm^3}$, and

$$
d=\left(\frac{3\sqrt3}{8}\times3.26\times10^{-23}\unit{cm^3}\right)^{1/3}=2.77\times10^{-8}\unit{cm}=277\unit{pm}.
$$

Spheres in contact at this same distance, packed as closely as possible with twelve neighbours each, would take only $d^3/\sqrt2$ apiece, and the density would be about $2.0\unit{g/cm^3}$. The directed bonds hold the molecules in a structure with less than half of that density. On melting part of the network collapses, and the liquid, at $1.000\unit{g/cm^3}$, is about $9\%$ denser. As the temperature rises from $0$ to about $4\unit{^\circ C}$ further collapse still outweighs thermal expansion, and there the density has its maximum.

## Hydrogen bonds in biomolecules

Large biological molecules use hydrogen bonds because they are selective: a donor must face an acceptor, at the right distance and angle. In DNA, adenine pairs with thymine through two hydrogen bonds, as in the right panel of the figure, and guanine with cytosine through three. In proteins, the $\mathrm{N{-}H}$ group of one unit of the chain bonds to the $\mathrm{C{=}O}$ group of another; in the alpha helix the partner is four units further along.

One caution is needed. In water, the donors and acceptors of a separated strand or an unfolded chain are bonded to water molecules. Pairing therefore *exchanges* hydrogen bonds, and the net gain is much smaller than the gas-phase energy. The stability of these structures also depends on the stacking of the bases, on dispersion and on the entropy of water. Hydrogen bonds contribute above all the precise fit.

## Common mistakes and limits

- **Calling the O–H bond inside water a hydrogen bond.** That bond is covalent. The hydrogen bond is the longer contact to a neighbour.
- **Finding one wherever there is H and O.** Dimethyl ether has both, but its hydrogens are on carbon. Its molecules hardly form hydrogen bonds with one another, although its oxygen can accept one from water.
- **Restricting them to N, O and F.** This school rule covers the strong common cases. Weaker hydrogen bonds with S or Cl as acceptors, or with some $\mathrm{C{-}H}$ donors, also exist.
- **Thinking they act only between molecules.** If the geometry allows, donor and acceptor can belong to the same molecule.
- **Taking the electrostatic picture as complete.** It fails for very strong, short hydrogen bonds, where the proton is shared.

## Connections

The page builds on [intermolecular forces](intermolecular-forces.md) and [molecular polarity](molecular-polarity.md). Hydrogen bonds fix the *secondary structure* of proteins and the pairing of *nucleic acids*. They also explain why small alcohols mix with water, the high boiling points of alcohols and carboxylic acids, and the unusually high surface tension of water.
