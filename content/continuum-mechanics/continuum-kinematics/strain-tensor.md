---
id: continuum-mechanics/continuum-kinematics/strain-tensor
title: "Strain tensor"
summary: "A measure of local stretching and shearing, from finite Green-Lagrange strain to the small-strain tensor."
prerequisites: [continuum-mechanics/continuum-kinematics/deformation-gradient]
tags: [continuum-mechanics, kinematics, strain, tensors, elasticity]
aliases: [tensore di deformazione, tensore delle deformazioni]
references:
  - title: "Infinitesimal strain theory"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Infinitesimal_strain_theory"
    license: "CC-BY-SA-4.0"
    note: "Text only: normal strains on the diagonal, engineering shear as change of a right angle, trace as relative volume change, skew-symmetric rotation, principal strains, compatibility."
  - title: "Elastic waves in bearing raceways: the forward and inverse problem"
    author: "Jessica J. Kent, Matheus de C. Loures, Art L. Gower"
    url: "https://arxiv.org/abs/2412.14928"
    license: "CC-BY-4.0"
    note: "Definition of the small-strain tensor as the symmetric part of the displacement gradient, below eq. 2.5."
  - title: "Notes on rate equations in nonlinear continuum mechanics"
    author: "Daniel Aubram"
    url: "https://arxiv.org/abs/1709.10048"
    license: "CC-BY-4.0"
    note: "Definition 2.12: Green-Lagrange strain as half of (C - I), with C the product of the transposed deformation gradient and the gradient."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Pull a rubber band, turn a book on a table, twist a wet towel. In all three cases the material points move, but only in the first and the third is the material itself *strained*: some distances between neighbouring points have changed. Turning the book moves every point and strains nothing. A measure of strain must therefore ignore translations and rotations and record only changes of length and angle.

One number cannot do this, because a piece of material may lengthen in one direction, shorten in another and change its angles as well. The **strain tensor** is a symmetric $3\times3$ matrix, given at each point, from which the stretching of a short fibre in any direction and the change of angle between any two fibres can be computed. There is an exact version, valid for deformations of any size, and a linear version, good enough for the tiny strains of steel, rock or glass, on which ordinary elasticity is built.

## The exact measure: Green-Lagrange strain

As in the page on the [deformation gradient](deformation-gradient.md), a material point with label $\vec X$ moves to $\vec x$, its displacement is $\vec u=\vec x-\vec X$, and a short fibre $\dd\vec X$ becomes $\dd\vec x=F\,\dd\vec X$, with $F=I+H$ and $H_{ij}=\partial u_i/\partial X_j$. For simplicity all indices are written in lower case here, and a repeated index is summed from 1 to 3.

Compare the squared length of the fibre after and before, $\dd s^2$ and $\dd S^2$:

$$
\dd s^2-\dd S^2=\dd\vec X\cdot F^{\mathsf T}F\,\dd\vec X-\dd\vec X\cdot\dd\vec X=2\,\dd\vec X\cdot E\,\dd\vec X,\qquad E=\tfrac12\left(F^{\mathsf T}F-I\right).
$$

$E$ is the **Green-Lagrange strain tensor**. It is symmetric and dimensionless, and it is zero exactly when no fibre through the point changes its length. If the motion adds a rotation $Q$ after the deformation, $F$ becomes $QF$, but $(QF)^{\mathsf T}QF=F^{\mathsf T}Q^{\mathsf T}QF=F^{\mathsf T}F$: the strain does not notice.

Substituting $F=I+H$ gives $F^{\mathsf T}F=I+H+H^{\mathsf T}+H^{\mathsf T}H$, or in components

$$
E_{ij}=\frac12\left(\frac{\partial u_i}{\partial X_j}+\frac{\partial u_j}{\partial X_i}+\frac{\partial u_k}{\partial X_i}\frac{\partial u_k}{\partial X_j}\right).
$$

The components have direct meanings. A fibre along $\vec e_1$ is stretched by the factor $\lambda_1=\sqrt{1+2E_{11}}$. Two fibres initially along $\vec e_1$ and $\vec e_2$ become $F\vec e_1$ and $F\vec e_2$, whose dot product is $(F^{\mathsf T}F)_{12}=2E_{12}$. If the right angle between them has closed by $\gamma_{12}$, the cosine of the new angle is $\sin\gamma_{12}$, so

$$
\sin\gamma_{12}=\frac{2E_{12}}{\sqrt{1+2E_{11}}\,\sqrt{1+2E_{22}}} .
$$

## The small-strain tensor

In most solids used in engineering, elastic strains are of order $10^{-3}$ or less. **Assume that every component of $H$ is much smaller than 1**, say of order $h$. The quadratic term is then of order $h^2$ and is dropped, which leaves the **small-strain** (or infinitesimal) tensor

$$
\varepsilon_{ij}=\frac12\left(\frac{\partial u_i}{\partial x_j}+\frac{\partial u_j}{\partial x_i}\right).
$$

Here $\partial/\partial X_j$ has been replaced by $\partial/\partial x_j$. This is consistent: by the chain rule $\partial u_i/\partial X_j=(\partial u_i/\partial x_k)F_{kj}$, and $F_{kj}=\delta_{kj}+H_{kj}$, so the two differ only by terms of order $h^2$, already neglected.

To the same order the formulas above become linear.

- **Normal strains.** $\lambda_1=\sqrt{1+2E_{11}}\approx1+\varepsilon_{11}$, so $\varepsilon_{11}$ is the relative elongation of a fibre along $x_1$. For a general unit vector $\vec N$ the relative elongation is $\varepsilon_N=\varepsilon_{ij}N_iN_j$.
- **Shear strains.** $\gamma_{12}\approx2\varepsilon_{12}=\partial u_1/\partial x_2+\partial u_2/\partial x_1$. The closing of the right angle, called the **engineering shear strain** $\gamma_{12}$, is *twice* the tensor component.
- **Volume.** Expanding $J=\det(I+H)$, every product other than that of the diagonal contains at least two small factors, so $J\approx1+H_{11}+H_{22}+H_{33}$. The relative change of volume is the trace, $\Delta V/V=\varepsilon_{kk}=\nabla\cdot\vec u$, the [divergence](../../geometry/vector-and-tensor-calculus/divergence.md) of the displacement.

The part of $H$ that has been left out is antisymmetric, $\omega_{ij}=\tfrac12(\partial u_i/\partial x_j-\partial u_j/\partial x_i)$, and $H=\varepsilon+\omega$ exactly. If $\varepsilon=0$, then $\dd\vec u=\omega\,\dd\vec X$ has the form of a cross product $\vec\theta\times\dd\vec X$: a small rigid rotation by the angle $|\vec\theta|$. So the exact splitting of $F$ into the *product* of a rotation and a stretch turns, for small gradients, into a *sum*.

## Principal strains

Since $\varepsilon$ is a symmetric matrix, the [spectral theorem](../../algebra/linear-algebra/spectral-theorem.md) gives three perpendicular directions in which it is diagonal. Fibres along these **principal directions** stay perpendicular to one another to first order, and only change length. The eigenvalues are the **principal strains**, and the largest and the smallest of them are the extreme values of $\varepsilon_N$ over all directions.

In a plane, take $\vec N=(\cos\theta,\sin\theta)$. Then

$$
\varepsilon_N(\theta)=\varepsilon_{11}\cos^2\theta+\varepsilon_{22}\sin^2\theta+2\varepsilon_{12}\sin\theta\cos\theta
=\frac{\varepsilon_{11}+\varepsilon_{22}}2+\frac{\varepsilon_{11}-\varepsilon_{22}}2\cos2\theta+\varepsilon_{12}\sin2\theta .
$$

A sum of a cosine and a sine of the same angle is a single cosine whose amplitude is the root of the sum of the squares, so the extremes are

$$
\varepsilon_\pm=\frac{\varepsilon_{11}+\varepsilon_{22}}2\pm\sqrt{\left(\frac{\varepsilon_{11}-\varepsilon_{22}}2\right)^2+\varepsilon_{12}^2},
$$

with the larger one at the angle given by $2\theta_p=\operatorname{atan2}\left(\varepsilon_{12},\tfrac12(\varepsilon_{11}-\varepsilon_{22})\right)$.

## Worked example: three strain gauges

A strain gauge is a thin foil resistor glued to a surface. To a good approximation it responds only to the elongation along its own axis, so one gauge cannot reveal a shear. Three gauges at $0^\circ$, $45^\circ$ and $90^\circ$ (a *rosette*) are enough for the whole strain in the plane of the surface. Suppose they read

$$
\varepsilon_{0}=400\times10^{-6},\qquad \varepsilon_{45}=500\times10^{-6},\qquad \varepsilon_{90}=-100\times10^{-6}.
$$

The first and the last are $\varepsilon_{11}$ and $\varepsilon_{22}$. At $45^\circ$ the formula gives $\varepsilon_{45}=\tfrac12(\varepsilon_{11}+\varepsilon_{22})+\varepsilon_{12}$, so

$$
\varepsilon_{12}=500\times10^{-6}-150\times10^{-6}=350\times10^{-6}.
$$

The right angle between the axes has closed by $\gamma_{12}=700\times10^{-6}\unit{rad}$, about $0.04^\circ$. The principal strains are $150\times10^{-6}\pm\sqrt{250^2+350^2}\times10^{-6}$, that is $580\times10^{-6}$ and $-280\times10^{-6}$, with the largest elongation at $\theta_p=\tfrac12\operatorname{atan2}(350,250)=27.2^\circ$. None of the three gauges showed so large a value. If the rotation of the surface is no larger than these strains, the quadratic terms neglected are of order $10^{-7}$, less than a thousandth of the strains.

![Left: a unit square of material before (dotted) and after (solid) the plane strain of the example, with displacements enlarged 500 times. The sides change length by the normal strains and the right angle closes by twice the tensor shear strain. Right: elongation of a fibre against its direction. The dots are the three gauges; the extremes, at 27.2 and 117.2 degrees, are the principal strains](../../../figures/continuum-mechanics/continuum-kinematics/strain-components-and-directions.svg)

## Checks and limits of the linear version

**Uniaxial stretch.** If a bar is stretched by a factor $\lambda$, then $E_{11}=\tfrac12(\lambda^2-1)$ while $\varepsilon_{11}=\lambda-1$. For $\lambda=1.01$ they are $0.01005$ and $0.01000$, half a per cent apart. For a rubber band with $\lambda=1.5$ they are $0.625$ and $0.5$: the two are then different quantities, and one has to say which is meant.

**Rigid rotation.** Turn a body by an angle $\theta$ about $x_3$. Then $H_{11}=H_{22}=\cos\theta-1$ and $H_{12}=-H_{21}=-\sin\theta$. The exact strain vanishes, but $\varepsilon_{11}=\cos\theta-1\approx-\theta^2/2$. At $1^\circ$ this false strain is $-1.5\times10^{-4}$, comparable with the readings of the gauges above; at $10^\circ$ it is $-1.5\times10^{-2}$. Small strain alone is therefore not enough to use $\varepsilon$: **the rotations must be small too**. A long thin ruler bent into an arc has tiny strains and large rotations, and needs $E$ or a description that follows the rotation.

**Simple shear.** For $u_1=\gamma X_2$ with the other components zero, $\varepsilon_{12}=\gamma/2$ and $\varepsilon_{kk}=0$, while $E$ has the additional component $E_{22}=\gamma^2/2$, of second order as expected.

## Not every strain field is possible

Three displacement components determine six strain components, so the six cannot be chosen freely. In a plane, differentiate $\varepsilon_{11}=\partial_1u_1$ twice with respect to $x_2$, $\varepsilon_{22}=\partial_2u_2$ twice with respect to $x_1$, and add. The result is $\partial_1\partial_2(\partial_2u_1+\partial_1u_2)$, so

$$
\frac{\partial^2\varepsilon_{11}}{\partial x_2^2}+\frac{\partial^2\varepsilon_{22}}{\partial x_1^2}=2\,\frac{\partial^2\varepsilon_{12}}{\partial x_1\,\partial x_2} .
$$

This is a **compatibility condition**. A field such as $\varepsilon_{11}=ax_2^2$ with $\varepsilon_{22}=\varepsilon_{12}=0$ violates it: small pieces of material strained in that way would not fit together without gaps or overlaps.

## Common mistakes

- **Losing the factor 2 in shear.** $\gamma_{12}=2\varepsilon_{12}$. Only $\varepsilon_{12}$ rotates as a component of a [tensor](../../geometry/vector-and-tensor-calculus/cartesian-tensors.md); a matrix with $\gamma$ off the diagonal gives wrong principal strains.
- **Calling a shear an absolute fact.** The components depend on the axes. In principal axes the same state has no shear at all.
- **Reading displacement as strain.** A large displacement may carry no strain. Only gradients count, and only their symmetric part.
- **Assuming that strain means force.** A free isotropic body heated uniformly expands with $\varepsilon_{ij}=\alpha\,\Delta T\,\delta_{ij}$ (see [thermal expansion](../../thermodynamics/temperature-and-heat/thermal-expansion.md)) and no force is involved.

## Connections

Strain is pure geometry: nothing here depends on what the body is made of. It is built from the [deformation gradient](deformation-gradient.md) by removing the rotation. The *stress tensor* describes the internal forces in the same mathematical language, a symmetric tensor with principal directions. *Hooke's law* links the two for elastic solids, and nearly always uses the small-strain tensor of this page.
