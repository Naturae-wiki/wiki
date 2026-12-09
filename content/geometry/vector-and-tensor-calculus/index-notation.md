---
id: geometry/vector-and-tensor-calculus/index-notation
title: Index notation
summary: Writing vector and tensor expressions with indices and the Einstein summation convention.
prerequisites: [algebra/linear-algebra/inner-product]
tags: [tensors, index-notation, summation-convention]
aliases: [notazione indiciale, convenzione di Einstein]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Index notation writes vectors and matrices by their components, such as $A_i$ and $M_{ij}$, and combines them with a compact summation rule. It turns long vector identities into short algebraic manipulations.

## Components and the summation convention

In three dimensions with Cartesian axes labelled $1,2,3$, a vector is $\vec A=\sum_iA_i\,\vers e_i$ and we write simply $A_i$. The Einstein convention says: **an index repeated twice in a single term is summed over $1,2,3$.** Thus

$$
\vec A\cdot\vec B=A_iB_i=A_1B_1+A_2B_2+A_3B_3,\qquad (M\vec A)_i=M_{ij}A_j,\qquad \operatorname{tr}M=M_{ii}
$$

A repeated index is a dummy index and can be renamed freely: $A_iB_i=A_jB_j$. An index that appears once in every term is a free index, and it must be the same in all terms of an equation. An index may never appear three times in one term.

## The Kronecker delta

The Kronecker delta is $\delta_{ij}=1$ if $i=j$ and $0$ otherwise. It is the identity matrix and acts as an index substitution:

$$
\delta_{ij}A_j=A_i,\qquad \delta_{ij}\delta_{jk}=\delta_{ik},\qquad \delta_{ii}=3
$$

The orthonormality of the basis is $\vers e_i\cdot\vers e_j=\delta_{ij}$, and $\vec A\cdot\vec B=\delta_{ij}A_iB_j$.

## Derivatives

Write $\partial_i=\partial/\partial x_i$. Then
$$
(\nabla f)_i=\partial_if,\qquad \nabla\cdot\vec A=\partial_iA_i,\qquad \nabla^2f=\partial_i\partial_if
$$
Since the position components obey $\partial_ix_j=\delta_{ij}$, we get $\nabla\cdot\vec r=\partial_ix_i=\delta_{ii}=3$.

**Example 1.** Prove $\nabla\cdot(f\vec A)=\nabla f\cdot\vec A+f\,\nabla\cdot\vec A$. In indices, $\partial_i(fA_i)=(\partial_if)A_i+f\,\partial_iA_i$, which is the product rule term by term.

**Example 2.** Compute $\nabla\cdot(\vec r\,r^2)$ with $r^2=x_jx_j$. First $\partial_i(x_i\,x_jx_j)=(\partial_ix_i)\,r^2+x_i\,\partial_i(x_jx_j)=3r^2+x_i\,2x_i=3r^2+2r^2=5r^2$. At $\vec r=(1,2,2)\unit{m}$, $r^2=9\unit{m^2}$ and the result is $45\unit{m^2}$.

**Check.** The divergence of $\vec r\,r^2$ should have dimensions $[L]^3/[L]=[L]^2$, matching $5r^2$.

**Limiting use.** In physics, index notation is the natural language for [tensors](cartesian-tensors.md) such as the inertia and stress tensors, and for cross products via the [Levi-Civita symbol](levi-civita-symbol.md).
