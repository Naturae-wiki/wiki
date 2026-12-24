---
id: geometry/vector-and-tensor-calculus/index-notation
title: Index notation
summary: Writing vector and tensor expressions with indices and the Einstein summation convention.
prerequisites: [algebra/linear-algebra/inner-product]
tags: [tensors, index-notation, summation-convention]
aliases: [notazione indiciale, convenzione di Einstein]
references:
  - title: "Einstein notation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Einstein_notation"
    license: "CC-BY-SA-4.0"
    note: "Summation convention, free and dummy indices, and when upper and lower positions can be ignored."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---
A vector equation such as $\vec y=M\vec A$ hides three ordinary equations, one for each component. **Index notation** writes all three at once by naming the components, $y_i=M_{ij}A_j$, and leaves out the summation sign. The gain is that components are plain numbers: they can be reordered, factored and differentiated with the rules of school algebra, with no need to remember special rules for dot products, matrices or gradients. Long vector identities become a few lines of bookkeeping. The price is that the indices must be handled with care, and most of this page is about that bookkeeping.

## Components and the summation convention

Choose Cartesian axes labelled $1,2,3$ with unit vectors $\vers e_1,\vers e_2,\vers e_3$. A vector $\vec A$ is represented by its components $A_i$, where $i$ can be $1$, $2$ or $3$, and a matrix $M$ by its entries $M_{ij}$, with $i$ the row and $j$ the column. All components of $\vec A$ have the units of $\vec A$.

**The Einstein summation convention:** an index that appears twice in a single term is summed over $1,2,3$. For example

$$
A_iB_i=A_1B_1+A_2B_2+A_3B_3=\vec A\cdot\vec B .
$$

Two kinds of index follow from it.

- A **dummy** index is the repeated one. It is only a label for the sum, like the variable of an integral, and can be renamed: $A_iB_i=A_kB_k$.
- A **free** index appears once in a term. It stands for a choice left to the reader, so an equation with one free index is three equations, and one with two free indices is nine. The same free indices must appear in every term, on both sides.

![The product of a matrix and a vector in index notation. The free index $i$ picks one row (solid frame) and labels the answer; the dummy index $j$ runs along that row and down the column of $A$ (dashed frame) while the products are added. For $i=2$ the sum is $2$.](../../../figures/geometry/vector-and-tensor-calculus/index-notation-sum.svg)

The figure shows both at work. Reading $M_{ij}A_j$ for $i=2$ gives $M_{21}A_1+M_{22}A_2+M_{23}A_3=1\cdot2+3\cdot1+(-1)\cdot3=2$, and repeating it for the other rows gives $\vec y=(7,2,10)$.

Renaming is more than a convenience. To compare or combine two sums, first give their dummy indices the same names; to multiply two sums, first give them different names. For example, $M_{ij}A_j+N_{ik}A_k$ becomes $(M_{ij}+N_{ij})A_j$ once $k$ is renamed $j$, and the common factor can be taken out.

The position of the indices matters, not the order of the factors. $M_{ij}A_j$ and $A_jM_{ij}$ are the same sum of numbers. But $M_{ji}A_j$ sums down the columns, so it is the product with the transposed matrix; with the same numbers it gives $(5,15,7)$.

## A small dictionary

| Vector or matrix form | Index form |
|---|---|
| $\vec A\cdot\vec B$ | $A_iB_i$ |
| $C=MN$ (matrix product) | $C_{ij}=M_{ik}N_{kj}$ |
| $M^{\mathsf T}$ (transpose) | $M_{ji}$ |
| $\operatorname{tr}M$ (trace) | $M_{ii}$ |
| $\nabla f$ | $\partial_if$ |
| $\nabla\cdot\vec A$ | $\partial_iA_i$ |
| $\nabla^2f$ | $\partial_i\partial_if$ |
| $(\vec A\cdot\nabla)\vec B$ | $A_j\partial_jB_i$ |

Here $\partial_i$ is short for $\partial/\partial x_i$ and carries units of inverse length. Counting the free indices tells you the kind of object: none for a scalar, one for a vector, two for a matrix. That alone catches many slips.

## The Kronecker delta

The **Kronecker delta** is the identity matrix written with indices:

$$
\delta_{ij}=\begin{cases}1 & i=j\\ 0 & i\ne j\end{cases}
$$

It expresses the orthonormality of the axes, $\vers e_i\cdot\vers e_j=\delta_{ij}$. In a sum it acts as a substitution. In $\delta_{ij}A_j$ the only term that survives is the one with $j=i$, so

$$
\delta_{ij}A_j=A_i, \qquad \delta_{ij}M_{jk}=M_{ik}, \qquad \delta_{ii}=1+1+1=3 .
$$

The last result is the trace of the identity. In $n$ dimensions it would be $n$, not $1$.

The delta also explains why the dot product takes its simple form. Writing each vector with its own dummy index,

$$
\vec A\cdot\vec B=(A_i\vers e_i)\cdot(B_j\vers e_j)=A_iB_j\,\vers e_i\cdot\vers e_j=A_iB_j\,\delta_{ij}=A_iB_i .
$$

With axes that were not orthonormal, the last two steps would fail. The delta is also how a factor is taken out of an expression that lacks a matching index: the eigenvalue equation $M_{ij}A_j=\lambda A_i$ becomes $(M_{ij}-\lambda\delta_{ij})A_j=0$, because $A_i$ can be written as $\delta_{ij}A_j$.

## Derivatives

The coordinates are independent of each other, so moving along $x_i$ changes $x_j$ only when $i=j$:

$$
\partial_ix_j=\delta_{ij} .
$$

With this rule and the product rule almost any derivative of a position-dependent field can be computed. The divergence of the position vector, for instance, is $\partial_ix_i=\delta_{ii}=3$. The gradient of the distance $r$ follows from $r^2=x_jx_j$. Differentiate both sides:

$$
2r\,\partial_ir=(\partial_ix_j)x_j+x_j(\partial_ix_j)=2\,\delta_{ij}x_j=2x_i
\quad\Rightarrow\quad \partial_ir=\frac{x_i}{r} ,
$$

which is the unit vector pointing away from the origin.

General identities take one line. For a scalar field $f$ and a vector field $\vec A$, the product rule gives

$$
\partial_i(fA_i)=(\partial_if)A_i+f\,\partial_iA_i,
$$

that is, $\nabla\cdot(f\vec A)=\nabla f\cdot\vec A+f\,\nabla\cdot\vec A$.

## Worked example: a radial field

Compute the [divergence](divergence.md) of $\vec F=r^n\,\vec r$, where $n$ is any real number, away from the origin if $n$ is negative. In components $F_i=r^nx_i$, so

$$
\partial_i(r^nx_i)=(\partial_ir^n)\,x_i+r^n\,\partial_ix_i
=n\,r^{n-1}\frac{x_i}{r}\,x_i+3r^n=(n+3)\,r^n ,
$$

using $x_ix_i=r^2$ in the last step. For $n=2$ at the point $(1,2,2)\unit{m}$, $r^2=1+4+4=9\unit{m^2}$ and the divergence is $5r^2=45\unit{m^2}$.

**Checks.** For $n=0$ the result is $3$, the divergence of $\vec r$ found above. For $n=-3$ it vanishes: this is the inverse-square field $\vec r/r^3$ of a point charge or a point mass, which has no sources away from the origin. Dimensions agree too, since $F$ has units $\mathrm{m}^{n+1}$ and its divergence $\mathrm{m}^n$.

## Common mistakes

- **Using an index three times.** $A_iB_iC_i$ has no meaning under the convention. It usually comes from substituting one expression into another that already uses the same letter.
- **Not renaming before multiplying.** The square of a dot product is $(A_iB_i)(A_jB_j)$. Written $A_iB_iA_iB_i$ it no longer says which factors are paired.
- **Unbalanced free indices.** $A_i=B_j$ is not an equation between vectors, and $A_i+c$ adds a vector to a scalar.
- **Cancelling a dummy index.** From $A_iB_i=A_iC_i$ it does not follow that $B_i=C_i$. It only says that $\vec A$ is perpendicular to $\vec B-\vec C$.
- **Moving a derivative like a number.** $\partial_i$ acts on everything to its right, so $\partial_iA_i$ and $A_i\partial_i$ are different things.
- **Summing without wanting to.** For a single diagonal entry, write "no sum over $i$" beside $M_{ii}$.

With all indices written as subscripts, the notation is limited to Cartesian axes. In oblique or curved coordinates two kinds of component exist, written with upper and lower indices, and a sum always pairs one of each; see [covariance and contravariance](covariance-and-contravariance.md).

## Connections

The dot product used here is an example of an [inner product](../../algebra/linear-algebra/inner-product.md). Cross products and curls need one more symbol, the [Levi-Civita symbol](levi-civita-symbol.md). How the components change when the axes are rotated is the subject of [Cartesian tensors](cartesian-tensors.md). The notation is standard wherever quantities have several directions attached, from the [inertia tensor](../../mechanics/rigid-body/inertia-tensor.md) to the [energy–momentum tensor](../../mechanics/classical-field-theory/energy-momentum-tensor.md).
