---
id: geometry/vector-and-tensor-calculus/cartesian-tensors
title: Cartesian tensors
summary: Multi-index quantities that transform under rotations of Cartesian axes, such as the inertia and stress tensors.
prerequisites: [geometry/vector-and-tensor-calculus/index-notation, geometry/vector-and-tensor-calculus/levi-civita-symbol]
tags: [tensors, rotations, inertia-tensor]
aliases: [tensori cartesiani]
references:
  - title: "Cartesian tensor"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Cartesian_tensor"
    license: "CC-BY-SA-4.0"
    note: "Transformation of vectors and second-order tensors under orthogonal changes of axes; pseudotensors."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---
Push on a rubber block and ask what force one part of it exerts on the next. The answer depends on the surface you imagine cutting through the block: turn the cut and the force changes in size and direction. No single vector can hold this information. What does hold it is a machine that takes a direction and returns a force, in a linear way. Such a machine is a **tensor**. In a set of axes it is described by a table of numbers. Turn the axes and the numbers change, but the machine does not, and that requirement fixes exactly *how* the numbers must change. **Cartesian tensors** are the version of this idea restricted to perpendicular axes with equal units of length, where the only changes allowed are rotations and reflections.

## The transformation law

Let $\vers e_j$ be the old unit vectors along the axes and $\vers e'_i=R_{ij}\vers e_j$ the new ones, with repeated indices summed as in [index notation](index-notation.md). The number $R_{ij}$ is the cosine of the angle between new axis $i$ and old axis $j$. Both sets are orthonormal, so $R$ is an orthogonal matrix: $R_{ik}R_{jk}=\delta_{ij}$ and $R_{ki}R_{kj}=\delta_{ij}$.

A vector $\vec A$ is an arrow that stays where it is. Its new components are its projections on the new axes,

$$
A'_i=\vers e'_i\cdot\vec A=R_{ij}A_j .
$$

A tensor of **rank** $n$ is a quantity with $n$ indices whose components change with one factor of $R$ for each index:

$$
T'_{ij}=R_{ik}R_{jl}\,T_{kl}, \qquad T'_{ijk\ldots}=R_{ip}R_{jq}R_{kr}\cdots T_{pqr\ldots}
$$

Scalars have rank 0 and vectors rank 1. All components of a Cartesian tensor have the same units.

## Where the law comes from

Return to the block. Let $\vers n$ be the unit normal to a cut, with components $n_j$, and $t_i$ the force per unit area on it, in pascals. They are related by the **stress tensor**, $t_i=\sigma_{ij}n_j$. In the new axes the same law must read $t'_i=\sigma'_{ij}n'_j$. Express the new force through the old one:

$$
t'_i=R_{ik}t_k=R_{ik}\,\sigma_{kl}\,n_l .
$$

Now write the old normal in terms of the new. Multiplying $n'_j=R_{jl}n_l$ by $R_{jm}$ and summing over $j$ gives $n_m=R_{jm}n'_j$. Insert it:

$$
t'_i=R_{ik}R_{jl}\,\sigma_{kl}\,n'_j .
$$

This holds for every direction of $\vers n$, so the coefficient of $n'_j$ is $\sigma'_{ij}=R_{ik}R_{jl}\sigma_{kl}$. In matrix form, $\sigma'=R\,\sigma R^{\mathsf T}$. The law is thus a consequence, not a definition pulled out of the air: any linear relation between two vectors defines a rank-2 tensor. Another example is Ohm's law in a crystal, where the current density need not be parallel to the electric field.

## Worked example: turning a stress

A thin plate is loaded in its own plane with $\sigma_{11}=80$, $\sigma_{22}=20$ and $\sigma_{12}=\sigma_{21}=30\unit{MPa}$. Turn the axes anticlockwise by $\alpha$. Then $R_{11}=R_{22}=\cos\alpha$, $R_{12}=\sin\alpha$, $R_{21}=-\sin\alpha$, and the law gives

$$
\begin{aligned}
\sigma'_{11}&=\sigma_{11}\cos^2\alpha+\sigma_{22}\sin^2\alpha+2\sigma_{12}\sin\alpha\cos\alpha,\\
\sigma'_{12}&=(\sigma_{22}-\sigma_{11})\sin\alpha\cos\alpha+\sigma_{12}(\cos^2\alpha-\sin^2\alpha).
\end{aligned}
$$

The shear component $\sigma'_{12}$ vanishes when $\tan2\alpha=2\sigma_{12}/(\sigma_{11}-\sigma_{22})=1$, that is, at $\alpha=22.5^\circ$. There $\cos^2\alpha=0.8536$, $\sin^2\alpha=0.1464$ and $\sin\alpha\cos\alpha=0.3536$, so $\sigma'_{11}=68.28+2.93+21.21=92.4\unit{MPa}$. In the same way $\sigma'_{22}=7.6\unit{MPa}$.

![The same stress in a plate, seen in two sets of axes. (a) In the original axes each face carries a normal stress (solid arrows, 80 and 20 MPa) and a shear stress (dashed arrows, 30 MPa). (b) In axes turned by 22.5 degrees only normal stresses remain, 92.4 and 7.6 MPa. The components differ; the state of the material does not.](../../../figures/geometry/vector-and-tensor-calculus/stress-rotated-axes.svg)

The table has changed completely, but some combinations have not. The trace is $80+20=100\unit{MPa}$ before and $92.4+7.6=100\unit{MPa}$ after. The determinant of the $2\times2$ block is $80\times20-30^2=700\unit{MPa^2}$ before, and $92.43\times7.57=700\unit{MPa^2}$ after. These **invariants** describe the stress itself rather than our choice of axes.

## Building tensors and invariants

New tensors are made from old ones by a few operations, and the transformation law shows that each result is again a tensor.

- **Outer product.** $T_{ij}=A_iB_j$ has rank 2, since each vector brings its own factor of $R$.
- **Contraction.** Setting two indices equal and summing removes two ranks. For the trace, $T'_{ii}=R_{ik}R_{il}T_{kl}=\delta_{kl}T_{kl}=T_{kk}$, a scalar.
- **Symmetric and antisymmetric parts.** $T_{ij}=\tfrac12(T_{ij}+T_{ji})+\tfrac12(T_{ij}-T_{ji})$, and a rotation never mixes the two.

Taking out the trace as well splits any rank-2 tensor into three pieces that rotate separately:

$$
T_{ij}=\underbrace{\tfrac13T_{kk}\,\delta_{ij}}_{1}+\underbrace{\tfrac12(T_{ij}-T_{ji})}_{3}+\underbrace{\tfrac12(T_{ij}+T_{ji})-\tfrac13T_{kk}\,\delta_{ij}}_{5} .
$$

The numbers count independent components, and $1+3+5=9$. The antisymmetric piece is equivalent to an axial vector through the [Levi-Civita symbol](levi-civita-symbol.md). In a fluid, for example, the first piece of the stress is a pressure, equal in all directions, up to a sign.

## Isotropic tensors

Some tensors have the same components in every right-handed set of axes. At rank 2 the only ones are multiples of the Kronecker delta: $R_{ik}R_{jl}\,\lambda\delta_{kl}=\lambda R_{ik}R_{jk}=\lambda\delta_{ij}$. At rank 3 they are multiples of $\varepsilon_{ijk}$, which changes sign under a reflection unless a factor $\det R$ is added; quantities of that kind are called **pseudotensors**. No vector except zero is isotropic, because a non-zero arrow always singles out a direction.

This limits physics strongly. In a material with no preferred direction, the conductivity must be $\lambda\delta_{ij}$, so the current is parallel to the field and one number replaces nine.

## Common mistakes

- **"Anything with indices is a tensor."** Take the squares of the components of a vector, $(A_1^2,A_2^2,A_3^2)$. For $\vec A=(1,0,0)$ they are $(1,0,0)$. After a $45^\circ$ turn about the third axis the components of $\vec A$ are $(0.71,-0.71,0)$ and their squares $(0.5,0.5,0)$, whereas a vector $(1,0,0)$ would have become $(0.71,-0.71,0)$. The list of squares is not a vector.
- **Confusing turned axes with a turned object.** Here the object is fixed and the axes move. Rotating the object instead uses the inverse matrix, which reverses the sign of every angle.
- **Using $T'=RT$.** A rank-2 tensor needs a factor of $R$ on each side.
- **Reading rank as matrix rank.** The rank here is the number of indices. Many texts say *order* to avoid the clash.
- **Applying the law to curved or oblique coordinates.** It relies on orthonormal axes, which make $R^{-1}=R^{\mathsf T}$.

## Connections

This page rests on [index notation](index-notation.md) and the [Levi-Civita symbol](levi-civita-symbol.md). The best-known example in mechanics is the [inertia tensor](../../mechanics/rigid-body/inertia-tensor.md), and finding the axes in which a symmetric tensor is diagonal is an [eigenvalue problem](../../algebra/linear-algebra/eigenvalues-and-eigenvectors.md). The $1+3+5$ split returns in quantum mechanics with [tensor operators](../../quantum-mechanics/angular-momentum/tensor-operators.md). When the coordinates are no longer Cartesian, a single kind of factor no longer serves for every index, and the next step is [covariance and contravariance](covariance-and-contravariance.md).
