---
id: algebra/group-theory/group-representations
title: "Group representations"
summary: "Realizations of a group as matrices acting on a vector space, with reducibility and Schur's lemma."
prerequisites: [algebra/group-theory/groups-and-subgroups, algebra/linear-algebra/linear-operators]
tags: [group-theory, representations, schurs-lemma]
aliases: [rappresentazioni dei gruppi, rappresentazioni di gruppo]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

A representation turns the abstract elements of a group into concrete matrices that act on a vector space. This is how symmetry enters quantum mechanics: states form a vector space, and symmetry operations act on it as linear operators.

## Definition

A representation of a group $G$ on a vector space $V$ is a map $\rho$ that assigns to each $g\in G$ an invertible [linear operator](../linear-algebra/linear-operators.md) $\rho(g)$ on $V$, such that

$$
\rho(g)\,\rho(h)=\rho(gh),\qquad\rho(e)=\mathbb 1 ,
$$

i.e. $\rho$ is a homomorphism into the group of invertible matrices. The dimension of $V$ is the dimension of the representation. The representation is faithful if distinct elements give distinct matrices. The trivial representation sends every element to $1$. For a finite group on a complex space, one may always choose a basis in which every $\rho(g)$ is unitary.

## Reducibility

A subspace $W\subset V$ is invariant if $\rho(g)W\subseteq W$ for all $g$. If a non-trivial invariant subspace exists, the representation is reducible, and in a suitable basis all matrices take a block form. If none exists, it is irreducible (an irrep). Maschke's theorem states that for finite groups every representation is completely reducible: it is a direct sum of irreps, $\rho=\bigoplus_a n_a\,\rho_a$, with multiplicities $n_a$. Physically, an irrep is a set of states that mix among themselves under symmetry operations, and a degenerate energy level is usually a basis of an irrep.

## Schur's lemma

If $\rho_1$ and $\rho_2$ are irreps on spaces $V_1$, $V_2$ and a linear map $A:V_1\to V_2$ satisfies $A\rho_1(g)=\rho_2(g)A$ for all $g$, then either $A=0$ or $\rho_1$ and $\rho_2$ are equivalent and $A$ is invertible. For $V_1=V_2$ over the complex numbers, $A$ must be a multiple of the identity. As a consequence, a Hamiltonian that commutes with all $\rho(g)$ is a multiple of the identity on each irrep that occurs only once: all its states share the same energy. If equivalent irreps occur several times, the Hamiltonian can mix the copies, but its levels still form complete multiplets. A related result, following from the orthogonality relations of [character theory](character-theory.md), is that the dimensions of the irreps of a finite group obey $\sum_ad_a^2=|G|$.

## Worked example

The group $D_3$ (see [finite groups](finite-groups.md)) acts on the plane by

$$
\rho(r)=\begin{pmatrix}\cos\tfrac{2\pi}3&-\sin\tfrac{2\pi}3\\ \sin\tfrac{2\pi}3&\cos\tfrac{2\pi}3\end{pmatrix}=\begin{pmatrix}-\tfrac12&-\tfrac{\sqrt3}2\\ \tfrac{\sqrt3}2&-\tfrac12\end{pmatrix},\qquad
\rho(s)=\begin{pmatrix}1&0\\0&-1\end{pmatrix}.
$$

Rotation by $120^\circ$ three times gives rotation by $360^\circ$, so $\rho(r)^3=\mathbb 1$; also $\rho(s)^2=\mathbb 1$. For the relation $srs=r^{-1}$: $\rho(s)\rho(r)\rho(s)$ flips the sign of the off-diagonal entries, which gives the rotation by $-120^\circ$, i.e. $\rho(r)^{-1}$. This is a two-dimensional irrep: no line is invariant under both $\rho(r)$ and $\rho(s)$, even over the complex numbers, since the eigenvectors of $\rho(r)$ are $(1,\pm\mathrm i)$ and $\rho(s)$ exchanges them. Together with the trivial representation and the sign representation ($r\mapsto1$, $s\mapsto-1$), the dimensions satisfy $1^2+1^2+2^2=6=|D_3|$.

## Use

In quantum mechanics, the irreps of the rotation group label angular momentum multiplets, and those of crystal point groups predict how an atomic level splits in a crystal field. Selection rules follow from the decomposition of tensor products of representations. The traces of the matrices, introduced in [character theory](character-theory.md), give a compact way to find the irreducible content.
