---
id: geometry/vector-and-tensor-calculus/levi-civita-symbol
title: Levi-Civita symbol
summary: The totally antisymmetric symbol used to express cross products, determinants and curls in index notation.
prerequisites: [geometry/vector-and-tensor-calculus/index-notation]
tags: [tensors, index-notation, cross-product]
aliases: [simbolo di Levi-Civita, tensore di Levi-Civita]
references:
  - title: "Levi-Civita symbol"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Levi-Civita_symbol"
    license: "CC-BY-SA-4.0"
    note: "Three-dimensional definition, contraction identity, and behaviour under rotations and reflections."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---
A dot product treats the three axes alike and does not care in which order they are named. A cross product does: swap the two vectors and the answer changes sign, and the right-hand rule decides which sign is which. The **Levi-Civita symbol** $\varepsilon_{ijk}$ is the bookkeeping device that carries this information. It is a table of $27$ numbers, all $0$, $+1$ or $-1$, that records whether three axis labels are in right-handed order, in left-handed order, or not all different. With it, cross products, curls and determinants become ordinary sums in [index notation](index-notation.md), and one identity replaces a long list of vector formulas.

## Definition

For indices that take the values $1,2,3$,

$$
\varepsilon_{ijk}=\begin{cases}+1&\text{if }(i,j,k)\text{ is an even permutation of }(1,2,3),\\-1&\text{if it is an odd permutation},\\0&\text{if any two indices are equal.}\end{cases}
$$

A permutation is even or odd according to the number of swaps needed to reach it from $(1,2,3)$. The symbol is a pure number, with no units. Two properties follow at once:

- swapping any two indices changes the sign, $\varepsilon_{ijk}=-\varepsilon_{jik}=-\varepsilon_{ikj}$;
- moving the last index to the front takes two swaps, so cyclic shifts change nothing, $\varepsilon_{ijk}=\varepsilon_{jki}=\varepsilon_{kij}$.

![(a) Reading 1, 2, 3 around the circle clockwise (solid arrows) gives $+1$ from any starting point; reading the other way (dashed arrows) gives $-1$. (b) All 27 components, as three $3\times3$ tables. Only six are not zero, and swapping rows and columns in any table reverses its sign.](../../../figures/geometry/vector-and-tensor-calculus/levi-civita-cycles.svg)

In terms of geometry, $\varepsilon_{ijk}=\vers e_i\cdot(\vers e_j\times\vers e_k)$ for right-handed unit vectors $\vers e_1,\vers e_2,\vers e_3$. It is the signed volume of the box spanned by three axes: $\pm1$ for a unit cube of either handedness, and $0$ for a box flattened because an axis is repeated.

## Cross product, curl and determinant

Repeated indices are summed. The [cross product](../vector-algebra/cross-product.md) is

$$
(\vec A\times\vec B)_i=\varepsilon_{ijk}A_jB_k .
$$

To see it at work, set $i=1$. Of the nine terms, only those with $j$ and $k$ different from $1$ and from each other survive: $\varepsilon_{123}A_2B_3+\varepsilon_{132}A_3B_2=A_2B_3-A_3B_2$, the familiar first component. The other expressions follow the same pattern:

$$
(\nabla\times\vec A)_i=\varepsilon_{ijk}\,\partial_jA_k, \qquad
\vec A\cdot(\vec B\times\vec C)=\varepsilon_{ijk}A_iB_jC_k, \qquad
\det M=\varepsilon_{ijk}M_{1i}M_{2j}M_{3k} .
$$

The determinant contains one factor from each row and each column, with a sign given by the permutation, and that is precisely what $\varepsilon_{ijk}$ encodes. The [triple product](../vector-algebra/triple-products.md) is the determinant of the matrix whose rows are the three vectors.

## The contraction identity

The most useful fact about the symbol is

$$
\varepsilon_{ijk}\,\varepsilon_{imn}=\delta_{jm}\delta_{kn}-\delta_{jn}\delta_{km} ,
$$

where $\delta_{ij}$ is the Kronecker delta. To prove it, fix $j,k,m,n$ and look at the sum over $i$.

1. If $j=k$, the left side is zero because $\varepsilon_{ijk}$ is. On the right, the two terms become equal and cancel. The same happens if $m=n$.
2. If $j\ne k$, only one value of $i$ contributes, the one different from both. The second factor is then non-zero only if $m$ and $n$ are also the two remaining labels, so the pair $(m,n)$ is either $(j,k)$ or $(k,j)$.
3. If $(m,n)=(j,k)$, the two symbols are equal and their product is $(\pm1)^2=1$. The right side is $1-0=1$.
4. If $(m,n)=(k,j)$, the symbols differ by one swap and the product is $-1$. The right side is $0-1=-1$.
5. In all other cases both sides are zero.

Setting $m=j$ and summing gives $\varepsilon_{ijk}\varepsilon_{ijn}=3\delta_{kn}-\delta_{kn}=2\delta_{kn}$. Setting $n=k$ as well gives $\varepsilon_{ijk}\varepsilon_{ijk}=6$, which counts the six non-zero entries of the table.

There is a simple way to remember the identity. The two deltas with a plus sign join the indices in matching positions, first with first and second with second ($jm$, $kn$); those with a minus sign join them crosswise ($jn$, $km$).

## Proving vector identities

A product of two cross products contains two symbols, and the contraction identity removes both. For the double cross product,

$$
\begin{aligned}
[\vec A\times(\vec B\times\vec C)]_i&=\varepsilon_{ijk}A_j\,\varepsilon_{kmn}B_mC_n
=\varepsilon_{kij}\,\varepsilon_{kmn}\,A_jB_mC_n\\
&=(\delta_{im}\delta_{jn}-\delta_{in}\delta_{jm})\,A_jB_mC_n
=B_i\,(A_jC_j)-C_i\,(A_jB_j) .
\end{aligned}
$$

The cyclic shift in the first line brings the shared index $k$ to the front, where the identity needs it. In vector form this is $\vec A\times(\vec B\times\vec C)=\vec B(\vec A\cdot\vec C)-\vec C(\vec A\cdot\vec B)$.

Other identities need only the antisymmetry. Take the curl of a gradient, $\varepsilon_{ijk}\partial_j\partial_kf$. Renaming $j\leftrightarrow k$ cannot change a sum, but it reverses the sign of $\varepsilon_{ijk}$ while leaving $\partial_j\partial_kf$ as it was, for a function with continuous second derivatives. The sum therefore equals minus itself, so it is zero. The argument is general: **an antisymmetric pair of indices summed with a symmetric pair gives zero.** It also shows why $\vec A\times\vec A=\vec0$.

## Worked example

Let $\vec A=(1,2,-1)$, $\vec B=(3,0,2)$ and $\vec C=(2,1,1)$. The components of $\vec B\times\vec C$ are

- $i=1$: $B_2C_3-B_3C_2=0\cdot1-2\cdot1=-2$;
- $i=2$: $B_3C_1-B_1C_3=2\cdot2-3\cdot1=1$;
- $i=3$: $B_1C_2-B_2C_1=3\cdot1-0\cdot2=3$.

The triple product is $\vec A\cdot(\vec B\times\vec C)=1\cdot(-2)+2\cdot1+(-1)\cdot3=-3$. Its size, $3$, is the volume of the parallelepiped, and the sign says that $\vec A,\vec B,\vec C$ form a left-handed set.

Now check the double cross product both ways. Directly, $(1,2,-1)\times(-2,1,3)=(7,-1,5)$. From the identity, $\vec A\cdot\vec C=3$ and $\vec A\cdot\vec B=1$, so the answer is $3\,(3,0,2)-1\,(2,1,1)=(7,-1,5)$, in agreement.

## Rotations and reflections

Turn the axes with an orthogonal matrix $R$ and transform $\varepsilon$ with one factor of $R$ per index, as for a [Cartesian tensor](cartesian-tensors.md). The result $R_{ip}R_{jq}R_{kr}\varepsilon_{pqr}$ is the determinant formula applied to rows $i,j,k$ of $R$. Swapping two rows reverses the sign of a determinant, so it equals

$$
R_{ip}R_{jq}R_{kr}\,\varepsilon_{pqr}=(\det R)\,\varepsilon_{ijk} .
$$

For a rotation $\det R=1$ and the components are the same in all right-handed axes. For a reflection $\det R=-1$. Keeping the values $0,\pm1$ in every frame then requires an extra sign, and an object with that behaviour is called a **pseudotensor**. This is where axial vectors such as torque and angular momentum come from: they are built with one $\varepsilon$.

## Common mistakes

- **Applying the contraction identity to misplaced indices.** The shared index must be in the same position in both symbols. Shift cyclically first; an odd shuffle costs a minus sign.
- **Expecting two swaps to change the sign.** $\varepsilon_{231}$ is $+1$, although no label sits in its original place.
- **Carrying the three-dimensional rules to other dimensions.** In two dimensions the symbol has two indices, with $\varepsilon_{12}=1=-\varepsilon_{21}$, and $\varepsilon_{ij}A_iB_j=A_1B_2-A_2B_1$ is a single number. In four dimensions a cyclic shift of all indices is an odd permutation.
- **Using it unchanged in curved coordinates.** There a factor built from the metric must be added.

## Connections

This page extends [index notation](index-notation.md) and gives the working tool for the [curl](curl.md) and for [Cartesian tensors](cartesian-tensors.md). The signs of permutations are studied in the [permutation group](../../algebra/group-theory/permutation-group-and-young-tableaux.md). The same numbers reappear as the structure constants of rotations, in the commutators of the [SO(3) group](../../algebra/lie-groups-and-lie-algebras/so3-group.md).
