---
id: algebra/lie-groups-and-lie-algebras/clebsch-gordan-coefficients
title: Clebsch-Gordan coefficients
summary: Coefficients for combining two irreducible representations, such as adding angular momenta.
prerequisites: [algebra/lie-groups-and-lie-algebras/su2-group, algebra/linear-algebra/tensor-product]
tags: [angular-momentum, clebsch-gordan, tensor-product]
aliases: [coefficienti di Clebsch-Gordan]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

When two systems with angular momenta $j_1$ and $j_2$ are combined, the state space is the [tensor product](../linear-algebra/tensor-product.md) of the two multiplets. This product space is reducible under the total rotation group. The Clebsch-Gordan coefficients are the elements of the unitary change of basis from product states to states of definite total angular momentum.

## Coupled and uncoupled bases

Let $|j_1m_1\rangle$ and $|j_2m_2\rangle$ be the standard basis states. Their products span a space of dimension $(2j_1+1)(2j_2+1)$. The total angular momentum is $\vec J=\vec J_1+\vec J_2$, and its eigenstates $|JM\rangle$ are written as

$$
|JM\rangle=\sum_{m_1,m_2}\langle j_1m_1;j_2m_2|JM\rangle\,|j_1m_1\rangle|j_2m_2\rangle ,
$$

where $\langle j_1m_1;j_2m_2|JM\rangle$ are the Clebsch-Gordan coefficients. They are real (in the standard phase convention) and vanish unless $M=m_1+m_2$ and $|j_1-j_2|\le J\le j_1+j_2$. The decomposition is

$$
j_1\otimes j_2=\bigoplus_{J=|j_1-j_2|}^{j_1+j_2}J ,
$$

and the dimensions match: $(2j_1+1)(2j_2+1)=\sum_J(2J+1)$.

## Example: two spin one half

For $j_1=j_2=\tfrac12$, $4=3+1$. The top state is $|1,1\rangle=|{\uparrow\uparrow}\rangle$. Applying the lowering operator $J_-=J_{1-}+J_{2-}$, which satisfies $J_-|1,1\rangle=\sqrt2\,|1,0\rangle$, gives $J_-|{\uparrow\uparrow}\rangle=|{\downarrow\uparrow}\rangle+|{\uparrow\downarrow}\rangle$, hence

$$
|1,0\rangle=\tfrac{1}{\sqrt2}\left(|{\uparrow\downarrow}\rangle+|{\downarrow\uparrow}\rangle\right),\qquad
|0,0\rangle=\tfrac{1}{\sqrt2}\left(|{\uparrow\downarrow}\rangle-|{\downarrow\uparrow}\rangle\right).
$$

The singlet is orthogonal to $|1,0\rangle$ and annihilated by $J_-$ and $J_+$. The coefficients are $\pm1/\sqrt2$, and their squares $1/2$ are the probabilities of finding $\uparrow\downarrow$ or $\downarrow\uparrow$ in the corresponding state.

## Example: spin 1 plus spin one half

For $1\otimes\tfrac12=\tfrac32\oplus\tfrac12$ ($6=4+2$), start from $|\tfrac32,\tfrac32\rangle=|1,1\rangle|{\uparrow}\rangle$ and apply $J_-$. Using $J_-|1,1\rangle=\sqrt2|1,0\rangle$ and $J_-|{\uparrow}\rangle=|{\downarrow}\rangle$, one obtains $\sqrt2\,|1,0\rangle|{\uparrow}\rangle+|1,1\rangle|{\downarrow}\rangle=\sqrt3\,|\tfrac32,\tfrac12\rangle$, so

$$
|\tfrac32,\tfrac12\rangle=\sqrt{\tfrac23}\,|1,0\rangle|{\uparrow}\rangle+\sqrt{\tfrac13}\,|1,1\rangle|{\downarrow}\rangle .
$$

Normalisation check: $\tfrac23+\tfrac13=1$. The orthogonal combination, with $J=\tfrac12$, is $\sqrt{\tfrac13}\,|1,0\rangle|{\uparrow}\rangle-\sqrt{\tfrac23}\,|1,1\rangle|{\downarrow}\rangle$, up to an overall sign.

## Use in physics

Clebsch-Gordan coefficients give the allowed total angular momenta of atoms (spin-orbit coupling, $\vec J=\vec L+\vec S$), of nuclei and of hadrons. In the $\mathrm{SU}(2)$ language they are the unitary matrices that reduce a tensor product, and they give transition amplitudes in decays; for example, the isospin of a two-pion state follows from $1\otimes1=0\oplus1\oplus2$. Their properties are exploited further in the [Wigner-Eckart theorem](wigner-eckart-theorem.md).
