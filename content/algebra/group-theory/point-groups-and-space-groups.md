---
id: algebra/group-theory/point-groups-and-space-groups
title: "Point groups and space groups"
summary: "Symmetry groups of molecules and crystals, combining rotations, reflections and translations."
prerequisites: [algebra/group-theory/finite-groups, algebra/group-theory/group-representations]
tags: [group-theory, symmetry, molecules, crystals]
aliases: [gruppi puntuali e gruppi spaziali, gruppi puntuali, gruppi spaziali]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Molecules and crystals are invariant under certain rotations, reflections and translations. The set of such operations is a group, and its classification organises the vibrations, electronic states and spectra of the system.

## Point groups

A point group is a finite group of isometries of space that all leave one point fixed. The elements are rotations $C_n$ by $2\pi/n$, reflections $\sigma$, inversion $i$, and improper rotations $S_n$ (a rotation followed by a reflection in the perpendicular plane). A molecule has a point group as its symmetry group. The main families are $C_n$ (one rotation axis), $C_{nv}$ (axis plus $n$ mirror planes containing it, of order $2n$), $C_{nh}$, $D_n$, $D_{nh}$, and the polyhedral groups $T_d$, $O_h$ and $I_h$ for the tetrahedron, octahedron or cube, and icosahedron. In a crystal, translational symmetry allows only rotations of order $1,2,3,4,6$, which gives $32$ crystallographic point groups.

## Space groups

A crystal is invariant under a lattice of translations $\vec T=n_1\vec a_1+n_2\vec a_2+n_3\vec a_3$, with integers $n_i$ and lattice vectors $\vec a_i$. A space group is the full group of isometries preserving the crystal; it contains the translation subgroup as a normal subgroup, and its quotient is a point group. Symmetries may also combine a rotation or reflection with a fractional translation (screw axes and glide planes). There are $14$ Bravais lattices and $230$ space groups in three dimensions (219 if mirror images are identified). Bloch's theorem, which labels electron states by a crystal momentum $\vec k$, is the statement that the irreps of the translation group are plane waves $e^{i\vec k\cdot\vec T}$.

## Worked example: water

The water molecule belongs to $C_{2v}$, of order $4$: the identity $E$, a rotation $C_2$ about the axis through the oxygen atom, a mirror plane $\sigma_v(xz)$ perpendicular to the molecule and a mirror plane $\sigma_v'(yz)$ containing the molecule. The character table is

| | $E$ | $C_2$ | $\sigma_v(xz)$ | $\sigma_v'(yz)$ |
|---|---|---|---|---|
| $A_1$ | 1 | 1 | 1 | 1 |
| $A_2$ | 1 | 1 | $-1$ | $-1$ |
| $B_1$ | 1 | $-1$ | 1 | $-1$ |
| $B_2$ | 1 | $-1$ | $-1$ | 1 |

Take the two O–H bond stretches as a basis. $E$ leaves both unchanged ($\chi=2$), $C_2$ and $\sigma_v(xz)$ exchange them ($\chi=0$), and $\sigma_v'(yz)$ leaves both unchanged ($\chi=2$). With [character theory](character-theory.md), $n_{A_1}=\tfrac14(2+0+0+2)=1$, $n_{A_2}=\tfrac14(2+0-0-2)=0$, $n_{B_1}=\tfrac14(2-0+0-2)=0$ and $n_{B_2}=\tfrac14(2-0-0+2)=1$. So the stretches span $A_1\oplus B_2$: one symmetric and one antisymmetric stretching mode, both seen in infrared and Raman spectra.

## Limits and uses

If the molecule is a linear molecule, such as $\mathrm{CO_2}$, the group has infinite order ($D_{\infty h}$) and the finite classification no longer suffices. Point groups determine the splitting of atomic levels by a crystal field, the number of independent elastic constants and the allowed tensor properties of a crystal (Neumann's principle). Space groups also enter band-structure calculations, where at special points of the Brillouin zone the little group (the operations that leave $\vec k$ unchanged up to a reciprocal lattice vector) is larger than at a general point, and its irreps label the bands.
