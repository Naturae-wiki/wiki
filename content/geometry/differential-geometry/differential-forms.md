---
id: geometry/differential-geometry/differential-forms
title: Differential forms
summary: Antisymmetric covariant tensor fields integrated over submanifolds, with the exterior derivative.
prerequisites: [geometry/differential-geometry/vector-fields-on-manifolds, algebra/linear-algebra/dual-spaces]
tags: [differential-forms, exterior-derivative, stokes-theorem]
aliases: [forme differenziali]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Differential forms are the objects that can be integrated over curves, surfaces and volumes of a manifold without any need for a metric. A $p$-form is a field that takes $p$ [vectors](vector-fields-on-manifolds.md) at a point and returns a number, linearly and antisymmetrically in the vectors. Electromagnetism, thermodynamics and Hamiltonian mechanics are naturally written in this language.

## Forms and the wedge product

A $1$-form $\omega=\omega_\mu\,\dd x^\mu$ is an element of the [dual space](../../algebra/linear-algebra/dual-spaces.md) of the tangent space: $\omega(V)=\omega_\mu V^\mu$. The basis $\dd x^\mu$ is dual to $\partial_\mu$, and the components $\omega_\mu$ transform covariantly. The wedge product builds higher forms and is antisymmetric:

$$
\dd x^\mu\wedge\dd x^\nu=-\dd x^\nu\wedge\dd x^\mu .
$$

A $p$-form has components $\omega_{\mu_1\dots\mu_p}$ antisymmetric in all indices, and in $n$ dimensions $\binom np$ independent components. For $\alpha$ a $p$-form and $\beta$ a $q$-form, $\alpha\wedge\beta=(-1)^{pq}\beta\wedge\alpha$. The top degree $p=n$ has one component, and an $n$-form is what one integrates over the whole manifold: under a change of coordinates its component picks up the Jacobian, as a volume element does.

## Exterior derivative

The exterior derivative $\dd$ maps $p$-forms to $(p+1)$-forms. On $\omega=\omega_{\mu_1\dots\mu_p}\dd x^{\mu_1}\wedge\dots\wedge\dd x^{\mu_p}$,

$$
\dd\omega=\partial_\nu\omega_{\mu_1\dots\mu_p}\,\dd x^\nu\wedge\dd x^{\mu_1}\wedge\dots\wedge\dd x^{\mu_p},
\qquad \dd^2=0 .
$$

The property $\dd^2=0$ follows because $\partial_\mu\partial_\nu$ is symmetric while $\dd x^\mu\wedge\dd x^\nu$ is antisymmetric. A form with $\dd\omega=0$ is closed; one with $\omega=\dd\eta$ is exact. Every exact form is closed, and on a region without holes the converse also holds (the Poincare lemma). In $\mathbb R^3$, $\dd$ acting on $0$-, $1$- and $2$-forms reproduces the gradient, curl and divergence, and $\dd^2=0$ expresses $\nabla\times\nabla f=0$ and $\nabla\cdot(\nabla\times\vec A)=0$.

## Stokes' theorem and a worked example

For a region $D$ of dimension $p+1$ with boundary $\partial D$, and $\omega$ a $p$-form,

$$
\int_D\dd\omega=\int_{\partial D}\omega .
$$

This single statement contains the fundamental theorem of calculus, Green's, Gauss's and Kelvin-Stokes' theorems. **Example:** let $\omega=x\,\dd y-y\,\dd x$ on $\mathbb R^2$. Then $\dd\omega=\dd x\wedge\dd y-\dd y\wedge\dd x=2\,\dd x\wedge\dd y$. On the unit disc $D$, $\int_D\dd\omega=2\times\text{area}=2\pi$. On the boundary circle $x=\cos t$, $y=\sin t$, $\dd x=-\sin t\,\dd t$, $\dd y=\cos t\,\dd t$, so $\omega=(\cos^2t+\sin^2t)\dd t=\dd t$ and $\oint\omega=\int_0^{2\pi}\dd t=2\pi$. Both sides agree.

## Use in physics

The electromagnetic potential is a $1$-form $A=A_\mu\dd x^\mu$ and the field strength is the $2$-form $F=\dd A$. Then $\dd F=0$ is automatically true and contains the homogeneous Maxwell equations (Gauss's law for magnetism and Faraday's law); the dynamics is $\dd{\star F}=\star J$ with the Hodge star defined by a metric. In Hamiltonian mechanics the symplectic form $\omega=\dd p\wedge\dd q$ is a closed $2$-form, and its integral over a surface of phase space is the same under time evolution (Poincare invariant). The gauge-field generalisation is in [fiber bundles and gauge connections](fiber-bundles-and-gauge-connections.md).
