---
id: mechanics/hamiltonian-mechanics/symplectic-structure
title: Symplectic structure
summary: The geometric structure of phase space defined by a closed non-degenerate two-form underlying Hamiltonian dynamics.
prerequisites: [mechanics/hamiltonian-mechanics/poisson-brackets, mechanics/hamiltonian-mechanics/canonical-transformations]
tags: [symplectic, differential-forms, phase-space]
aliases: [struttura simplettica]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Hamilton's equations, canonical transformations, Poisson brackets and Liouville's theorem are all consequences of a single geometric object on phase space: the symplectic two-form. Seeing this gives a coordinate-free formulation of mechanics that also applies when phase space is not a flat $\mathbb R^{2n}$.

## The symplectic form

On phase space with coordinates $(q_i,p_i)$, define the [two-form](../../geometry/differential-geometry/differential-forms.md)

$$
\omega=\sum_{i=1}^n\dd q_i\wedge\dd p_i .
$$

It is **closed**, $\dd\omega=0$ (in fact $\omega=\dd(\sum_i q_i\,\dd p_i)$), and **non-degenerate**: if $\omega(X,Y)=0$ for all $Y$ then $X=0$. A manifold with such a form is a **symplectic manifold**; by Darboux's theorem every symplectic form can be written as above in suitable local coordinates. The phase space of a mechanical system is the cotangent bundle of the configuration space, with $p_i$ the cotangent fibre coordinates.

## Hamiltonian vector fields

For a function $H$ define a vector field $X_H$ by $\iota_{X_H}\omega=\dd H$, meaning $\omega(X_H,\cdot)=\dd H$. With $X_H=(X^q,X^p)$ and $\omega(X,\cdot)=\sum_i(X^{q_i}\dd p_i-X^{p_i}\dd q_i)$, this gives

$$
X^{q_i}=\frac{\partial H}{\partial p_i},\qquad X^{p_i}=-\frac{\partial H}{\partial q_i},
$$

which are [Hamilton's equations](hamiltons-equations.md). The Poisson bracket is $\{f,g\}=\omega(X_f,X_g)$, and the Jacobi identity is a consequence of $\dd\omega=0$.

## Invariance of the form

By Cartan's formula for the [Lie derivative](../../geometry/differential-geometry/lie-derivative.md),

$$
\mathcal L_{X_H}\omega=\dd(\iota_{X_H}\omega)+\iota_{X_H}\dd\omega=\dd\dd H+0=0 ,
$$

so the Hamiltonian flow preserves $\omega$. A transformation is canonical exactly when it preserves $\omega$. Consequently it also preserves $\omega^n/n!=\dd q_1\wedge\dd p_1\wedge\cdots$, the phase-space volume form, which proves [Liouville's theorem](liouvilles-theorem.md). Moreover it preserves each $\int\omega$ over a two-dimensional surface, and for $n=1$ this is just area.

## Worked example

In one degree of freedom, $\omega=\dd q\wedge\dd p$ is the area element. In matrix form, a linear map $(q,p)\mapsto M(q,p)$ is canonical when $M^{\mathsf T}\mathsf JM=\mathsf J$ with $\mathsf J=\begin{pmatrix}0&1\\-1&0\end{pmatrix}$, which for $2\times2$ matrices is equivalent to $\det M=1$. The free particle with mass $m$ has

$$
M=\begin{pmatrix}1&t/m\\0&1\end{pmatrix},\qquad\det M=1 ,
$$

so its flow is symplectic. For $m=2\unit{kg}$ and $t=3\unit s$, the entry $t/m=1.5\unit{s/kg}$ and $\det M=1\cdot1-1.5\cdot0=1$. For the oscillator with $m=\omega=1$, the flow is the rotation by angle $t$, with $\det=\cos^2t+\sin^2t=1$.

**Limiting case.** For $n=1$ non-degeneracy is the statement $\omega\neq0$, a nonvanishing area form; every orientable surface carries one, but for $n\ge2$ the existence of $\omega$ forces phase space to be even-dimensional.
