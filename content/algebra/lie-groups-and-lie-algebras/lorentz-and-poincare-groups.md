---
id: algebra/lie-groups-and-lie-algebras/lorentz-and-poincare-groups
title: Lorentz and Poincare groups
summary: Symmetry groups of special relativity, with boosts, rotations and translations.
prerequisites: [algebra/lie-groups-and-lie-algebras/lie-groups-and-lie-algebras]
tags: [lorentz-group, poincare-group, boosts, relativity]
aliases: [gruppi di Lorentz e di Poincaré, gruppo di Lorentz, gruppo di Poincaré]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

The Lorentz group consists of all linear transformations of spacetime coordinates that preserve the interval $s^2=c^2t^2-x^2-y^2-z^2$. Adding translations gives the Poincare group, the full group of symmetries of flat spacetime. Both are [Lie groups](lie-groups-and-lie-algebras.md), with six and ten parameters respectively.

## Definition

Let $x^\mu=(ct,x,y,z)$ and $\eta=\mathrm{diag}(1,-1,-1,-1)$. A Lorentz transformation is a real $4\times4$ matrix $\Lambda$ with

$$
\Lambda^T\eta\Lambda=\eta ,
$$

so that $x^T\eta x$ is invariant. This group is called $\mathrm O(1,3)$. Its connected component containing the identity, the proper orthochronous group $\mathrm{SO}^+(1,3)$, preserves orientation and the direction of time. It is non-compact because boosts have an unbounded parameter.

## Generators and algebra

There are six generators: three rotation generators $J_i$ and three boost generators $K_i$. A boost with velocity $\beta=v/c$ along $x$ acts on $(ct,x)$ as

$$
\begin{pmatrix}ct'\\x'\end{pmatrix}=\begin{pmatrix}\cosh\varphi&-\sinh\varphi\\-\sinh\varphi&\cosh\varphi\end{pmatrix}\begin{pmatrix}ct\\x\end{pmatrix},\qquad \tanh\varphi=\beta ,
$$

where $\varphi$ is the rapidity. In a common convention the algebra is

$$
[J_i,J_j]=\mathrm i\epsilon_{ijk}J_k,\quad
[J_i,K_j]=\mathrm i\epsilon_{ijk}K_k,\quad
[K_i,K_j]=-\mathrm i\epsilon_{ijk}J_k .
$$

The minus sign in the last relation encodes Thomas precession: two boosts in different directions do not compose to a pure boost but to a boost combined with a rotation. The combinations $\vec A=(\vec J+\mathrm i\vec K)/2$ and $\vec B=(\vec J-\mathrm i\vec K)/2$ commute with each other and each satisfies the $\mathrm{SU}(2)$ algebra, so the Lorentz algebra is, over the complex numbers, two copies of $\mathfrak{su}(2)$. Finite-dimensional representations are labelled by a pair $(j_A,j_B)$; see [spinors](spinors.md).

## Worked example: adding rapidities

Boosts along the same axis commute and their rapidities add. Take $\beta=0.6$: $\varphi=\operatorname{artanh}0.6=\tfrac12\ln\frac{1.6}{0.4}=\ln2$, $\gamma=\cosh\varphi=\tfrac12(2+\tfrac12)=1.25$ (equal to $1/\sqrt{1-0.36}$). Two such boosts give rapidity $2\ln2$, and

$$
\beta_\text{tot}=\tanh(2\ln2)=\frac{4-\tfrac14}{4+\tfrac14}=\frac{3.75}{4.25}\approx0.8824 ,
$$

in agreement with the velocity addition law $(0.6+0.6)/(1+0.36)=1.2/1.36\approx0.8824$. Limiting case: for $\beta\ll1$, $\varphi\approx\beta$ and the boost reduces to the Galilean one $x'=x-vt$.

## Poincare group

Adding four translations $P_\mu$ gives a ten-dimensional group, with algebra including

$$
[P_\mu,P_\nu]=0,\qquad [J_i,P_j]=\mathrm i\epsilon_{ijk}P_k,\qquad [K_i,P_0]=\mathrm i P_i .
$$

Its irreducible unitary representations describe elementary particles: they are labelled by the mass, given by the Casimir $P^\mu P_\mu=m^2c^2$, and by the spin, from the second Casimir (the Pauli-Lubanski vector squared). This is Wigner's classification of particles.
