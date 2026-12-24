---
id: general-chemistry/chemical-bonding/molecular-polarity
title: "Molecular polarity"
summary: "How bond dipoles add as vectors to give the dipole moment of a molecule, and why symmetric molecules with polar bonds can be nonpolar."
prerequisites: [general-chemistry/chemical-bonding/vsepr-theory]
tags: [molecular-polarity, dipole-moment, bond-dipole, electronegativity, molecular-symmetry]
aliases: ["Polarità delle molecole", "Momento di dipolo molecolare", "Molecole polari e apolari"]
references:
  - title: "Chemistry 2e, Molecular Structure and Polarity"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68742/index.cnxml"
    license: "CC-BY-4.0"
    note: "Bond moment as charge times distance, vector sum, nonpolar symmetric molecules, polar molecules in a field."
  - title: "Chemical polarity"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Chemical_polarity"
    license: "CC-BY-SA-4.0"
    note: "Dipole moments of water, carbon monoxide and potassium bromide, the debye, sign conventions, ozone."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Water dissolves table salt; hexane does not. Both liquids are neutral, and so are their molecules. An important part of the difference is how the charge is arranged: in a water molecule the centre of the negative charge does not coincide with the centre of the positive charge. Such a molecule is **polar**, and it behaves like a tiny pair of opposite charges held at a fixed distance, an electric **dipole**.

Polar bonds are not enough to make a polar molecule. Carbon dioxide has two strongly polar bonds and no dipole, because the two effects are opposite and cancel. To decide, two pieces of information are needed: how polar each bond is, from the [electronegativities](../atoms-and-amounts/electronegativity.md), and where the bonds point, from the [molecular shape](vsepr-theory.md).

## The dipole moment

For two charges $+Q$ and $-Q$ at a distance $r$, the **dipole moment** has magnitude

$$
\mu = Q\,r
$$

and is a vector pointing from the negative to the positive charge. For a molecule described by charges $q_i$ at positions $\vec r_i$, the general definition is

$$
\vec\mu = \sum_i q_i\,\vec r_i
$$

For a neutral molecule the choice of origin does not matter. Moving the origin by $\vec d$ replaces every $\vec r_i$ with $\vec r_i - \vec d$, and the sum changes by $-\vec d\sum_i q_i$, which is zero because the total charge is zero. For ions this fails, and a dipole moment is meaningful only when the origin is stated.

The SI unit is the coulomb metre, but the numbers are inconveniently small. Chemists use the **debye**:

$$
1\unit{D} = 3.33564\times10^{-30}\unit{C\,m}
$$

To get a feeling for the scale: one elementary charge displaced by $100\unit{pm}$, about one bond length, gives $1.602\times10^{-19}\unit{C}\times10^{-10}\unit{m} = 1.602\times10^{-29}\unit{C\,m} = 4.80\unit{D}$. Small polar molecules typically have between one and a few debyes. The nearly ionic molecule $\mathrm{KBr}$ in the gas phase reaches $10.4\unit{D}$.

**Sign convention.** Here arrows run from the negative to the positive end, as in physics. Many chemistry textbooks draw the opposite arrow, with a small cross at the positive end and the head toward the more electronegative atom. Both are in use, so check which one a book follows.

## Adding bond dipoles

A **bond dipole** is assigned to each polar bond, along its axis, from the more electronegative atom ($\delta-$) to the less electronegative one ($\delta+$). The dipole moment of the molecule is estimated as the vector sum:

$$
\vec\mu \approx \sum_\text{bonds}\vec\mu_b
$$

For two equal bond dipoles $\mu_b$ with an angle $\theta$ between them, the components perpendicular to the bisector cancel, and those along it add:

$$
\mu = 2\mu_b\cos\frac{\theta}{2}
$$

At $\theta = 180^\circ$ the result is zero; as the angle closes the resultant grows, as the curve in the figure shows.

![Top: bond dipoles, thin arrows from the negative to the positive atom, in four molecules. They cancel in carbon dioxide and boron trifluoride and leave a resultant, thick arrow, of 1.85 D in water and 1.47 D in ammonia. Bottom left: the resultant of two equal bond dipoles falls to zero as the angle between the bonds approaches 180 degrees. Bottom right: cis-1,2-dichloroethene is polar, the trans isomer is not.](../../../figures/general-chemistry/chemical-bonding/bond-dipoles-as-vectors.svg)

## Why symmetric molecules are nonpolar

Take a central atom with $n$ identical atoms at the corners of one of the ideal arrangements, and no lone pairs. All bond dipoles have the same magnitude and lie along unit vectors $\vec u_i$, so $\vec\mu = \pm\mu_b\sum_i\vec u_i$, with the sign fixed by which atom is negative. In the linear, trigonal planar, tetrahedral, trigonal bipyramidal and octahedral arrangements $\sum_i\vec u_i = 0$, therefore $\vec\mu = 0$, however polar the bonds. $\mathrm{CO_2}$, $\mathrm{BF_3}$, $\mathrm{CCl_4}$, $\mathrm{PF_5}$ and $\mathrm{SF_6}$ are all nonpolar. In $\mathrm{PF_5}$ the axial bonds need not equal the equatorial ones: the two axial dipoles cancel each other, and the three equatorial ones cancel among themselves.

The conclusion does not depend on the picture of separate bonds. A dipole is a property of the molecule, so any rotation or reflection that leaves the molecule unchanged must leave its dipole unchanged. If there are two different rotation axes, the vector would have to lie along both, and only the zero vector does. An inversion centre turns $\vec\mu$ into $-\vec\mu$, with the same result.

**Replacing one atom.** In chloromethane, $\mathrm{CH_3Cl}$, let $\vec u$ be the direction from C to Cl. In an ideal tetrahedron the directions of the three C–H bonds add up to $-\vec u$. If the C–H dipoles point from C to H with magnitude $\mu_\mathrm{CH}$, and the C–Cl dipole from Cl to C with magnitude $\mu_\mathrm{CCl}$, then

$$
\vec\mu = -\mu_\mathrm{CCl}\,\vec u + \mu_\mathrm{CH}\,(-\vec u) = -(\mu_\mathrm{CCl} + \mu_\mathrm{CH})\,\vec u
$$

The contributions reinforce each other: the molecule is polar, with its negative end at chlorine. If all four atoms are equal the same algebra gives zero, as it must.

## Worked example: water and ammonia

**Water.** The measured dipole moment is $1.85\unit{D}$ and the angle $104.5^\circ$. The dipole attributed to each O–H bond is

$$
\mu_\mathrm{OH} = \frac{\mu}{2\cos(\theta/2)} = \frac{1.85\unit{D}}{2\cos52.25^\circ} = 1.51\unit{D}
$$

With the O–H length of $95.8\unit{pm}$, a full elementary charge at each end would give $4.80\times0.958 = 4.60\unit{D}$. The ratio $1.51/4.60 = 0.33$ is the effective partial charge: about $+0.33e$ on each hydrogen and $-0.66e$ on oxygen. If water were linear, the same bonds would give no dipole at all.

**Ammonia.** The measured dipole moment is $1.47\unit{D}$. The H–N–H angle of $107.3^\circ$ corresponds to an angle $\beta = 68.4^\circ$ between each bond and the threefold axis. Only the components along the axis survive:

$$
\mu = 3\mu_\mathrm{NH}\cos\beta \quad\Rightarrow\quad \mu_\mathrm{NH} = \frac{1.47\unit{D}}{3\times0.368} = 1.33\unit{D}
$$

This is less than for O–H, in agreement with the smaller electronegativity difference ($3.04 - 2.20 = 0.84$ against $3.44 - 2.20 = 1.24$).

**Isomers.** In *cis*-1,2-dichloroethene the two chlorine atoms are on the same side of the double bond, and the C–Cl dipoles have a common component. In the *trans* isomer they are opposite and equal, and the total is zero. The bonds are of the same types; only the arrangement differs. A measurement of the dipole moment can tell the two isomers apart.

## What a dipole does

In an electric field $\vec E$ the two ends of a dipole are pulled in opposite directions, and the molecule tends to turn until $\vec\mu$ is parallel to the field. Thermal motion works against the alignment. In a strong laboratory field of $10^6\unit{V/m}$ the energy gained by turning a water molecule from antiparallel to parallel is $2\mu E = 1.2\times10^{-23}\unit{J}$, only $0.3\%$ of $k_BT$ at $298\unit{K}$, so the average alignment is slight. Even so, summed over many molecules, it gives polar liquids their high dielectric constant and allows dipole moments to be measured.

## Limits and common mistakes

- **Lone pairs matter too.** A lone pair displaced from the nucleus adds its own dipole. The bond values computed above contain this contribution, so they are effective numbers. In $\mathrm{NF_3}$ the lone pair and the N–F bonds act in opposite directions, and the total is much smaller than in $\mathrm{NH_3}$, although the N–F bonds are polar.
- **Small differences do not always mean what the electronegativities say.** Carbon monoxide has a dipole of only $0.11\unit{D}$, far below what the difference between C and O suggests.
- **"No polar bonds, no dipole" has exceptions.** Ozone contains only oxygen, but it is bent and the central atom is electronically different from the outer two (formal charge $+1$ against an average of $-\tfrac12$). It is a polar molecule.
- **Judging from the flat drawing.** $\mathrm{CH_2Cl_2}$ can be drawn with the chlorine atoms on opposite sides, as if the dipoles cancelled. In the real tetrahedron there is no such arrangement, and the molecule is polar.
- **"Nonpolar" does not mean "no charges".** The bonds of $\mathrm{CO_2}$ still carry partial charges, which attract other molecules at short distance.

## Connections

The page combines the electronegativity of atoms with the shapes given by VSEPR. *Intermolecular forces* starts from here: molecules with permanent dipoles attract each other and boil at higher temperatures than nonpolar molecules of similar size. *Hydrogen bonding* deals with the strong case of hydrogen bound to nitrogen, oxygen or fluorine. The dipole moment also decides which molecules absorb microwaves as they rotate, the subject of *rotational spectra*.
