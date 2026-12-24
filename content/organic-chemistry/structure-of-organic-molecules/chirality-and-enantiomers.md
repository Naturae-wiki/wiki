---
id: organic-chemistry/structure-of-organic-molecules/chirality-and-enantiomers
title: "Chirality and enantiomers"
summary: "Molecules that differ from their mirror image, stereocentres, the R and S descriptors, optical activity and racemic mixtures."
prerequisites: [organic-chemistry/structure-of-organic-molecules/organic-molecules-and-functional-groups]
tags: [organic-chemistry, stereochemistry, chirality, enantiomers, optical-activity]
aliases: ["Chiralità", "Enantiomeri", "Attività ottica"]
references:
  - title: "Specific rotation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Specific_rotation"
    license: "CC-BY-SA-4.0"
    note: "Definition, units and signs of specific rotation, sodium D line at 589 nm, values for 2-bromobutane, sucrose and penicillin V, ambiguity of large angles."
  - title: "Chemistry 2e, Coordination Chemistry of Transition Metals"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68843/index.cnxml"
    license: "CC-BY-4.0"
    note: "Enantiomers as non-superimposable mirror images; same properties except toward polarised light and other chiral species."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A left hand and a right hand have the same fingers, in the same order, at the same distances. Still, no rotation turns one into the other, and a left glove does not fit a right hand. Each is the mirror image of the other. Many molecules have this property, called **chirality** (from the Greek word for hand). A chiral molecule exists in two forms with the same atoms, the same bonds, the same bond lengths and the same energy, which are nevertheless different objects.

The difference is invisible as long as the molecule meets things that have no handedness of their own, such as a thermometer or a water molecule. It appears when the partner is handed too, as when a hand meets a glove. The receptors and enzymes of living things are made of chiral molecules, so they usually tell the two forms apart.

## Chiral objects and enantiomers

An object is **chiral** if it cannot be superimposed on its mirror image by rotations and translations. Otherwise it is **achiral**. A molecule and its non-superimposable mirror image are a pair of **enantiomers**.

They belong to the wider family of **stereoisomers**: compounds with the same connectivity whose atoms are arranged differently in space. Since single bonds rotate, the test has to be applied with some care. A molecule counts as achiral in practice if any conformation it easily reaches coincides with its mirror image, or if it interconverts quickly with that image.

Symmetry gives a quick test. If the molecule has a mirror plane, reflection in that plane leaves it unchanged, so the mirror image is the same object and the molecule is achiral. An inversion centre has the same effect. In general a rigid object is achiral exactly when it has an improper rotation axis, that is, when a rotation followed by a reflection in the plane perpendicular to the axis brings it back to itself. The mirror plane and the inversion centre are the two simplest cases.

## Stereocentres

The most common source of chirality in organic molecules is a tetrahedral carbon atom with four *different* substituents. Such an atom is a **stereocentre**: exchanging two of its substituents gives a different stereoisomer.

To see why four different groups are needed, put a carbon in the plane of the paper with groups a, b, c, d. If two of them are equal, say c = d, the plane that contains a, b and the carbon also bisects the angle between c and d. Reflection swaps two identical groups, so it is a mirror plane, and the arrangement is achiral. If all four are different, every mirror plane of the tetrahedron exchanges two unlike groups, and none survives. Four different groups can be placed on the corners of a tetrahedron in $4! = 24$ ways. A tetrahedron has 12 rotations, so only $24/12 = 2$ arrangements are really distinct: the two enantiomers.

To show the arrangement in a flat drawing, two bonds are drawn as plain lines in the plane of the paper, a solid **wedge** for a bond that comes toward the reader, and a **hashed** bond for one that goes away.

In 2-bromobutane, $\mathrm{CH_3CHBrCH_2CH_3}$, carbon 2 holds Br, $\mathrm{C_2H_5}$, $\mathrm{CH_3}$ and H. It is a stereocentre. In 2-bromopropane the same carbon holds two methyl groups, and the molecule is achiral. In searching for stereocentres look at entire groups, not only at the first atom: methyl and ethyl both begin with carbon, yet they differ.

![Left: the two enantiomers of 2-bromobutane drawn as mirror images, with the priorities 1 to 4 of the four groups. With hydrogen pointing away, the path 1, 2, 3 runs clockwise in the R form and anticlockwise in the S form. Right: the specific rotation of a mixture falls on a straight line from plus 23.1 (pure S) through zero (racemic) to minus 23.1 (pure R); the sample of the worked example is marked.](../../../figures/organic-chemistry/structure-of-organic-molecules/enantiomers-of-2-bromobutane.svg)

## Naming the two forms: R and S

A name must say which enantiomer is meant without a picture. The rules of Cahn, Ingold and Prelog do so in three steps.

1. **Rank the four substituents.** The atom directly attached with the higher atomic number has the higher priority. At a tie, compare the sets of atoms attached to the tied atoms, in order from the highest, and take the first point of difference; if necessary, continue outward along the chain.
2. **Turn the molecule** so that the group of lowest priority points away from the reader.
3. **Follow the path 1 → 2 → 3.** Clockwise is **R** (Latin *rectus*), anticlockwise is **S** (*sinister*).

For ranking, an atom in a double bond is counted twice: the carbon of a CHO group is treated as bound to (O, O, H), and so ranks above that of $\mathrm{CH_2OH}$, which has (O, H, H). Between isotopes, the heavier one ranks higher.

**Worked example: 2-bromobutane.** Bromine ($Z=35$) is first and hydrogen ($Z=1$) last. The two carbon groups tie at the first atom. The $\mathrm{CH_2}$ carbon of the ethyl group carries (C, H, H), the methyl carbon (H, H, H), so ethyl is second and methyl third. In the left drawing of the figure hydrogen already points away. Going from Br to ethyl to methyl is a clockwise turn: this is (R)-2-bromobutane.

If the lowest group points *toward* the reader, there is no need to redraw: read the sense of rotation as it appears and reverse it. A second useful trick is that each exchange of two substituents switches R and S, so two exchanges restore the original.

R and S are only labels derived from atomic numbers. A reaction that leaves the geometry around the stereocentre untouched can change the label, if it changes the priorities.

## Optical activity

Enantiomers have the same melting point, density, solubility in achiral solvents and ordinary spectra. One classic physical difference is that they turn the plane of [polarised light](../../optics/wave-optics/polarization-of-light.md) in opposite directions.

Linearly polarised light can be regarded as the sum of a left- and a right-circularly polarised wave of equal amplitude. In a chiral medium the two travel with slightly different refractive indices, $n_\mathrm L$ and $n_\mathrm R$. After a path $l$, at vacuum wavelength $\lambda$, their phases are $2\pi n_\mathrm L l/\lambda$ and $2\pi n_\mathrm R l/\lambda$. The sum of two opposite circular waves with a phase difference is again linearly polarised, but along a direction turned by half of that difference:

$$
\alpha = \frac{\pi l}{\lambda}\,(n_\mathrm L - n_\mathrm R)\qquad(\text{in radians}).
$$

For the mirror image the roles of left and right are exchanged, so $\alpha$ has the same size and the opposite sign.

The angle grows with the path and with the amount of substance met by the light. The **specific rotation** removes both:

$$
[\alpha]^{T}_{\lambda} = \frac{\alpha}{l\,c},
$$

where $\alpha$ is the observed angle in degrees, $l$ the path length in decimetres, and $c$ the concentration in $\mathrm{g/mL}$. These traditional units are kept in tables, usually shortened to "degrees". The temperature $T$, the solvent and the wavelength must be stated; the usual choice is $\lambda = 589\unit{nm}$, the yellow D line of sodium. A clockwise rotation, seen by an observer facing the beam, is positive, written (+), and an anticlockwise one is negative, written (−). Tabulated values at $20\,^\circ\mathrm C$ include $+66.37$ for sucrose, $+223$ for penicillin V, and $-23.1$ and $+23.1$ for (R)- and (S)-2-bromobutane.

## Racemic mixtures and enantiomeric excess

An equimolar mixture of two enantiomers is called **racemic**, marked (±) or *rac*. Every rotation caused by one form is cancelled by the other, so it shows no optical activity. Reactions that start from achiral materials in an achiral environment give racemic products, because the paths to the two enantiomers are mirror images with equal energies and equal rates.

For an unequal mixture with mole fractions $x_R$ and $x_S$, where $x_R + x_S = 1$, define the **enantiomeric excess** $ee = |x_R - x_S|$. If the rotations simply add,

$$
[\alpha]_\text{obs} = x_R[\alpha]_R + x_S[\alpha]_S = (x_R - x_S)\,[\alpha]_R,
$$

because $[\alpha]_S = -[\alpha]_R$.

**Worked example.** A solution contains $0.200\unit{g/mL}$ of 2-bromobutane. In a tube of $1.00\unit{dm}$ the observed angle is $-2.77^\circ$. Assume that the tabulated values apply to this solution. Then

$$
[\alpha]_\text{obs} = \frac{-2.77}{1.00\times0.200} = -13.85, \qquad
x_R - x_S = \frac{-13.85}{-23.1} = 0.600 .
$$

With $x_R + x_S = 1$ this gives $x_R = (1+0.600)/2 = 0.80$: the sample is 80% R and 20% S, with $ee = 60\%$.

How large is the effect behind this angle? In radians $2.77^\circ$ is $0.0483$, and

$$
|n_\mathrm L - n_\mathrm R| = \frac{\alpha\lambda}{\pi l} = \frac{0.0483\times589\times10^{-9}\unit{m}}{\pi\times0.100\unit{m}} = 9.1\times10^{-8}.
$$

The two refractive indices differ by about one part in ten million. The rotation is measurable only because the light crosses more than a hundred thousand wavelengths of liquid.

## Checks on the formula

At $x_R = 1$ the mixture formula returns $[\alpha]_R$, at $x_R = 0$ it returns $-[\alpha]_R$, and at $x_R = \tfrac12$ zero, as symmetry demands. A single reading does not fix the angle completely: a plane turned by $180^\circ$ looks the same, so $+90^\circ$ and $-90^\circ$ cannot be told apart. Halving the concentration settles the question: the readings would become $+45^\circ$ and $-45^\circ$, which are different.

## Common mistakes and limits

- **Linking R with (+).** The descriptor comes from atomic numbers, the sign from an experiment. For 2-bromobutane the R form is (−); for other molecules the R form is (+).
- **Equating stereocentre and chirality.** A molecule with several stereocentres may be achiral, as the *meso compounds* are. Conversely, some allenes and helical molecules are chiral without any stereocentre.
- **Concluding "no rotation, so achiral".** The sample may be racemic, or the rotation too small to detect.
- **Calling nitrogen in ordinary amines a stable stereocentre.** An amine with three different groups is chiral at any instant, but its pyramid usually inverts so fast at room temperature that the forms cannot be separated.
- **Reading $ee$ as the percentage of the major form.** An excess of 60% means 80% of one form, not 60%.
- **Trusting the linear mixing law blindly.** It can fail when the molecules associate in solution. Chromatography on a chiral material is a more reliable way to measure $ee$.

## Connections

The page adds the third dimension to the [functional groups and skeletal formulas](organic-molecules-and-functional-groups.md) of organic molecules. *Diastereomers and geometric isomers* treats molecules with several stereocentres and shows how a racemic mixture can be separated. In the *SN2 reaction* the change of arrangement at a stereocentre reveals the direction from which a reagent attacks. *Asymmetric synthesis* aims at a high enantiomeric excess, and the *amino acids* of proteins are, apart from achiral glycine, chiral molecules of one handedness.
