---
id: algebra/group-theory/group-representations
title: "Group representations"
summary: "Realizations of a group as matrices acting on a vector space, with reducibility and Schur's lemma."
prerequisites: [algebra/group-theory/groups-and-subgroups, algebra/linear-algebra/linear-operators]
tags: [group-theory, representations, schurs-lemma]
aliases: [rappresentazioni dei gruppi, rappresentazioni di gruppo, rappresentazioni irriducibili]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
references:
  - title: "Maschke's theorem"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Maschke%27s_theorem"
    license: "CC-BY-SA-4.0"
    note: "Statement (characteristic not dividing the group order), Maschke 1898, complement via an invariant inner product, counterexample for an infinite group."
  - title: "Schur's lemma"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Schur%27s_lemma"
    license: "CC-BY-SA-4.0"
    note: "Statement, kernel and image proof, scalar form over algebraically closed fields, one-dimensional irreps of abelian groups, Schur 1905."
---

A representation turns the abstract elements of a group into concrete matrices that act on a vector space. This is how symmetry enters quantum mechanics: states form a vector space, and symmetry operations act on it as linear operators.

## The idea

A group on its own, as in [groups and subgroups](groups-and-subgroups.md), is a multiplication table. Physics needs more: a rotation must actually *do* something to a wavefunction, a field or a set of coordinates. A representation supplies this by assigning to every group element a matrix, so that multiplying elements corresponds to multiplying matrices. The same group can be represented in many ways, on spaces of different sizes, and the central task is to break any representation into the smallest pieces that cannot be split further, the irreducible representations. Those pieces are the building blocks: in quantum mechanics each one is a set of states that the symmetry mixes only among themselves, and typically a degenerate energy level.

## Definition

A representation of a group $G$ on a vector space $V$ is a map $\rho$ that assigns to each $g\in G$ an invertible [linear operator](../linear-algebra/linear-operators.md) $\rho(g)$ on $V$, such that

$$
\rho(g)\,\rho(h)=\rho(gh),\qquad\rho(e)=\mathbb 1 ,
$$

i.e. $\rho$ is a homomorphism into the group of invertible matrices. It follows that $\rho(g^{-1})=\rho(g)^{-1}$. The dimension of $V$ is the dimension of the representation. The representation is faithful if distinct elements give distinct matrices. The trivial representation sends every element to $1$.

Two representations $\rho_1$, $\rho_2$ on spaces of the same dimension are equivalent if there is a single invertible matrix $T$ with $\rho_2(g)=T\rho_1(g)T^{-1}$ for all $g$: they differ only by a change of basis, and are counted as the same representation. A map $A$ with $A\rho_1(g)=\rho_2(g)A$ for all $g$, not necessarily invertible, is called an intertwiner.

## Reducibility

A subspace $W\subset V$ is invariant if $\rho(g)W\subseteq W$ for all $g$. If a non-trivial invariant subspace exists, the representation is reducible: choosing a basis that starts with a basis of $W$, all matrices take the block form $\begin{pmatrix}*&*\\0&*\end{pmatrix}$. If none exists, it is irreducible (an irrep). If in addition $W$ has an invariant complement $W'$, the upper-right block vanishes too and $\rho$ splits as a direct sum $\rho|_W\oplus\rho|_{W'}$.

Maschke's theorem (1898) states that for finite groups, over the real or complex numbers, every representation is completely reducible: it is a direct sum of irreps, $\rho=\bigoplus_a n_a\,\rho_a$, with multiplicities $n_a$.

*Proof by averaging.* Start from any inner product $(\cdot,\cdot)$ on $V$ and define
$$
\langle\vec u,\vec v\rangle=\frac1{|G|}\sum_{g\in G}\big(\rho(g)\vec u,\rho(g)\vec v\big).
$$
It is positive definite, being an average of positive definite forms. It is invariant: for any $h$, $\langle\rho(h)\vec u,\rho(h)\vec v\rangle=\frac1{|G|}\sum_g(\rho(gh)\vec u,\rho(gh)\vec v)$, and as $g$ runs over $G$ so does $gh$, so the sum is unchanged. Hence every $\rho(h)$ is unitary for $\langle\cdot,\cdot\rangle$; in an orthonormal basis for it, all matrices are unitary. Now if $W$ is invariant, its orthogonal complement $W^\perp$ is invariant as well: for $\vec u\in W^\perp$ and $\vec w\in W$, $\langle\rho(g)\vec u,\vec w\rangle=\langle\vec u,\rho(g)^{-1}\vec w\rangle=0$, because $\rho(g)^{-1}\vec w=\rho(g^{-1})\vec w\in W$. Repeating the splitting on $W$ and $W^\perp$ terminates, since the dimension drops each time.

## Schur's lemma

If $\rho_1$ and $\rho_2$ are irreps on spaces $V_1$, $V_2$ and $A:V_1\to V_2$ is an intertwiner, $A\rho_1(g)=\rho_2(g)A$ for all $g$, then either $A=0$ or $A$ is invertible and $\rho_1$, $\rho_2$ are equivalent. For $\rho_1=\rho_2$ over the complex numbers, $A$ must be a multiple of the identity.

*Proof.* The kernel of $A$ is invariant: if $A\vec v=0$ then $A\rho_1(g)\vec v=\rho_2(g)A\vec v=0$. By irreducibility it is $\{0\}$ or all of $V_1$. Likewise the image of $A$ is an invariant subspace of $V_2$, so it is $\{0\}$ or all of $V_2$. Either $A=0$, or $A$ is injective and surjective, hence invertible. For the second part, a complex matrix always has an eigenvalue $\lambda$; then $A-\lambda\mathbb 1$ is also an intertwiner and is not invertible, so it is zero, and $A=\lambda\mathbb 1$.

Consequences follow quickly. A Hamiltonian that commutes with all $\rho(g)$ is a multiple of the identity on each irrep that occurs only once: all its states share the same energy. If equivalent irreps occur several times, the Hamiltonian can mix the copies, but its levels still form complete multiplets. In an abelian group every $\rho(h)$ commutes with every $\rho(g)$, so in a complex irrep each $\rho(h)$ is a scalar, every line is invariant, and all complex irreps of abelian groups are one-dimensional. A related result, following from the orthogonality relations of [character theory](character-theory.md), is that the dimensions of the irreps of a finite group obey $\sum_ad_a^2=|G|$.

## Worked example: the dihedral group $D_3$

The group $D_3$ (see [finite groups](finite-groups.md)) acts on the plane by

$$
\rho(r)=\begin{pmatrix}\cos\tfrac{2\pi}3&-\sin\tfrac{2\pi}3\\ \sin\tfrac{2\pi}3&\cos\tfrac{2\pi}3\end{pmatrix}=\begin{pmatrix}-\tfrac12&-\tfrac{\sqrt3}2\\ \tfrac{\sqrt3}2&-\tfrac12\end{pmatrix},\qquad
\rho(s)=\begin{pmatrix}1&0\\0&-1\end{pmatrix}.
$$

Rotation by $120^\circ$ three times gives rotation by $360^\circ$, so $\rho(r)^3=\mathbb 1$; also $\rho(s)^2=\mathbb 1$. For the relation $srs=r^{-1}$: $\rho(s)\rho(r)\rho(s)$ flips the sign of the off-diagonal entries, which gives the rotation by $-120^\circ$, i.e. $\rho(r)^{-1}$. This is a two-dimensional irrep: no line is invariant under both $\rho(r)$ and $\rho(s)$, even over the complex numbers, since the eigenvectors of $\rho(r)$ are $(1,\mp i)$, with eigenvalues $-\tfrac12\pm\tfrac{\sqrt3}2i=e^{\pm2\pi i/3}$, and $\rho(s)$ exchanges them. Together with the trivial representation and the sign representation ($r\mapsto1$, $s\mapsto-1$), the dimensions satisfy $1^2+1^2+2^2=6=|D_3|$.

## Worked example: splitting a permutation representation

The group $S_3\cong D_3$ permutes the three coordinate axes of $\mathbb R^3$: a permutation $\pi$ acts by $\rho(\pi)\vec e_i=\vec e_{\pi(i)}$, with $3\times3$ permutation matrices. Every permutation fixes $(1,1,1)$, so the line through it is invariant and carries the trivial representation. By Maschke's argument (the dot product is already invariant here) its orthogonal complement, the plane $x+y+z=0$, is invariant too. Take the orthonormal basis $\vec u_1=(1,-1,0)/\sqrt2$ and $\vec u_2=(1,1,-2)/\sqrt6$ of the plane. Computing $u^{\mathsf T}\rho(\pi)u$ numerically, the swap $(1\,2)$ becomes $\begin{pmatrix}-1&0\\0&1\end{pmatrix}$ and the cycle $(1\,2\,3)$, which sends $\vec e_1\to\vec e_2\to\vec e_3\to\vec e_1$, becomes $\begin{pmatrix}-\tfrac12&-\tfrac{\sqrt3}2\\ \tfrac{\sqrt3}2&-\tfrac12\end{pmatrix}$, the $120^\circ$ rotation above. The reflection now flips $\vec u_1$ instead of the second axis. Conjugating by $T=\begin{pmatrix}0&1\\1&0\end{pmatrix}$, which swaps the two basis vectors, turns the swap into $\begin{pmatrix}1&0\\0&-1\end{pmatrix}$ and the cycle into the $-120^\circ$ rotation. So under the isomorphism $S_3\to D_3$ that sends $(1\,2)\mapsto s$ and $(1\,2\,3)\mapsto r^{-1}$ (both sides satisfy the same relations, since $(1\,2)(1\,2\,3)(1\,2)=(1\,2\,3)^{-1}$), the plane carries exactly the representation of the previous section. Hence the three-dimensional representation is trivial $\oplus$ two-dimensional, $3=1+2$; [character theory](character-theory.md) reaches the same answer from traces alone.

![View down the line through (1, 1, 1), marked as a dot in a circle: the three axes project to arrows e₁, e₂, e₃ at 120° to each other in the plane x + y + z = 0, with the dashed basis u₁, u₂ and a dashed vertical mirror line for the swap (1 2)](../../../figures/algebra/group-theory/s3-permutation-representation.svg)

The figure looks straight down the invariant line. Inside the complementary plane the three axes appear as a three-pointed star, and permuting the axes can only turn the star by $120^\circ$ or reflect it in one of its arms: exactly the action of $D_3$ on a triangle, which is why the plane carries the two-dimensional irrep.

## Checks and common mistakes

- **Dimension and trace check.** The dimension of a representation is the trace of $\rho(e)$; in the example $3=1+2$, and the traces of the swap, $1$ for the $3\times3$ matrix and $1+0$ for the blocks, agree.
- **The field matters.** The rotation group $C_3$ acting on $\mathbb R^2$ by $\rho(r)$ is irreducible over the reals, but over the complex numbers it splits into two one-dimensional pieces spanned by $(1,\mp i)$, with $\rho(r)$ acting as $e^{\pm2\pi i/3}$, as Schur's lemma requires for an abelian group.
- **Reducible is not decomposable.** For infinite groups Maschke's theorem can fail. The real numbers under addition act on $\mathbb R^2$ by $t\mapsto\begin{pmatrix}1&t\\0&1\end{pmatrix}$: the line of $(1,0)$ is invariant, but no other line is, so there is no invariant complement. Compact groups such as $SO(3)$ behave like finite ones, with the sum replaced by an integral over the group.
- **Not every representation is faithful.** The sign representation of $D_3$ sends all three rotations to $1$; it still satisfies the homomorphism rule.
- **Equivalent representations look different.** Different bases give different matrices; compare traces, not entries.

## Use

In quantum mechanics, the irreps of the rotation group label angular momentum multiplets, worked out through [SU(2)](../lie-groups-and-lie-algebras/su2-group.md) and [SO(3)](../lie-groups-and-lie-algebras/so3-group.md), and those of crystal [point groups](point-groups-and-space-groups.md) predict how an atomic level splits in a crystal field. The product of two representations acts on the [tensor product](../linear-algebra/tensor-product.md) of their spaces; its decomposition into irreps gives the [Clebsch-Gordan coefficients](../lie-groups-and-lie-algebras/clebsch-gordan-coefficients.md) and, through the [Wigner-Eckart theorem](../lie-groups-and-lie-algebras/wigner-eckart-theorem.md), the selection rules. The irreps of the symmetric group classify states of identical particles, as in [permutation group and Young tableaux](permutation-group-and-young-tableaux.md). The traces of the matrices, introduced in [character theory](character-theory.md), give a compact way to find the irreducible content.
