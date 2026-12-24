---
id: quantum-mechanics/symmetries/degeneracy-and-symmetry
title: Degeneracy and symmetry
summary: How symmetry groups of the Hamiltonian explain degenerate energy levels through irreducible representations.
prerequisites:
  - quantum-mechanics/symmetries/rotations
tags: [quantum-mechanics, symmetries, degeneracy, group-representations]
aliases: [degenerazione e simmetria, degenerazione dei livelli energetici]
references:
  - title: Degenerate energy levels
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Degenerate_energy_levels
    license: CC-BY-SA-4.0
    note: Checked the link between degree of degeneracy and dimension of the irreducible representations, accidental degeneracy, the box levels (5,5), (1,7), (7,1) and splitting by perturbations.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Several different states of a system often have exactly the same energy. Such a level is called **degenerate**. The coincidence is rarely an accident. If turning or reflecting a system leaves its Hamiltonian unchanged, then turning or reflecting a stationary state gives another state of the same energy. The theory of group representations makes this remark quantitative: it tells how many states a level must contain, and what happens to it when the symmetry is reduced.

## The idea in words

Take a square drum with a vibration that has one vertical nodal line. Turn the drum by $90^\circ$. The drum looks the same, but the nodal line is now horizontal. The two vibrations are different, yet nothing in the drum distinguishes one from the other, so they must have the same frequency.

The symmetry operations sort the states into families. The members of a family are changed into one another, or into combinations of one another, and never into anything outside the family. All members of one family share one energy. The possible sizes of the families depend only on the symmetry and not on the forces, which is why the same patterns occur in very different systems.

## Precise statement

Let $G$ be a [group](../../algebra/group-theory/groups-and-subgroups.md) of operations $g$, such as the rotations and reflections that leave a system unchanged. Each acts on states through a unitary operator $U(g)$, with $U(g)U(h)=U(gh)$ (for half-integer angular momentum an extra sign can appear; it matters only for the remark on commuting operations below). $G$ is a **symmetry group** of the Hamiltonian $H$ if

$$
U(g)\,H=H\,U(g)\qquad\text{for every }g\text{ in }G .
$$

The **degree of degeneracy** of a level $E$ is the number $d$ of linearly independent states of energy $E$, that is the dimension of the space $\mathcal V_E$ that they span. It is a pure number.

A [representation](../../algebra/group-theory/group-representations.md) of $G$ is a set of matrices $D(g)$ that multiply like the operations: $D(g)D(h)=D(gh)$. It is **irreducible** if no smaller subspace, other than the zero vector, is mapped into itself by all the matrices. Then:

1. Every $\mathcal V_E$ carries a representation of $G$.
2. If one state of an irreducible family is stationary, all its members have the same energy, and the symmetry forces a degeneracy at least equal to the dimension of the representation.
3. Two levels that belong to different irreducible representations have no reason to coincide. If they do, the degeneracy is called **accidental** with respect to $G$.

## Derivation

**The level carries a representation.** Let $|1\rangle,\dots,|d\rangle$ be an orthonormal basis of $\mathcal V_E$. For any $g$, $HU(g)|a\rangle=U(g)H|a\rangle=E\,U(g)|a\rangle$, so $U(g)|a\rangle$ is again in $\mathcal V_E$ and can be expanded in the basis:

$$
U(g)|a\rangle=\sum_{b=1}^d|b\rangle\,D_{ba}(g),\qquad D_{ba}(g)=\langle b|U(g)|a\rangle .
$$

Applying first $h$ and then $g$, $U(g)U(h)|a\rangle=\sum_{b,c}|c\rangle D_{cb}(g)D_{ba}(h)$. This must equal $U(gh)|a\rangle=\sum_c|c\rangle D_{ca}(gh)$, so $D(gh)=D(g)D(h)$.

**One irreducible family, one energy.** Conversely, let $\mathcal W$ be a finite-dimensional space of states that is mapped into itself by $H$ and by all the $U(g)$, and suppose that the $U(g)$ act irreducibly on it. $H$ has at least one eigenvector in $\mathcal W$, with some eigenvalue $E$. The set of all vectors of $\mathcal W$ with this eigenvalue is mapped into itself by the $U(g)$, by the argument above. As it is not zero and $\mathcal W$ is irreducible, it is the whole of $\mathcal W$. This is Schur's lemma applied to $H$.

If the space $\mathcal V_E$ is reducible, it splits into irreducible parts. Nothing in the symmetry ties these parts together. A small change of $H$ that respects $G$ can move their energies apart, whereas it can never split an irreducible part.

**Rotations.** For a rotation invariant $H$, the $2j+1$ states of a multiplet with total angular momentum $j$ form an irreducible representation. The ladder operators, which are combinations of the generators of rotations, lead from any $m$ to any other, so no smaller set is closed. This recovers the result on the page on [rotations](rotations.md): a level of a central potential has at least $2\ell+1$ states.

**Commuting operations.** If all the operators $U(g)$ commute with one another, those acting on $\mathcal V_E$ have a common eigenvector. That eigenvector spans an invariant line, so every irreducible representation has dimension one. Such a symmetry labels states but forces no degeneracy. Degeneracy needs symmetry operators that do not commute. The operators matter here, not only the operations: half turns about the $x$ and $y$ axes commute, but on a spin one-half they are represented by $-\mathrm i\sigma_x$ and $-\mathrm i\sigma_y$ (with the *Pauli matrices*), which do not, and they force a double level.

## Worked example: a square box

An electron moves in a square box of side $L=1.00\unit{nm}$ with impenetrable walls and with its centre at the origin. The energies are

$$
E_{n_xn_y}=E_1(n_x^2+n_y^2),\qquad E_1=\frac{\pi^2\hbar^2}{2mL^2}=0.376\unit{eV},\qquad n_x,n_y=1,2,3,\dots
$$

and the states $\psi_{n_xn_y}=f_{n_x}(x)f_{n_y}(y)$ are products of $\cos(n\pi x/L)$ for odd $n$ and $\sin(n\pi x/L)$ for even $n$. The symmetry group has eight elements, four rotations and four reflections. Its irreducible representations have dimensions $1,1,1,1,2$; the squares add up to $8$, as they must for a [finite group](../../algebra/group-theory/finite-groups.md).

**The pair (2,1), (1,2)** at $1.88\unit{eV}$. The rotated function is $\psi(R^{-1}\vec r)$, and for a turn by $90^\circ$ this is $\psi(y,-x)$. Since $f_2$ is odd and $f_1$ even, $\psi_{21}\to\psi_{12}$ and $\psi_{12}\to-\psi_{21}$. The reflection $x\to-x$ changes the sign of $\psi_{21}$ only. In the basis $(\psi_{21},\psi_{12})$ the matrices are

$$
D(R_{90})=\begin{pmatrix}0&-1\\1&0\end{pmatrix},\qquad D(\text{reflection})=\begin{pmatrix}-1&0\\0&1\end{pmatrix} .
$$

The eigenvectors of the second are the two basis vectors, and the first exchanges them. There is no common eigenvector, so the representation is irreducible and the degeneracy is forced.

**The pair (3,1), (1,3)** at $3.76\unit{eV}$. Both functions are even, and the turn simply exchanges them. The combinations $\psi_{31}+\psi_{13}$ and $\psi_{31}-\psi_{13}$ are each mapped to themselves, the second with a factor $-1$. These are two different one-dimensional representations. The symmetry of the square does not explain why they have equal energies.

**A test.** Place a square bump of side $0.30\unit{nm}$ and height $1.00\unit{eV}$ at the centre. It respects all eight operations. The figure shows the levels obtained by numerical diagonalization. The pair (2,1), (1,2) moves to $1.96\unit{eV}$ and stays a pair. The pair (3,1), (1,3) splits into $3.78$ and $4.12\unit{eV}$. The upper state is the sum, which is large at the centre; the difference vanishes there and hardly feels the bump. If the box is also stretched by $3\%$ along $x$ and compressed by the same factor along $y$, only the reflections $x\to-x$, $y\to-y$ and their product remain. They commute, and every pair splits.

![Three columns of energy levels. Square box: levels at 1.88, 3.76 and 4.89 eV are double. With a square bump at the centre only the dashed pair at 3.76 eV splits. When the box is also stretched, all pairs split](../../../figures/quantum-mechanics/symmetries/square-box-symmetry-breaking.svg)

The degeneracy at $3.76\unit{eV}$ has a cause after all. In the empty box the energy of the motion along $x$ and that along $y$ are conserved separately. The operator $H_x-H_y$ commutes with $H$ and turns the sum into a multiple of the difference, so the two must have the same energy. The bump destroys this extra conservation law. A larger, less visible symmetry of this kind is called **hidden** or dynamical. Other coincidences are matters of arithmetic: $5^2+5^2=7^2+1^2=1^2+7^2=50$ makes a level of three states.

## Reducing the symmetry

The example shows a general procedure. When a perturbation keeps only a subgroup of $G$, take the matrices $D(g)$ of the level for the operations that remain and split them into irreducible representations of the subgroup. Each part may acquire its own energy.

- An atom in a uniform magnetic field, with its spin left aside, keeps, among the rotations, only those about the field. These commute, so a level with angular momentum $\ell$ can split completely into $2\ell+1$ levels, as in the [Zeeman effect](../../atomic-molecular-optical-physics/one-electron-atoms/zeeman-effect.md).
- The five states of a d level ($\ell=2$) of an ion at a site of cubic symmetry split into a group of two and a group of three. The dimensions of the irreducible representations of the cube's rotation group are $1,1,2,3,3$. A quintuple level therefore cannot survive.

The theory gives the number of groups and their sizes. The amount and the order of the splitting require a calculation, usually by *degenerate perturbation theory*.

## Checks

**No symmetry.** If $G$ contains only the identity, all irreducible representations have dimension one and no degeneracy is forced, in agreement with experience: levels of irregular boxes are generally single.

**Counting in the bump test.** The number of states in the figure is eight in each column. Splitting redistributes states and never creates or loses them.

**First-order estimate.** The mean of the bump energy in the states $(\psi_{31}\pm\psi_{13})/\sqrt2$ is $0.353$ and $0.018\unit{eV}$. Added to $3.760\unit{eV}$, they give $4.113$ and $3.779\unit{eV}$, close to the numerical $4.121$ and $3.778\unit{eV}$.

## Common mistakes and limits

- **Expecting each state to have the symmetry of $H$.** Only the whole level does. $\psi_{21}$ is not symmetric under a turn of $90^\circ$; the pair is.
- **Expecting degeneracy from any symmetry.** Parity alone, or rotations about a single axis alone, forces none.
- **Calling every unexplained degeneracy accidental.** It may show that the full symmetry group has not been found.
- **Forgetting antiunitary symmetry.** Time reversal is not covered by the argument above and can force further degeneracies, among them the pairs of states of an odd number of electrons.
- **Trusting an approximate symmetry too far.** If the symmetry is only approximate, the levels are only nearly degenerate.

## Connections

The mathematical tools are Schur's lemma, on the page on [group representations](../../algebra/group-theory/group-representations.md), and the counting of irreducible parts by [characters](../../algebra/group-theory/character-theory.md). The groups of crystals and molecules are on the page on [point groups and space groups](../../algebra/group-theory/point-groups-and-space-groups.md). The best-known degeneracy larger than rotations require is that of hydrogen, where all $\ell<n$ share one energy; *Hidden SO(4) symmetry of hydrogen* finds its cause. *Time reversal* treats the antiunitary case. In particle physics the same reasoning, applied to internal symmetries, groups particles of nearly equal mass into multiplets.
