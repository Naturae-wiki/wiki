---
id: algebra/lie-groups-and-lie-algebras/spinors
title: Spinors
summary: Objects transforming under spinor representations of rotation and Lorentz groups.
prerequisites: [algebra/lie-groups-and-lie-algebras/su2-group, algebra/lie-groups-and-lie-algebras/lorentz-and-poincare-groups]
tags: [spinors, spin, dirac, weyl]
aliases: [spinori]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

A spinor is an object that transforms under a representation of the double cover of the rotation or Lorentz group that has no counterpart in ordinary vectors and tensors. Spinors are needed to describe fermions: electrons, quarks and neutrinos have half-integer spin and their wave functions are spinors.

## Pauli spinors

Under a rotation by angle $\theta$ about the unit vector $\vers n$, a vector transforms with a $3\times3$ matrix from $\mathrm{SO}(3)$ and a two-component Pauli spinor $\chi$ transforms with the $\mathrm{SU}(2)$ matrix

$$
\chi\to U\chi,\qquad U=\exp\!\left(-\mathrm i\,\tfrac\theta2\,\vers n\cdot\vec\sigma\right),
$$

where $\vec\sigma$ are the Pauli matrices. A spin-$\tfrac12$ particle has $\vec S=\tfrac\hbar2\vec\sigma$. The half-angle in the exponent has a physical consequence. For $\theta=2\pi$, $U=\cos\pi-\mathrm i\,\vers n\cdot\vec\sigma\sin\pi=-\mathbb 1$: a $360^\circ$ rotation reverses the sign of a spinor, and only $720^\circ$ restores it. Numerical check: $\theta=4\pi$ gives $\cos2\pi=1$. Observable quantities are bilinear in $\chi$, such as $\chi^\dagger\vec\sigma\chi$, and are unchanged by the sign.

## Lorentz spinors

The Lorentz algebra is, over the complex numbers, two copies of $\mathfrak{su}(2)$ (see [Lorentz and Poincare groups](lorentz-and-poincare-groups.md)), and its irreducible representations are labelled by $(j_A,j_B)$. The two fundamental ones are two-component Weyl spinors:

- left-handed $(\tfrac12,0)$: $\psi_L\to\exp\!\left[\,-\tfrac{\mathrm i}{2}\vec\theta\cdot\vec\sigma-\tfrac12\vec\varphi\cdot\vec\sigma\right]\psi_L$,
- right-handed $(0,\tfrac12)$: $\psi_R\to\exp\!\left[\,-\tfrac{\mathrm i}{2}\vec\theta\cdot\vec\sigma+\tfrac12\vec\varphi\cdot\vec\sigma\right]\psi_R$,

where $\vec\theta$ is the rotation vector and $\vec\varphi$ the rapidity vector (sign conventions for boosts vary between books). Both transform identically under rotations, and differ only under boosts. A massive charged particle, such as the electron, needs both chiralities: the Dirac spinor is the four-component object

$$
\Psi=\begin{pmatrix}\psi_L\\ \psi_R\end{pmatrix},
$$

which obeys the Dirac equation $(\mathrm i\hbar\gamma^\mu\partial_\mu-mc)\Psi=0$. The matrices $\gamma^\mu$ are discussed in [Clifford algebras](clifford-algebras.md). Neutrinos in the Standard Model are described by left-handed Weyl spinors.

## Worked example

Take spin up along $z$, $\chi=(1,0)^T$ and rotate by $\pi$ about $y$. Then $U=\cos\tfrac\pi2-\mathrm i\sigma_y\sin\tfrac\pi2=-\mathrm i\sigma_y=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$ and $U\chi=(0,1)^T$: spin down, so $\chi^\dagger\sigma_z\chi$ goes from $+1$ to $-1$, as expected for a half turn. The norm $\chi^\dagger\chi=1$ is preserved because $U$ is unitary. The two-valuedness appears when comparing $\theta=0$ and $\theta=2\pi$: the same physical orientation, spinors differing by a sign.

## Use in physics

Because $\chi$ and $-\chi$ describe the same physical state, spinors are representations of the double cover $\mathrm{SU}(2)$ of $\mathrm{SO}(3)$ and $\mathrm{SL}(2,\mathbb C)$ of the Lorentz group, not of the groups themselves. Spinors also define the spin-statistics link in quantum field theory and the structure of the weak interaction, where only left-handed fermions couple to the $W$ boson. In curved spacetime, spinors require a choice of frame and a spin connection, an application of [connections](../../geometry/differential-geometry/connections-and-covariant-derivative.md).
