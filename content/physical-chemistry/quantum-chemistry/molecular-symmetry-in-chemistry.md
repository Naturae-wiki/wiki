---
id: physical-chemistry/quantum-chemistry/molecular-symmetry-in-chemistry
title: "Molecular symmetry in chemistry"
summary: "Finding the point group of a molecule, and using character tables to combine orbitals and to classify vibrations as infrared or Raman active."
prerequisites: [general-chemistry/chemical-bonding/vsepr-theory, algebra/group-theory/point-groups-and-space-groups, algebra/group-theory/character-theory]
tags: [quantum-chemistry, molecular-symmetry, point-groups, character-tables, vibrational-spectroscopy, selection-rules]
aliases: ["Simmetria molecolare", "Gruppi puntuali delle molecole", "Orbitali adattati alla simmetria"]
references:
  - title: "Molecular symmetry"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Molecular_symmetry"
    license: "CC-BY-SA-4.0"
    note: "Point groups and operations of the example molecules, meaning of the labels A, B, E, T, g, u, modes of ammonia, activity in methane and in W(CO)6, chirality and improper axes."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Is a molecule $\mathrm{AX_3}$ flat, like $\mathrm{BF_3}$, or a pyramid, like $\mathrm{NH_3}$? One way to find out is to count the bands in its infrared spectrum. No force constant is needed, and no quantum calculation: the number of bands that *can* appear follows from the symmetry of the shape alone.

Symmetry works in chemistry as a filter. It does not say how large an energy or an intensity is, but it says which of them must be exactly zero. An orbital of one atom can combine with some orbitals of its neighbours and not with others; a vibration can absorb light or cannot. The procedure is always the same: find the point group of the molecule, see how the objects of interest are shuffled by its operations, and read the answer in the character table. The [point groups](../../algebra/group-theory/point-groups-and-space-groups.md) and the [characters](../../algebra/group-theory/character-theory.md) themselves have their own pages. Here they are put to work.

## Finding the point group

Start from the real shape, given by [VSEPR](../../general-chemistry/chemical-bonding/vsepr-theory.md) or by experiment, not from the Lewis structure on paper. Then ask the questions of the figure in order, and stop at the first group reached.

![Decision tree for the point group of a molecule. First ask if it is linear, then if it has several axes of order three or more, then if it has any rotation axis, then if there are n twofold axes at right angles to the main axis Cn. Each answer leads to a short list of groups, distinguished by mirror planes, with an example.](../../../figures/physical-chemistry/quantum-chemistry/finding-the-point-group.svg)

Three examples show how it goes.

- **Ammonia**, a trigonal pyramid. Not linear; one $C_3$ axis through N; no $C_2$ perpendicular to it; no horizontal plane, but three vertical planes, each through one N–H bond. The group is $C_{3v}$, with six operations: $E$, two rotations and three reflections.
- **Boron trifluoride**, a flat triangle. The $C_3$ axis is perpendicular to the plane of the molecule, and each B–F bond lies on a $C_2$ axis. The plane of the molecule is $\sigma_h$. The group is $D_{3h}$, with twelve operations.
- **Allene**, $\mathrm{H_2C{=}C{=}CH_2}$. The two $\mathrm{CH_2}$ groups lie in perpendicular planes. The C–C–C line is a $C_2$ axis, and two more $C_2$ axes cross it at right angles in the centre. The planes of the two $\mathrm{CH_2}$ groups are $\sigma_d$. There is no $\sigma_h$, so the group is $D_{2d}$.

The group already answers two questions. A molecule can have a permanent **dipole moment** only if no operation moves the dipole vector: this allows $C_1$, $C_s$, $C_n$ and $C_{nv}$ (with $C_{\infty v}$) and excludes the rest. A rigid molecule is **chiral** if and only if its group contains no improper rotation $S_n$, counting $\sigma=S_1$ and $i=S_2$ among them.

## Reading a character table

These are the tables of the two groups needed below.

| $C_{3v}$ | $E$ | $2C_3$ | $3\sigma_v$ | |
|---|---|---|---|---|
| $A_1$ | 1 | 1 | 1 | $z$; $x^2+y^2$, $z^2$ |
| $A_2$ | 1 | 1 | $-1$ | $R_z$ |
| $E$ | 2 | $-1$ | 0 | $(x,y)$, $(R_x,R_y)$; $(x^2-y^2,xy)$, $(xz,yz)$ |

| $D_{3h}$ | $E$ | $2C_3$ | $3C_2$ | $\sigma_h$ | $2S_3$ | $3\sigma_v$ | |
|---|---|---|---|---|---|---|---|
| $A_1'$ | 1 | 1 | 1 | 1 | 1 | 1 | $x^2+y^2$, $z^2$ |
| $A_2'$ | 1 | 1 | $-1$ | 1 | 1 | $-1$ | $R_z$ |
| $E'$ | 2 | $-1$ | 0 | 2 | $-1$ | 0 | $(x,y)$; $(x^2-y^2,xy)$ |
| $A_1''$ | 1 | 1 | 1 | $-1$ | $-1$ | $-1$ | |
| $A_2''$ | 1 | 1 | $-1$ | $-1$ | $-1$ | 1 | $z$ |
| $E''$ | 2 | $-1$ | 0 | $-2$ | 1 | 0 | $(R_x,R_y)$; $(xz,yz)$ |

Each row is a symmetry type, an irreducible representation (irrep). $A$ and $B$ denote single functions, $E$ pairs of equal energy, $T$ triplets; one and two primes mean symmetric and antisymmetric under $\sigma_h$, and in groups with a centre the subscripts $g$ and $u$ mean even and odd under inversion. (The same letter $E$ is used for the identity.) The last column says how coordinates, rotations and products of coordinates transform. The orbitals $p_x,p_y,p_z$ behave like $x,y,z$, and an $s$ orbital on the central atom always belongs to the first row.

## Combining orbitals: the example of ammonia

**The rule.** An integral $\int f\,g\,\dd^3r$ over all space is a number, so no symmetry operation can change it. If $f$ and $g$ belong to different irreps, this is possible only when the integral is zero. The Hamiltonian is unchanged by every operation of the group, and so $\int f h g\,\dd^3r$ vanishes too. Therefore *only orbitals of the same irrep combine into molecular orbitals*. The hydrogen orbitals of ammonia must first be arranged in groups that belong to an irrep, called **symmetry-adapted combinations**.

**Which irreps?** Let $h_1,h_2,h_3$ be the $1s$ orbitals of the three hydrogens. The character of an operation is the number of orbitals that stay in place: $3$ for $E$, $0$ for $C_3$, $1$ for $\sigma_v$. With $n_a=\frac1{|G|}\sum_g\chi_a(g)\chi(g)$, where $|G|$ is the number of operations,

$$
n_{A_1}=\tfrac16(3+0+3)=1,\quad n_{A_2}=\tfrac16(3+0-3)=0,\quad n_E=\tfrac16(6+0+0)=1 .
$$

**Which combinations?** Apply each operation to $h_1$, multiply by the character of the wanted irrep and add. The identity leaves $h_1$; the rotations give $h_2$ and $h_3$; the three reflections give $h_1$, $h_2$ and $h_3$. For $A_1$ all characters are $1$ and the sum is $2(h_1+h_2+h_3)$. For $E$ it is $2h_1-h_2-h_3$. The second member of the pair must be orthogonal to the first and to the $A_1$ sum, which leaves $h_2-h_3$. Normalised with neglect of overlap, they are the combinations drawn here.

![The three combinations of hydrogen 1s orbitals in ammonia, seen along the threefold axis with the nitrogen atom in the middle. Filled and open circles have opposite signs and areas proportional to the squared coefficients. The first, all of one sign, belongs to A1. The other two form an E pair: one is large on h1 with the opposite sign on h2 and h3, the other has opposite signs on h2 and h3 and nothing on h1.](../../../figures/physical-chemistry/quantum-chemistry/hydrogen-combinations-of-ammonia.svg)

**The result.** Nitrogen offers $2s$ and $2p_z$ ($A_1$) and the pair $(2p_x,2p_y)$ ($E$). The $A_1$ sum mixes with $2s$ and $2p_z$ and gives three orbitals of type $a_1$. The $E$ pair mixes with $(2p_x,2p_y)$ and gives a bonding and an antibonding pair of type $e$. The problem with seven orbitals has become one with three and two identical ones with two. The eight valence electrons fill the lowest $a_1$, the bonding $e$ pair and the second $a_1$, which is mostly the lone pair. Bonding electrons thus have two different energies, although the three N–H bonds are equivalent.

## Which vibrations are seen?

A normal mode with coordinate $Q$ is excited from its ground state by light only if a certain integral differs from zero.

- **Infrared absorption** needs a change of the dipole moment, and the integral contains $x$, $y$ or $z$. The ground vibrational state is totally symmetric and the first excited state transforms like $Q$. So a mode is infrared active if its irrep contains $x$, $y$ or $z$.
- **Raman scattering** needs a change of the polarisability, the ease with which a field deforms the electron cloud. It transforms like the products $x^2,xy,\dots$ So a mode is Raman active if its irrep contains one of them.

**Boron trifluoride.** It has $3\times4-6=6$ modes. For each operation multiply the number of atoms left in place by the contribution of one atom, which is $3$, $0$, $-1$, $1$, $-2$, $1$ in the order of the table:

| | $E$ | $2C_3$ | $3C_2$ | $\sigma_h$ | $2S_3$ | $3\sigma_v$ |
|---|---|---|---|---|---|---|
| atoms in place | 4 | 1 | 2 | 4 | 1 | 2 |
| $\chi_{3N}$ | 12 | 0 | $-2$ | 4 | $-2$ | 2 |

Decomposition gives $A_1'+A_2'+3E'+2A_2''+E''$. Remove the translations ($E'+A_2''$) and the rotations ($A_2'+E''$):

$$
\Gamma_\text{vib}=A_1'+2E'+A_2'' .
$$

Check: $1+2\times2+1=6$ modes. The infrared-active ones are $A_2''$ and the two $E'$, *three* bands. The Raman-active ones are $A_1'$ and the two $E'$. The $A_1'$ mode, in which all bonds stretch together, keeps the dipole at zero and is absent from the infrared.

**Ammonia.** The same steps in $C_{3v}$ start from $\chi_{3N}=(12,0,2)$ and lead to $2A_1+2E$. Every one of them contains both a coordinate and a product, so *four* fundamentals are active in both spectra. This is the test promised at the start: four infrared fundamentals exclude a flat triangle with three equal bonds, and a strong Raman band missing from the infrared points to it.

## Checks: two more cases

**Molecules with a centre of inversion.** Under $i$ the coordinates $x,y,z$ change sign ($u$), and their products do not ($g$). No irrep can be both, so no mode is active in both spectra: the **rule of mutual exclusion**. In $\mathrm{CO_2}$ the symmetric stretch is $g$ and appears only in the Raman spectrum; the antisymmetric stretch and the bend are $u$ and appear only in the infrared. Bent $\mathrm{SO_2}$ has no centre, and all its modes appear in both.

**High symmetry hides bands.** In octahedral $\mathrm{W(CO)_6}$ the six C–O stretches span $A_{1g}+E_g+T_{1u}$. Only $T_{1u}$ contains $x,y,z$, so six bonds give a single infrared C–O fundamental.

## Common mistakes and limits

- **Working on the drawing.** The letters of a formula written flat have more planes than the molecule. Ammonia is not $D_{3h}$.
- **Forgetting the weights of the classes.** The sums run over operations: two rotations count twice.
- **Taking the number of modes for the number of bands.** Modes of a degenerate pair have the same frequency and give one band.
- **Reading "active" as "strong".** Symmetry gives permission. The intensity may still be too small to see. The converse is safer, but overtones, combinations of modes and collisions in a dense gas can produce weak bands that the rule for fundamentals does not foresee.
- **Forgetting motion.** Ammonia turns inside out rapidly, and hydrogen peroxide passes easily between its two mirror-image $C_2$ forms, so these cannot be separated at room temperature. The point group describes a rigid equilibrium shape.
- **Expecting energies.** The table says that ammonia has an $a_1$ and an $e$ level. Their order needs a calculation or a measurement.

## Connections

This page applies [character theory](../../algebra/group-theory/character-theory.md) to shapes predicted by [VSEPR](../../general-chemistry/chemical-bonding/vsepr-theory.md). The separation of σ and π orbitals in the *Hückel method* is the simplest case of the same filter. *Ligand field theory* uses combinations of six ligand orbitals in $O_h$, *colour and electronic spectra of complexes* uses the $g$ and $u$ labels to explain weak colours, and *infrared spectroscopy* deals with the frequencies, which symmetry alone cannot give.
