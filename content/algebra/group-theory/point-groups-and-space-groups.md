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
references:
  - title: "Space group"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Space_group"
    license: "CC-BY-SA-4.0"
    note: "230 space groups (219 up to chirality), 14 Bravais lattices, 32 crystallographic point groups, 7 crystal systems, 17 wallpaper groups, Fedorov and Schoenflies (1891)."
---

Molecules and crystals are left unchanged by certain rotations, reflections and translations. The set of such operations is a group, and knowing which group it is organises the vibrations, electronic states and spectra of the system before any detailed calculation. The picture to keep in mind is a molecule sitting at the origin: every symmetry operation moves its atoms onto identical atoms, and at least one point, the centre of mass, never moves. In a crystal the pattern repeats without end, so translations join the rotations and reflections.

## Point groups

A point group is a group of isometries of space (maps that preserve distances) that all leave one point fixed. Each element is an orthogonal $3\times3$ matrix, and the finite point groups are built from four kinds of operation, written in the Schoenflies notation used by chemists:

- $C_n$, a rotation by $2\pi/n$ about an axis; the axis of highest $n$ is the principal axis;
- $\sigma$, a reflection in a plane: $\sigma_h$ if the plane is perpendicular to the principal axis, $\sigma_v$ or $\sigma_d$ if it contains it;
- $i$, the inversion $\vec r\mapsto-\vec r$;
- $S_n$, an improper rotation: $C_n$ followed by $\sigma_h$. In this language $S_1=\sigma$ and $S_2=i$.

The main families are $C_n$ (one $n$-fold axis), $C_{nv}$ (the axis plus $n$ mirror planes containing it, order $2n$), $C_{nh}$ (the axis plus a perpendicular mirror), $S_{2n}$, $D_n$ ($n$ twofold axes perpendicular to the principal one), $D_{nh}$ and $D_{nd}$, and the high-symmetry groups: $T$ and $T_d$ of the tetrahedron, $T_h$ ($T$ combined with the inversion), $O$ and $O_h$ of the cube and octahedron, and $I$ and $I_h$ of the icosahedron and dodecahedron. Linear molecules have the infinite groups $C_{\infty v}$ (for example $\mathrm{HCl}$) or $D_{\infty h}$ (for example $\mathrm{CO_2}$).

## The crystallographic restriction

A crystal cannot have every point group. Its translations form a lattice $\vec T=n_1\vec a_1+n_2\vec a_2+n_3\vec a_3$, with integers $n_i$ and lattice vectors $\vec a_i$, and any rotation $R$ that is a symmetry of the crystal must map the lattice to itself.

**Derivation.** Write $R$ in the basis $\vec a_1,\vec a_2,\vec a_3$. Since $R\vec a_j$ is again a lattice vector, it is an integer combination of the $\vec a_i$: every entry of the matrix is an integer, so its trace is an integer. The trace does not depend on the basis, and in an orthonormal basis with the rotation axis along $z$ the matrix of a rotation by $\theta$ has trace $1+2\cos\theta$. Hence $2\cos\theta$ must be an integer, one of $-2,-1,0,1,2$, which gives $\theta=\pi,\ 2\pi/3,\ \pi/2,\ \pi/3,\ 0$: only rotations of order $n=1,2,3,4,6$ are allowed. Fivefold and sevenfold axes, and anything of order above six, are forbidden in a periodic crystal.

![The value of 2 cos(2π/n) for rotation orders n from 1 to 8, against dashed lines at the integers −2 to 2: filled markers for n = 1, 2, 3, 4, 6 lie on integers, open markers for n = 5, 7, 8 do not](../../../figures/algebra/group-theory/crystallographic-restriction.svg)

The figure shows the test at work: $2\cos(2\pi/5)\approx0.62$, $2\cos(2\pi/7)\approx1.25$ and $2\cos(2\pi/8)\approx1.41$ fall between the allowed integer levels. Combining only the allowed axes with reflections and inversion gives exactly $32$ crystallographic point groups, which are sorted into $7$ crystal systems (triclinic, monoclinic, orthorhombic, tetragonal, trigonal, hexagonal, cubic).

## Space groups

A space group is the full group of isometries that preserve an infinite crystal. Its elements are pairs $\{R|\vec t\}$ acting as $\vec r\mapsto R\vec r+\vec t$. The pure translations $\{\mathbb 1|\vec T\}$ form a normal subgroup, and the quotient of the space group by it is a crystallographic point group, the point group of the crystal. The translation part need not be a lattice vector: a screw axis combines a rotation with a fractional translation along the axis, and a glide plane combines a reflection with a fractional translation parallel to the plane. Because of these, the point group is in general a quotient but not a subgroup of the space group.

In three dimensions there are $14$ Bravais lattices and $230$ space groups, or $219$ if a group and its mirror image are counted as one. The list was found independently by Fedorov and Schoenflies in 1891 and settled by 1892 after they compared their results. In two dimensions the analogous count gives the $17$ wallpaper groups. The irreps of the abelian translation group are the plane waves $e^{i\vec k\cdot\vec T}$, and this is Bloch's theorem: electron and phonon states in a crystal are labelled by a crystal momentum $\vec k$ in the Brillouin zone.

## Worked example: vibrations of water

The water molecule belongs to $C_{2v}$, of order $4$: the identity $E$, a rotation $C_2$ about the $z$ axis through the oxygen atom and bisecting the H–O–H angle, a mirror plane $\sigma_v(xz)$ perpendicular to the plane of the molecule and a mirror plane $\sigma_v'(yz)$ containing the molecule. The group is abelian, so each element is a class and every irrep is one-dimensional:

| | $E$ | $C_2$ | $\sigma_v(xz)$ | $\sigma_v'(yz)$ | |
|---|---|---|---|---|---|
| $A_1$ | 1 | 1 | 1 | 1 | $z$ |
| $A_2$ | 1 | 1 | $-1$ | $-1$ | $R_z$ |
| $B_1$ | 1 | $-1$ | 1 | $-1$ | $x$, $R_y$ |
| $B_2$ | 1 | $-1$ | $-1$ | 1 | $y$, $R_x$ |

The last column shows how the coordinates and the rotations $R_x,R_y,R_z$ transform.

Take as basis all $3N=9$ Cartesian displacements of the three atoms. Only atoms that stay in place contribute to the character, and each contributes the trace of the $3\times3$ matrix of the operation: $3$ for $E$, $1+2\cos\pi=-1$ for $C_2$, $1$ for a reflection. $E$ leaves 3 atoms in place, $C_2$ only the oxygen, $\sigma_v(xz)$ only the oxygen, $\sigma_v'(yz)$ all 3. So $\Gamma_{3N}=(9,-1,1,3)$ and, with *[character theory](character-theory.md)*,

$$
n_{A_1}=\tfrac14(9-1+1+3)=3,\quad n_{A_2}=\tfrac14(9-1-1-3)=1,\quad n_{B_1}=\tfrac14(9+1+1-3)=2,\quad n_{B_2}=\tfrac14(9+1-1+3)=3 .
$$

Subtract the three translations ($A_1+B_1+B_2$) and the three rotations ($A_2+B_1+B_2$): the vibrations span $2A_1+B_2$. These are the symmetric stretch and the bend (both $A_1$) and the antisymmetric stretch ($B_2$). The two O–H stretches alone have characters $(2,0,0,2)$ and span $A_1\oplus B_2$, consistent with this. A mode is infrared active if it transforms like $x$, $y$ or $z$, and all three modes of water are, since $A_1$ and $B_2$ both appear in the last column.

## Checks, mistakes and uses

**Checks.** The number of vibrations must come out as $3N-6$ for a non-linear molecule: here $9-6=3$, matching $2A_1+B_2$. For a linear molecule one rotation is missing and the count is $3N-5$, so $\mathrm{CO_2}$ has $4$ modes; its group $D_{\infty h}$ is infinite and the finite tables no longer apply directly.

**Common mistakes.** The labels $B_1$ and $B_2$ swap if the molecule is placed in the $xz$ plane instead of the $yz$ plane, so the axis convention must be stated. The point group of a whole crystal is not the same as the site symmetry of one atom in it, which is usually smaller. Quasicrystals, with fivefold or tenfold diffraction patterns, do not contradict the restriction above: they are ordered but not periodic, so they have no lattice of translations.

**Uses.** Point groups determine how atomic levels split in a crystal field (see the $d$-level example in *[character theory](character-theory.md)*), the number of independent elastic and piezoelectric constants, and the tensor properties a crystal may have (Neumann's principle). Space groups enter band-structure calculations, where at special points of the Brillouin zone the little group of $\vec k$ labels the degeneracies of the bands. The underlying abstract groups are those of *[finite groups](finite-groups.md)*, and their matrices come from *[group representations](group-representations.md)*; continuous rotations are treated in *[SO(3)](../lie-groups-and-lie-algebras/so3-group.md)*.
