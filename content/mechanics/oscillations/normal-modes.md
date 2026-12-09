---
id: mechanics/oscillations/normal-modes
title: Normal modes
summary: Independent collective patterns of oscillation, each with its own frequency, that diagonalise a coupled system.
prerequisites: [mechanics/oscillations/coupled-oscillators, mechanics/oscillations/small-oscillations]
tags: [oscillations, normal-modes, eigenvalues]
aliases: [modi normali]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

A normal mode is a motion in which every part of a system oscillates at the same frequency, with fixed relative amplitudes. Any small oscillation of a coupled system is a superposition of its normal modes.

## The eigenvalue problem

Let a system with $n$ degrees of freedom have coordinates $q_i$ measured from a stable equilibrium. To quadratic order its kinetic and potential energies are

$$
T = \tfrac12\,\dot{\vec q}^{\,\mathsf T} M\,\dot{\vec q}, \qquad V = \tfrac12\,\vec q^{\,\mathsf T}K\,\vec q ,
$$

where $M$ (mass matrix) and $K$ (stiffness matrix) are real, symmetric and positive definite. The equations of motion are $M\ddot{\vec q} = -K\vec q$. Looking for $\vec q(t) = \vec a\,\cos(\omega t+\varphi)$ gives

$$
\left(K - \omega^2 M\right)\vec a = 0 .
$$

Non-trivial solutions require $\det(K-\omega^2M)=0$, a polynomial of degree $n$ in $\omega^2$ (see [eigenvalues and eigenvectors](../../algebra/linear-algebra/eigenvalues-and-eigenvectors.md)). Its roots are the squared normal frequencies $\omega_\alpha^2$, and each has an eigenvector $\vec a_\alpha$, the mode shape. Positive definiteness guarantees real $\omega_\alpha>0$.

## Orthogonality and normal coordinates

Mode shapes with different frequencies satisfy $\vec a_\alpha^{\,\mathsf T}M\vec a_\beta = 0$ for $\alpha\ne\beta$, and they can be scaled so that $\vec a_\alpha^{\,\mathsf T}M\vec a_\alpha=1$. Expanding $\vec q(t) = \sum_\alpha Q_\alpha(t)\,\vec a_\alpha$ then diagonalises both energies:

$$
T = \tfrac12\sum_\alpha \dot Q_\alpha^2, \qquad V = \tfrac12\sum_\alpha\omega_\alpha^2Q_\alpha^2 ,
$$

so each normal coordinate $Q_\alpha$ obeys $\ddot Q_\alpha = -\omega_\alpha^2Q_\alpha$, an independent [harmonic oscillator](harmonic-oscillator.md). The general motion is $Q_\alpha = C_\alpha\cos(\omega_\alpha t+\varphi_\alpha)$ with $2n$ constants fixed by the initial positions and velocities, and the energy of each mode is separately conserved. For equal masses, $M$ is a multiple of the identity and the mode shapes are the ordinary orthogonal eigenvectors of $K$.

## Worked example

A mass $m$ is joined to a wall by a spring $k$, and to a second mass $2m$ by another spring $k$ (the second mass has a free end). With coordinates $x_1,x_2$,

$$
M = \begin{pmatrix} m & 0 \\ 0 & 2m\end{pmatrix}, \qquad K = \begin{pmatrix} 2k & -k \\ -k & k\end{pmatrix}.
$$

Setting $\lambda = m\omega^2/k$, the condition $\det(K-\omega^2M) = (2-\lambda)(1-2\lambda) - 1 = 2\lambda^2-5\lambda+1 = 0$ gives $\lambda = (5\mp\sqrt{17})/4$, i.e. $\lambda_1\approx0.219$ and $\lambda_2\approx2.281$. The frequencies are $\omega_1 \approx 0.468\sqrt{k/m}$ and $\omega_2\approx1.510\sqrt{k/m}$. From the first row, $(2-\lambda)a_1 = a_2$, the mode shapes are $\vec a_1\propto(1,\,1.781)$ (both masses move the same way) and $\vec a_2\propto(1,\,-0.281)$ (opposite ways, with the heavy mass moving less). Orthogonality check: $a_1^{\mathsf T}Ma_2 = m\left[1 + 2(1.781)(-0.281)\right] = m\,(1-1.000) \approx 0$.

Limiting cases: the equal-mass chain gives modes in-phase and out-of-phase, as for [coupled oscillators](coupled-oscillators.md); if the second mass were infinite the first would oscillate alone at $\sqrt{2k/m}$. The number of modes equals the number of degrees of freedom, and for a continuous string the same idea leads to standing waves with infinitely many modes.
