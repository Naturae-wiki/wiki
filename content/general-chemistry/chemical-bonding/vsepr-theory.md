---
id: general-chemistry/chemical-bonding/vsepr-theory
title: "VSEPR theory and molecular shape"
summary: "Predicting the shapes of molecules from the repulsion between electron pairs around a central atom, including the effect of lone pairs."
prerequisites: [general-chemistry/chemical-bonding/covalent-bonding-and-lewis-structures]
tags: [vsepr, molecular-geometry, bond-angles, lone-pairs, chemical-bonding]
aliases: ["Teoria VSEPR", "Geometria molecolare", "Repulsione delle coppie elettroniche del guscio di valenza"]
references:
  - title: "Chemistry 2e, Molecular Structure and Polarity"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68742/index.cnxml"
    license: "CC-BY-4.0"
    note: "Geometries for 2 to 6 domains, order of repulsions, equatorial lone pairs, angles of water and methanal."
  - title: "Chemistry 2e, Hybrid Atomic Orbitals"
    author: "Paul Flowers, Klaus Theopold, Richard Langley, William R. Robinson"
    url: "https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68745/index.cnxml"
    license: "CC-BY-4.0"
    note: "Measured bond angles of ammonia (107.3 degrees), water (104.5) and hydrogen sulfide (92.1)."
  - title: "VSEPR theory"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/VSEPR_theory"
    license: "CC-BY-SA-4.0"
    note: "Origin of the model and exceptions: heavy group 2 halides, hexachlorotellurate, transition-metal complexes."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
A Lewis structure says which atoms are joined, but it is drawn flat and says nothing about directions. Real molecules have definite shapes: carbon dioxide is straight, water is bent, methane is a tetrahedron. The shape decides whether a molecule is polar, how it packs in a crystal and which other molecules it fits.

The model called **valence-shell electron-pair repulsion** (VSEPR) predicts these shapes from one idea. The groups of valence electrons around a central atom keep out of each other's way, so they arrange themselves as far apart as possible, like balloons tied together at their necks. Count the groups, find the arrangement that spreads them best, and look at where the atoms are. The model was developed mainly by Ronald Gillespie and Ronald Nyholm in 1957, from ideas published around 1940.

## Electron domains and the two geometries

An **electron domain** is a region of valence electrons around the central atom. Each of these counts as one domain:

- a single, double or triple bond (the two or three pairs of a multiple bond point in the same direction);
- a lone pair;
- an unpaired electron.

The number of domains $n$ is read from the [Lewis structure](covalent-bonding-and-lewis-structures.md). It fixes the **electron-domain geometry**, the directions of all the domains. The **molecular shape** describes only the positions of the atoms. The two coincide when there are no lone pairs. A common notation is $\mathrm{AX}_m\mathrm{E}_k$: central atom A, $m$ bonded atoms X, $k$ lone pairs E, with $n = m + k$.

| $n$ | Domain geometry | Ideal angles |
|---|---|---|
| 2 | linear | 180° |
| 3 | trigonal planar | 120° |
| 4 | tetrahedral | 109.5° |
| 5 | trigonal bipyramidal | 90°, 120° (180° between the axial pair) |
| 6 | octahedral | 90° (180° between opposite pairs) |

![Shapes for four, five and six electron domains, arranged by the number of lone pairs on the central atom. Without lone pairs the shape is the domain geometry itself. Replacing bonds with lone pairs, drawn as shaded lobes with two dots, gives trigonal pyramidal, bent, seesaw, T-shaped, linear, square pyramidal and square planar molecules.](../../../figures/general-chemistry/chemical-bonding/vsepr-shapes-with-lone-pairs.svg)

## Where the ideal angles come from

Represent each domain by a unit vector $\vec u_i$ from the central atom. For $n = 2$, $3$ and $4$ the best arrangement is the one in which every pair of vectors makes the same angle $\theta$ and the vectors balance, $\sum_i \vec u_i = 0$. Take the square of this sum. It contains $n$ terms $\vec u_i\cdot\vec u_i = 1$ and $n(n-1)$ terms $\vec u_i\cdot\vec u_j = \cos\theta$, so

$$
0 = \Big|\sum_i \vec u_i\Big|^2 = n + n(n-1)\cos\theta
\quad\Rightarrow\quad
\cos\theta = -\frac{1}{n-1}
$$

This gives $180^\circ$ for $n=2$, $120^\circ$ for $n=3$ and $\arccos(-\tfrac13) = 109.47^\circ$ for $n=4$.

Four is the largest number of directions in space that can all be equally far from each other, so for $n = 5$ and $6$ we need another criterion. A simple one is to put $n$ equal charges on a sphere and minimise $\sum_{i<j} 1/r_{ij}$, where $r_{ij}$ are their distances. A numerical minimisation gives the angles of the table for every $n$ from 2 to 6. For six, the octahedron makes all positions equivalent. For five it does not, and the minimum is shallow: a square pyramid is worse by only about $0.14\%$. This is one reason why molecules with five domains often exchange their positions easily.

Real electron pairs are not point charges, and part of their mutual avoidance comes from the Pauli principle, which keeps electrons of the same spin apart. The sphere is a model of the geometry, not a calculation of the energy.

## Lone pairs take more room

A bonding pair is attracted by two nuclei and stretched out between them. A lone pair is held by one nucleus only, stays close to the central atom and spreads sideways. The repulsions decrease in the order

$$
\text{lone–lone} > \text{lone–bond} > \text{bond–bond}
$$

Domains of multiple bonds also need more room than those of single bonds. Two consequences follow.

**Bond angles shrink.** Methane, ammonia and water all have four domains. The measured angles are $109.5^\circ$ in $\mathrm{CH_4}$ (no lone pair), $107.3^\circ$ in $\mathrm{NH_3}$ (one) and $104.5^\circ$ in $\mathrm{H_2O}$ (two).

**Lone pairs choose their place when positions differ.** In a trigonal bipyramid an *axial* domain has three neighbours at $90^\circ$; an *equatorial* one has only two, and two more at a comfortable $120^\circ$. Lone pairs go to the equatorial positions. In an octahedron all six positions are equivalent, so the first lone pair can go anywhere, and the second goes opposite to it.

## Worked examples

**Dichloroiodate ion, $\mathrm{ICl_2^-}$.** The Lewis structure has two bonds and three lone pairs on iodine, so $n = 5$. The three lone pairs take the equatorial positions, and the chlorine atoms are left on the axis. The ion is linear, $\mathrm{AX_2E_3}$, although its domain geometry is a trigonal bipyramid.

**Bromine trifluoride, $\mathrm{BrF_3}$.** Bromine has $7$ valence electrons and shares three with fluorine; four remain, two lone pairs. With $n = 5$ there are three ways to place them. Count the pairs of domains at $90^\circ$ in each:

| Lone pairs at | lone–lone | lone–bond | bond–bond |
|---|---|---|---|
| both equatorial | 0 | 4 | 2 |
| one axial, one equatorial | 1 | 3 | 2 |
| both axial | 0 | 6 | 0 |

The second arrangement has a lone–lone contact at $90^\circ$, the worst kind. The third has more lone–bond contacts than the first. The first wins: the molecule is T-shaped, and because the lone pairs push the axial bonds, the F–Br–F angles are a little below $90^\circ$.

**Ethanenitrile, $\mathrm{CH_3CN}$.** Larger molecules are treated one centre at a time. The $\mathrm{CH_3}$ carbon has four domains and is tetrahedral. The other carbon has two, a single and a triple bond, so the C–C≡N chain is straight.

## Checks with measured angles

*Methanal.* In $\mathrm{H_2CO}$ carbon has three domains, one of them a double bond. The larger double bond pushes the C–H bonds together: the measured angles are $121^\circ$ for H–C–O and $118^\circ$ for H–C–H. Their sum, $2\times121^\circ + 118^\circ = 360^\circ$, confirms that the molecule is planar.

*Ammonia.* From the H–N–H angle $\alpha = 107.3^\circ$ we can find how far the lone pair pushes the bonds away. Let $\beta$ be the angle between each N–H bond and the threefold axis. Two bonds separated by $120^\circ$ around the axis have $\cos\alpha = \cos^2\beta + \sin^2\beta\cos120^\circ = 1 - \tfrac32\sin^2\beta$, so

$$
\sin^2\beta = \frac{2(1-\cos\alpha)}{3} = 0.865
$$

which gives $\beta = 68.4^\circ$. The lone pair points the opposite way along the axis, at $180^\circ - 68.4^\circ = 111.6^\circ$ from each bond. This is more than $109.5^\circ$, while the angles between bonds are less: the lone pair takes the space that the bonds give up.

## Common mistakes and limits

- **Naming the domain geometry instead of the shape.** Water has a tetrahedral arrangement of domains, but the molecule is bent.
- **Counting a double bond twice.** In $\mathrm{CO_2}$ carbon has two domains, not four, and the molecule is linear.
- **Forgetting lone pairs because the formula looks symmetrical.** $\mathrm{BF_3}$ is planar, $\mathrm{NH_3}$ a pyramid and $\mathrm{BrF_3}$ a T, all of the type "one atom and three others". The formula is not enough; draw the Lewis structure first.
- **Expecting exact angles.** The model gives ideal angles and the direction of the deviation, not its size. It does not predict that the angle falls from $104.5^\circ$ in $\mathrm{H_2O}$ to $92.1^\circ$ in $\mathrm{H_2S}$, though both have two bonds and two lone pairs.
- **Applying it to every element.** The model works best for main-group atoms with small, clearly directed bonds. In the gas phase $\mathrm{BaF_2}$ is bent (about $108^\circ$), although two domains predict a line. $\mathrm{TeCl_6^{2-}}$ has six bonds and a lone pair but is a regular octahedron. In most transition-metal complexes the $d$ electrons do not act as lone pairs, and shapes need other explanations: $\mathrm{PtCl_4^{2-}}$ is square planar.

VSEPR is also silent about bond lengths, bond strengths and why bonds form at all. It takes the bonds as given and arranges them.

## Connections

The starting point is always a Lewis structure; if there are several *resonance* forms, any of them gives the same number of domains in ordinary cases. *Molecular polarity* combines the shapes found here with the polarity of each bond. *Valence bond theory and hybridisation* describes the same directions with orbitals. The *halogens* and the *noble gases* supply many examples with five and six domains, and *molecular symmetry in chemistry* classifies the shapes with the tools of group theory.
