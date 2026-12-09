---
id: geometry/vector-and-tensor-calculus/cartesian-tensors
title: Cartesian tensors
summary: Multi-index quantities that transform under rotations of Cartesian axes, such as the inertia and stress tensors.
prerequisites: [geometry/vector-and-tensor-calculus/index-notation, geometry/vector-and-tensor-calculus/levi-civita-symbol]
tags: [tensors, rotations, inertia-tensor]
aliases: [tensori cartesiani]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

A Cartesian tensor is a set of components, labelled by indices, that transforms in a definite way when the Cartesian axes are rotated. It captures physical quantities, such as stress or the moment of inertia, that do not depend on the chosen axes even though their components do.

## Transformation law

Rotate the axes so that the new basis is $\vers e'_i=R_{ij}\vers e_j$, with $R$ an orthogonal matrix: $R_{ik}R_{jk}=\delta_{ij}$. Using the [index notation](index-notation.md), components transform as

$$
A'_i=R_{ij}A_j,\qquad T'_{ij}=R_{ik}R_{jl}T_{kl},\qquad T'_{ijk\ldots}=R_{ip}R_{jq}R_{kr}\cdots T_{pqr\ldots}
$$

The number of indices is the rank: scalars are rank 0, vectors rank 1, and $T_{ij}$ rank 2. A quantity is a tensor because of how it transforms, not because it has indices; a list of three numbers that does not follow the first law is not a vector.

## Building tensors

- Outer product: $T_{ij}=A_iB_j$ is a rank-2 tensor.
- Contraction: setting two indices equal and summing, such as $T_{ii}$, lowers the rank by two. The trace is a scalar, invariant under rotations.
- Symmetric and antisymmetric parts: $T_{ij}=S_{ij}+W_{ij}$ with $S_{ij}=\tfrac12(T_{ij}+T_{ji})$ and $W_{ij}=\tfrac12(T_{ij}-T_{ji})$. The parts do not mix under rotations.
- The symbols $\delta_{ij}$ and $\varepsilon_{ijk}$ have the same components in all right-handed frames (isotropic tensors). Under reflections $\varepsilon_{ijk}$ picks up a sign, so it is a pseudotensor.

## Physical examples

The moment of inertia tensor of a rigid body is $I_{ij}=\int\rho\,(r^2\delta_{ij}-x_ix_j)\,\dd V$, relating angular velocity to angular momentum through $L_i=I_{ij}\omega_j$. The stress tensor $\sigma_{ij}$ gives the force per unit area on a surface with normal $\vers n$ as $t_i=\sigma_{ij}n_j$. The linear relation between two vectors, $J_i=\sigma_{ij}E_j$ in an anisotropic conductor, is another example of a rank-2 tensor.

**Example.** Take $T_{ij}=\operatorname{diag}(3,1,0)$ in units of $\mathrm{kg\,m^2}$ and rotate by $90^\circ$ about the third axis, so that $\vers e'_1=\vers e_2$ and $\vers e'_2=-\vers e_1$. The new components are $T'_{11}=T_{22}=1$ and $T'_{22}=T_{11}=3$, while $T'_{33}=0$: the new matrix is $\operatorname{diag}(1,3,0)$. The trace is $3+1+0=4=1+3+0$ in both frames, as it must be.

**Check.** A rank-2 tensor $T_{ij}$ with $T'_{ij}=R_{ik}R_{jl}T_{kl}$ keeps its determinant: $\det T'=\det(RTR^{\mathsf T})=\det T$. Here both determinants are $0$.

**Limiting case.** For an isotropic tensor $T_{ij}=\lambda\delta_{ij}$ (for example the inertia tensor of a uniform sphere), the components are identical in every rotated frame, so the rotation law does nothing.
