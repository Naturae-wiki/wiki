---
id: algebra/lie-groups-and-lie-algebras/clebsch-gordan-coefficients
title: Clebsch-Gordan coefficients
summary: Coefficients for combining two irreducible representations, such as adding angular momenta.
prerequisites: [algebra/lie-groups-and-lie-algebras/su2-group, algebra/linear-algebra/tensor-product]
tags: [angular-momentum, clebsch-gordan, tensor-product]
aliases: [coefficienti di Clebsch-Gordan, accoppiamento dei momenti angolari, somma dei momenti angolari]
references:
  - title: "Clebsch–Gordan coefficients"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Clebsch%E2%80%93Gordan_coefficients"
    license: "CC-BY-SA-4.0"
    note: "Condon–Shortley phase convention, reality of the coefficients, naming after Clebsch and Gordan, SU(3) coefficients and the general-group case."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

When two systems with angular momenta $j_1$ and $j_2$ are combined, for instance the orbital motion and the spin of one electron, or the spins of two particles, the state space of the pair is the [tensor product](../linear-algebra/tensor-product.md) of the two multiplets. Each factor is an irreducible representation of [SU(2)](su2-group.md), but the product is not: under rotations of the whole system it splits into several multiplets of definite total angular momentum $J$. The Clebsch-Gordan coefficients are the numbers that perform this splitting. They are the entries of the unitary matrix that takes the "uncoupled" basis, in which each subsystem has a definite $m_1$ and $m_2$, to the "coupled" basis, in which the whole system has a definite $J$ and $M$. The picture to keep in mind is a change of axes in a finite-dimensional space: nothing physical is added, the same states are simply relabelled by the quantities a rotation-invariant Hamiltonian conserves.

## Statement: coupled and uncoupled bases

Let $|j_1m_1\rangle$ and $|j_2m_2\rangle$ be the standard basis states of the two multiplets, with $J_z$ eigenvalues $m_1\hbar$ and $m_2\hbar$. Their products span a space of dimension $(2j_1+1)(2j_2+1)$. The total angular momentum is $\vec J=\vec J_1+\vec J_2$ (each operator acting on its own factor), and the simultaneous eigenstates $|JM\rangle$ of $\vec J^{\,2}$ and $J_z$ are

$$
|JM\rangle=\sum_{m_1,m_2}\langle j_1m_1;j_2m_2|JM\rangle\,|j_1m_1\rangle|j_2m_2\rangle ,
$$

where the numbers $\langle j_1m_1;j_2m_2|JM\rangle$ are the Clebsch-Gordan coefficients. They vanish unless

- $M=m_1+m_2$, because $J_z=J_{1z}+J_{2z}$ is diagonal in both bases;
- $|j_1-j_2|\le J\le j_1+j_2$ (the *triangle rule*), with $j_1+j_2+J$ an integer.

The decomposition of the product representation is

$$
j_1\otimes j_2=\bigoplus_{J=|j_1-j_2|}^{j_1+j_2}J ,
$$

each $J$ appearing exactly once, and the dimensions match: $(2j_1+1)(2j_2+1)=\sum_J(2J+1)$. The coefficients are dimensionless pure numbers. With the *Condon-Shortley* phase convention, which fixes the overall sign of each multiplet by requiring $\langle j_1j_1;j_2\,(J-j_1)|JJ\rangle>0$, they are all real. The names are those of Alfred Clebsch and Paul Gordan, who met the same algebra in nineteenth-century invariant theory.

## Why J runs from |j₁−j₂| to j₁+j₂

The allowed values of $J$ follow from counting states. Draw the uncoupled states as points of a rectangular grid with coordinates $(m_1,m_2)$. All points on a diagonal line $m_1+m_2=M$ have the same $J_z$ eigenvalue. The largest value, $M=j_1+j_2$, occurs once, so there must be a multiplet with $J=j_1+j_2$, and it uses up one state on every diagonal from $M=j_1+j_2$ down to $-(j_1+j_2)$. The diagonal $M=j_1+j_2-1$ has two states: one belongs to the first multiplet, so the other starts a new multiplet with $J=j_1+j_2-1$. Each step down adds one state per diagonal, and one new multiplet, until the diagonals stop growing; this happens after $2\min(j_1,j_2)$ steps, at $J=|j_1-j_2|$.

![Grid of the 15 product states of j₁ = 2 and j₂ = 1 with diagonals of constant M; the number of states on each diagonal, 1, 2, 3, 3, 3, 2, 1, shows that J = 3, 2 and 1 each occur once](../../../figures/algebra/lie-groups-and-lie-algebras/clebsch-gordan-state-counting.svg)

The figure shows the case $j_1=2$, $j_2=1$: the diagonals hold $1,2,3,3,3,2,1$ states, which is exactly $J=3$ (seven states), $J=2$ (five) and $J=1$ (three), and $7+5+3=15=5\times3$.

## Derivation: lowering from the top state

The coefficients themselves are found with the ladder operators $J_\pm=J_{1\pm}+J_{2\pm}$, which act on any multiplet as $J_\pm|jm\rangle=\hbar\sqrt{(j\mp m)(j\pm m+1)}\,|j,m\pm1\rangle$.

1. **Top state.** $|j_1+j_2,\,j_1+j_2\rangle=|j_1j_1\rangle|j_2j_2\rangle$, since this product is the only state with that $M$.
2. **Lower.** Apply $J_-$ to both sides: on the left it lowers $M$ inside the coupled multiplet, on the right it acts as $J_{1-}+J_{2-}$ on each factor. Dividing by the normalisation gives the next state, and repetition fills the whole $J=j_1+j_2$ multiplet.
3. **Orthogonality.** The state of the next multiplet with $M=J$ is the combination on the same diagonal that is orthogonal to the states already found; its overall sign is fixed by the Condon-Shortley rule. Then lower again.

Applying $J_-$ to the defining expansion and comparing coefficients of each product state turns these steps into a recursion relation,

$$
\sqrt{(J+M)(J-M+1)}\,\langle m_1m_2|J,M-1\rangle=\sqrt{(j_1-m_1)(j_1+m_1+1)}\,\langle m_1+1,m_2|JM\rangle+\sqrt{(j_2-m_2)(j_2+m_2+1)}\,\langle m_1,m_2+1|JM\rangle ,
$$

where $j_1,j_2$ are omitted from the labels. Racah gave a closed formula for every coefficient; in the simplest, "stretched" case $J=j_1+j_2$ it reduces to

$$
\langle j_1m_1;j_2m_2|j_1+j_2,M\rangle=\sqrt{\frac{\binom{2j_1}{j_1+m_1}\binom{2j_2}{j_2+m_2}}{\binom{2J}{J+M}}} ,
$$

which shows that all stretched coefficients are positive. Check: for $j_1=j_2=\tfrac12$, $m_1=-m_2=\tfrac12$ it gives $\sqrt{\binom11\binom10/\binom21}=\sqrt{1/2}$, the coefficient of $|{\uparrow\downarrow}\rangle$ in $|1,0\rangle$ found below.

## Worked examples

**Two spins one half.** For $j_1=j_2=\tfrac12$, $4=3+1$. The top state is $|1,1\rangle=|{\uparrow\uparrow}\rangle$. Applying $J_-$, with $J_-|1,1\rangle=\sqrt2\,\hbar|1,0\rangle$ and $J_-|{\uparrow}\rangle=\hbar|{\downarrow}\rangle$, gives $\sqrt2\,|1,0\rangle=|{\downarrow\uparrow}\rangle+|{\uparrow\downarrow}\rangle$, hence

$$
|1,0\rangle=\tfrac{1}{\sqrt2}\left(|{\uparrow\downarrow}\rangle+|{\downarrow\uparrow}\rangle\right),\qquad
|0,0\rangle=\tfrac{1}{\sqrt2}\left(|{\uparrow\downarrow}\rangle-|{\downarrow\uparrow}\rangle\right).
$$

The singlet is the orthogonal combination, with the sign chosen so that the coefficient of $m_1=+\tfrac12$ is positive. Measuring the first spin in $|1,0\rangle$ gives up or down with probability $\left(1/\sqrt2\right)^2=\tfrac12$ each.

**Spin 1 plus spin one half.** For $1\otimes\tfrac12=\tfrac32\oplus\tfrac12$ ($6=4+2$), start from $|\tfrac32,\tfrac32\rangle=|1,1\rangle|{\uparrow}\rangle$. Lowering gives $\sqrt3\,|\tfrac32,\tfrac12\rangle=\sqrt2\,|1,0\rangle|{\uparrow}\rangle+|1,1\rangle|{\downarrow}\rangle$, so

$$
|\tfrac32,\tfrac12\rangle=\sqrt{\tfrac23}\,|1,0\rangle|{\uparrow}\rangle+\sqrt{\tfrac13}\,|1,1\rangle|{\downarrow}\rangle ,\qquad
|\tfrac12,\tfrac12\rangle=-\sqrt{\tfrac13}\,|1,0\rangle|{\uparrow}\rangle+\sqrt{\tfrac23}\,|1,1\rangle|{\downarrow}\rangle ,
$$

the second fixed by orthogonality and the Condon-Shortley sign (the coefficient with $m_1=j_1=1$ is positive). For a $p$ electron ($l=1$, $s=\tfrac12$) in the level $j=\tfrac32$, $m_j=\tfrac12$, the spin is up with probability $\tfrac23$ and down with probability $\tfrac13$.

**Two pions.** Pions form an isospin triplet, so a two-pion state lives in $1\otimes1=0\oplus1\oplus2$ ($9=1+3+5$). The coefficients for $\pi^+\pi^-$, the product $|1,1\rangle|1,-1\rangle$, are

$$
|1,1\rangle|1,{-1}\rangle=\sqrt{\tfrac16}\,|2,0\rangle+\sqrt{\tfrac12}\,|1,0\rangle+\sqrt{\tfrac13}\,|0,0\rangle .
$$

A $\pi^+\pi^-$ pair is therefore in total isospin $0$, $1$, $2$ with probabilities $\tfrac13$, $\tfrac12$, $\tfrac16$, and the isospin singlet is

$$
|0,0\rangle=\tfrac{1}{\sqrt3}\left(|1,1\rangle|1,{-1}\rangle-|1,0\rangle|1,0\rangle+|1,{-1}\rangle|1,1\rangle\right).
$$

In a process that conserves isospin and starts from $I=0$, the ratio of $\pi^+\pi^-$ to $\pi^0\pi^0$ final states counts both orderings of the charged pair, giving $2:1$.

## Checks and properties

- **Normalisation.** Each coupled state is normalised: $\sum_{m_1m_2}|\langle j_1m_1;j_2m_2|JM\rangle|^2=1$; above, $\tfrac23+\tfrac13=1$ and $\tfrac16+\tfrac12+\tfrac13=1$.
- **Unitarity.** Because the coefficients form a real orthogonal matrix, the rows are orthonormal too: $\sum_{JM}\langle j_1m_1;j_2m_2|JM\rangle\langle j_1m_1';j_2m_2'|JM\rangle=\delta_{m_1m_1'}\delta_{m_2m_2'}$.
- **Exchange symmetry.** Swapping the two systems costs a sign: $\langle j_2m_2;j_1m_1|JM\rangle=(-1)^{j_1+j_2-J}\langle j_1m_1;j_2m_2|JM\rangle$. For two spins one half this makes the triplet symmetric and the singlet antisymmetric, the fact behind exchange forces and the Pauli principle in helium.
- **Limiting case.** If $j_2=0$, the second system is a scalar, the only coefficient is $\langle j_1m_1;00|j_1m_1\rangle=1$, and coupling changes nothing.

## Common mistakes

- **Squares versus amplitudes.** A coefficient is a probability amplitude; its square is a probability. Many printed tables, including the one in the Particle Data Group's *Review*, list the squares with the sign written in front, so $-\tfrac13$ means $-\sqrt{1/3}$.
- **Order of the labels.** Because of the exchange phase, $\langle j_1m_1;j_2m_2|JM\rangle$ and $\langle j_2m_2;j_1m_1|JM\rangle$ can differ in sign; which system is "first" must stay fixed through a calculation.
- **Assuming a coefficient is nonzero whenever the rules allow it.** The selection rules are necessary, not sufficient: for example $\langle 10;10|10\rangle=0$ although $M=0+0$ and the triangle rule holds.
- **Expecting the same simplicity for other groups.** In $\mathrm{SU}(2)$ every $J$ occurs at most once. For [SU(3)](su3-group.md) a product can contain the same representation twice ($\mathbf 8\otimes\mathbf 8$ contains two octets), and an extra label is needed to tell the copies apart.

## Connections

The coefficients rest on the representation theory of [SU(2)](su2-group.md) and on the [tensor product](../linear-algebra/tensor-product.md). In the language of [roots and weights](roots-and-weights.md) the rule $M=m_1+m_2$ says that weights add in a product, and the counting argument above is the simplest case of decomposing a product by its weights. The coupled basis diagonalises $\vec J_1\cdot\vec J_2=\tfrac12(\vec J^{\,2}-\vec J_1^{\,2}-\vec J_2^{\,2})$, built from [Casimir operators](casimir-operators.md), which is why it is the natural basis for spin-orbit coupling in the [fine structure](../../atomic-molecular-optical-physics/one-electron-atoms/fine-structure.md) of hydrogen. The most important use is the [Wigner-Eckart theorem](wigner-eckart-theorem.md), where the same coefficients give the whole $m$-dependence of matrix elements of operators.
