---
id: algebra/group-theory/character-theory
title: "Character theory"
summary: "Traces of representation matrices that classify representations and obey orthogonality relations."
prerequisites: [algebra/group-theory/group-representations]
tags: [group-theory, characters, representations]
aliases: [teoria dei caratteri, carattere di una rappresentazione, tavola dei caratteri]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
references:
  - title: "Character theory"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Character_theory"
    license: "CC-BY-SA-4.0"
    note: "Characters as class functions, square character table, characters determine representations in characteristic zero, D4 and Q8 share a table."
---

The matrices of a representation depend on the choice of basis, but their traces do not. These traces, called characters, keep enough information to identify a representation completely and to decompose it into irreducible parts by simple arithmetic. The picture to keep in mind is a table of numbers: one row for each irreducible representation, one column for each class of mutually conjugate elements. The rows behave like orthonormal vectors, and decomposing any representation is then the same operation as finding the components of a vector along an orthonormal basis.

## Definition and properties

For a [representation](group-representations.md) $\rho$ of a finite group $G$ on a complex vector space $V$, the character is the function

$$
\chi(g)=\operatorname{tr}\rho(g),\qquad g\in G .
$$

It is a complex-valued function on the group, with no units. Its basic properties follow from properties of the trace:

- Because $\operatorname{tr}(ABA^{-1})=\operatorname{tr}B$, equivalent representations ($\rho'(g)=S\rho(g)S^{-1}$) have the same character, and $\chi(hgh^{-1})=\chi(g)$: the character is constant on each conjugacy class. Functions with this property are called class functions.
- $\chi(e)=\operatorname{tr}\mathbb 1=\dim V$.
- For a direct sum $\rho_1\oplus\rho_2$ the matrices are block diagonal, so $\chi=\chi_1+\chi_2$. For a [tensor product](../linear-algebra/tensor-product.md) $\operatorname{tr}(A\otimes B)=\operatorname{tr}A\,\operatorname{tr}B$, so $\chi=\chi_1\chi_2$.
- A finite group admits a basis in which every $\rho(g)$ is unitary. Each $\rho(g)$ then has eigenvalues of modulus one (indeed roots of unity, since $g^{|G|}=e$), and $\chi(g^{-1})=\chi(g)^*$.

Two deeper facts make characters useful. Over the complex numbers, two representations of a finite group are equivalent if and only if they have the same character. And the number of inequivalent irreducible representations (irreps) equals the number of conjugacy classes, so the character table of irreps against classes is square.

## Orthogonality and its origin

Define the inner product of two class functions

$$
\langle\chi,\psi\rangle=\frac1{|G|}\sum_{g\in G}\chi(g)^*\,\psi(g)=\frac1{|G|}\sum_{C}|C|\,\chi(C)^*\,\psi(C),
$$

where the second sum runs over classes $C$ with $|C|$ elements. The irreducible characters $\chi_a$ are orthonormal: $\langle\chi_a,\chi_b\rangle=\delta_{ab}$.

**Where it comes from.** Take two irreps $\rho_a$, $\rho_b$, of dimensions $d_a$, $d_b$, and any $d_a\times d_b$ matrix $X$. The averaged matrix $A=\sum_g\rho_a(g)X\rho_b(g^{-1})$ satisfies $\rho_a(h)A=A\rho_b(h)$, because multiplying by $h$ only relabels the sum. By Schur's lemma, $A=0$ if the irreps are inequivalent, and $A=\lambda\mathbb 1$ if they are the same. Taking $\operatorname{tr}A$ fixes $\lambda=|G|\operatorname{tr}X/d_a$. Choosing $X$ to be a matrix with a single entry $1$ gives the "great orthogonality theorem" for unitary irreps,

$$
\sum_{g}\rho_a(g)_{ij}^{*}\,\rho_b(g)_{kl}=\frac{|G|}{d_a}\,\delta_{ab}\,\delta_{ik}\,\delta_{jl}.
$$

Setting $i=j$, $k=l$ and summing over both indices turns the matrices into traces; the right side becomes $(|G|/d_a)\,\delta_{ab}\,d_a=|G|\delta_{ab}$, which is the orthonormality of characters.

**Consequences.** A representation with character $\chi$ decomposes as $\bigoplus_an_a\rho_a$ with multiplicities

$$
n_a=\langle\chi_a,\chi\rangle ,
$$

and $\langle\chi,\chi\rangle=\sum_an_a^2$, which equals $1$ if and only if the representation is irreducible: the usual test of irreducibility. Because the table is square and unitary up to weights, its columns are orthogonal too: $\sum_a\chi_a(g)^*\chi_a(h)=|C_G(g)|$ if $g$ and $h$ are conjugate and $0$ otherwise, where $|C_G(g)|=|G|/|C|$ is the order of the centraliser of $g$. Applying the decomposition to the regular representation (the group acting on itself by left multiplication, character $|G|$ at $e$ and $0$ elsewhere) gives $n_a=d_a$, hence $\sum_ad_a^2=|G|$.

## Worked example: $D_3$

The group $D_3\cong S_3$ of symmetries of an equilateral triangle has three classes, $\{e\}$, $\{r,r^2\}$ (rotations by $120^\circ$, size $2$) and $\{s,sr,sr^2\}$ (reflections, size $3$), and three irreps, $A_1$ (trivial), $A_2$ (sign) and $E$ (two-dimensional):

| | $e$ | $2r$ | $3s$ |
|---|---|---|---|
| $A_1$ | 1 | 1 | 1 |
| $A_2$ | 1 | 1 | $-1$ |
| $E$ | 2 | $-1$ | 0 |

Row check: $\langle E,E\rangle=\tfrac16(1\cdot4+2\cdot1+3\cdot0)=1$ and $\langle E,A_1\rangle=\tfrac16(2-2+0)=0$. Column check: the $e$ column has $1^2+1^2+2^2=6=|G|$ and the reflection column has $1+1+0=2=6/3$. Dimensions: $1+1+4=6$.

*Permutation representation.* Let $D_3$ permute the three vertices. The character of a permutation matrix is the number of fixed points: the identity fixes three vertices, a rotation none, a reflection one, so $\chi=(3,0,1)$. Then

$$
n_{A_1}=\tfrac16(3+0+3)=1,\quad n_{A_2}=\tfrac16(3+0-3)=0,\quad n_E=\tfrac16(6+0+0)=1 ,
$$

so the three-dimensional representation is $A_1\oplus E$, and $1+2=3$. The $A_1$ part is the sum of the three vertices.

*Tensor product.* The character of $E\otimes E$ is $(4,1,0)$, giving $n_{A_1}=n_{A_2}=n_E=1$: $E\otimes E=A_1\oplus A_2\oplus E$.

*Splitting of a $d$ level.* An atomic level with angular momentum $l$ carries a $(2l+1)$-dimensional representation of the rotation group, and a rotation by $\theta$ has character $\chi_l(\theta)=\sin\!\big((l+\tfrac12)\theta\big)/\sin(\theta/2)$. Put the atom in an environment with the rotational symmetry $D_3$: one threefold axis and three twofold axes perpendicular to it. For $l=2$ the classes have $\theta=0$, $2\pi/3$, $\pi$, so $\chi=(5,-1,1)$, and

$$
n_{A_1}=\tfrac16(5-2+3)=1,\quad n_{A_2}=\tfrac16(5-2-3)=0,\quad n_E=\tfrac16(10+2+0)=2 .
$$

The fivefold level splits into one singlet and two doublets, $5=1+2+2$. Group theory gives this pattern; the order and size of the gaps need the actual potential.

![Left: the character χ(θ) of the l = 2 representation against the rotation angle, with its values 5, −1 and 1 at the three classes of D3 marked. Right: the five-fold level splitting into A1 and two E levels, with schematic spacings](../../../figures/algebra/group-theory/character-of-l2-in-d3.svg)

The figure shows the whole construction: the smooth character of the full rotation group is sampled only at the angles that $D_3$ contains, and those three numbers alone fix the splitting.

## Checks and common mistakes

Several checks catch most errors. Every multiplicity must be a non-negative integer; a fraction means a wrong character or a wrong class size. The dimensions must add up, $\sum_an_ad_a=\chi(e)$. A known limiting case is the trivial group, or any group acting trivially: every $\rho(g)=\mathbb 1$, $\chi$ is constant and equal to the dimension, and only the trivial irrep appears, $d$ times.

Common mistakes:

- **Forgetting the class sizes.** The sum in $\langle\chi,\psi\rangle$ runs over elements; summing over columns of the table without the weights $|C|$ gives wrong multiplicities.
- **Forgetting the complex conjugate.** For groups with complex characters, such as the cyclic group $C_3$ (characters $1,\omega,\omega^2$ with $\omega=e^{2\pi i/3}$), dropping the $^*$ breaks orthogonality.
- **Expecting characters to determine the group.** They determine representations, not groups: the dihedral group $D_4$ and the quaternion group $Q_8$ have the same character table.
- **Applying finite-group formulas to continuous groups blindly.** For compact Lie groups such as $SO(3)$ the sum becomes an integral with the invariant (Haar) measure, and there are infinitely many irreps.

## Use in physics

Characters predict how a degenerate level splits when the symmetry is lowered, as in the $d$-level example: restrict the character of the larger group to the subgroup and decompose. They give selection rules: a matrix element $\langle f|\hat O|i\rangle$ can be non-zero only if the product of the representations of the operator and the initial state with the complex conjugate of that of the final state contains the trivial irrep, a test that needs only characters (made sharper by the *[Wigner–Eckart theorem](../lie-groups-and-lie-algebras/wigner-eckart-theorem.md)* for rotations). They count the normal modes of molecules and pick out the infrared active ones, as shown for *[point groups](point-groups-and-space-groups.md)*, with the Raman active ones found in the same way, and they count states in the combination of angular momenta, the content of *[Clebsch–Gordan coefficients](../lie-groups-and-lie-algebras/clebsch-gordan-coefficients.md)*. For the symmetric group, characters are computed from Young diagrams (see *[permutation group and Young tableaux](permutation-group-and-young-tableaux.md)*), and for Lie groups they are given by the Weyl character formula in terms of *[roots and weights](../lie-groups-and-lie-algebras/roots-and-weights.md)*.
