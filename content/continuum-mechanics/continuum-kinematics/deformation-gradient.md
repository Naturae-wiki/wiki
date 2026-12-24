---
id: continuum-mechanics/continuum-kinematics/deformation-gradient
title: Deformation gradient
summary: The tensor mapping infinitesimal material line elements from the reference to the current configuration.
prerequisites: [continuum-mechanics/continuum-kinematics/lagrangian-and-eulerian-descriptions]
tags: [continuum-mechanics, kinematics, deformation, tensors, finite-strain]
aliases: [gradiente di deformazione, tensore gradiente di deformazione]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
references:
  - title: "Finite strain theory"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Finite_strain_theory"
    license: "CC-BY-SA-4.0"
    note: "Deformation gradient as gradient of the motion mapping line elements; positive determinant; Nanson's relation; polar decomposition into rotation and stretches; Cauchy–Green and Green–Lagrange tensors."
---

Look closely enough at any smooth deformation of a body, whether a rubber band being pulled, a steel beam bending or a blob of honey flowing, and it looks simple. A tiny cube of material around one point turns into a tiny parallelepiped: it is stretched in some directions, sheared, rotated and moved, but straight lines stay straight and parallel lines stay parallel. All of that local information fits into one $3\times3$ matrix, the **deformation gradient** $F$. It is to a deformation what the derivative is to a curve: the best linear approximation near a point.

The deformation gradient is the basic object of the kinematics of solids. It tells how lengths, angles, areas and volumes change, and the measures of strain used in elasticity are all built from it.

## Definition

As in the [Lagrangian description](lagrangian-and-eulerian-descriptions.md), label each material point by its position $\vec X$ in a reference configuration, and let the motion $\vec x=\vec\chi(\vec X,t)$ give its current position. The deformation gradient is the matrix of partial derivatives of the motion with respect to the labels:

$$
F_{iJ}(\vec X,t)=\frac{\partial \chi_i(\vec X,t)}{\partial X_J},\qquad i,J\in\{1,2,3\}.
$$

The convention of writing current-configuration indices in lower case and reference indices in upper case, as in [index notation](../../geometry/vector-and-tensor-calculus/index-notation.md), is a reminder that $F$ connects two different configurations. It is often called a two-point tensor for that reason. Since both $\vec x$ and $\vec X$ are lengths, $F$ is dimensionless.

Its meaning comes from a first-order Taylor expansion. Take two neighbouring material points with labels $\vec X$ and $\vec X+\dd\vec X$. Their current positions differ by

$$
\dd x_i=\chi_i(\vec X+\dd\vec X,t)-\chi_i(\vec X,t)=\sum_J\frac{\partial\chi_i}{\partial X_J}\,\dd X_J+O(|\dd\vec X|^2),
\qquad\text{so}\qquad \dd\vec x=F\,\dd\vec X .
$$

A short **material line element** $\dd\vec X$ is carried by the motion into $\dd\vec x$, and the map between them is linear, with matrix $F$. The neglected terms are second order, so the smaller the neighbourhood, the better the linear picture.

A related quantity is the **displacement** $\vec u(\vec X,t)=\vec x-\vec X$. Differentiating, $F=I+H$ with the displacement gradient $H_{iJ}=\partial u_i/\partial X_J$. No deformation means $F=I$; small deformations mean $H$ is small.

## What F tells about lengths, volumes and areas

**Lengths and angles.** A material segment of length $\dd S$ along the unit vector $\vec N$ becomes $\dd\vec x=F\vec N\,\dd S$, of length $\dd s$ with

$$
\left(\frac{\dd s}{\dd S}\right)^2=(F\vec N)\cdot(F\vec N)=\vec N\cdot C\,\vec N,\qquad C=F^{\mathsf T}F .
$$

The ratio $\lambda=\dd s/\dd S$ is the **stretch** in the direction $\vec N$. The symmetric matrix $C$, the right Cauchy–Green tensor, holds all the information about changes of length and, through dot products of two transformed segments, of angle. The Green–Lagrange strain $E=\tfrac12(C-I)$ vanishes exactly when no lengths change; it is the starting point of the *strain tensor*.

**Volumes.** Three line elements $\dd\vec X^{(1)},\dd\vec X^{(2)},\dd\vec X^{(3)}$ span a small parallelepiped of volume $\dd V=\det[\dd\vec X^{(1)}\,\dd\vec X^{(2)}\,\dd\vec X^{(3)}]$. Each is mapped by $F$, and the determinant of a product is the product of determinants, so

$$
\dd v=\det(F)\,\dd V=J\,\dd V,\qquad J=\det F .
$$

Matter cannot be squeezed to zero volume or turned inside out, so physical motions have $J>0$. An incompressible material has $J=1$ everywhere. Because mass is conserved in each material element, $\rho\,\dd v=\rho_0\,\dd V$, and therefore $\rho\,J=\rho_0$: the current density is the reference density divided by $J$.

**Areas.** Let a small material surface have area $\dd A$ and unit normal $\vec N$. For any third element $\dd\vec X$, the volume of the prism it spans with the surface is $\dd\vec X\cdot\vec N\,\dd A$ in the reference and $(F\dd\vec X)\cdot\vec n\,\dd a$ in the current configuration. Equating the second to $J$ times the first for every $\dd\vec X$ gives **Nanson's formula**

$$
\vec n\,\dd a=J\,F^{-\mathsf T}\vec N\,\dd A .
$$

Normals do not transform like line elements: they need the inverse transpose. This is what later converts forces per current area into forces per reference area.

## Rotation and stretch

A rigid motion $\vec x=Q(t)\vec X+\vec c(t)$, with $Q$ a rotation matrix, has $F=Q$. Then $C=Q^{\mathsf T}Q=I$ (see [orthogonal matrices](../../algebra/linear-algebra/hermitian-unitary-orthogonal-matrices.md)), no length changes, and $E=0$. So $F$ itself is not a measure of strain: a body that is merely turned has $F\ne I$.

The **polar decomposition** separates the two effects. Every $F$ with $J>0$ can be written uniquely as

$$
F=R\,U=V\,R ,
$$

with $R$ a rotation and $U$, $V$ symmetric and positive definite. The right stretch tensor $U=\sqrt{C}$ stretches the material along three perpendicular principal directions, and $R$ then rotates it; $V$ does the same stretching after the rotation. $U$ and $V$ share the same [eigenvalues](../../algebra/linear-algebra/eigenvalues-and-eigenvectors.md), the **principal stretches** $\lambda_1,\lambda_2,\lambda_3$, whose product is $J$.

If $F$ does not depend on $\vec X$, the deformation is **homogeneous**: $\vec x=F\vec X+\vec c$ holds exactly, not only for small segments, and straight lines and planes of material stay straight and plane.

## Worked example: simple shear

In **simple shear** the layers of material slide over each other: $x_1=X_1+\gamma X_2$, $x_2=X_2$, $x_3=X_3$, with the amount of shear $\gamma=0.5$. Then

$$
F=\begin{pmatrix}1&\gamma&0\\0&1&0\\0&0&1\end{pmatrix},\qquad
C=F^{\mathsf T}F=\begin{pmatrix}1&\gamma&0\\\gamma&1+\gamma^2&0\\0&0&1\end{pmatrix}=\begin{pmatrix}1&0.5&0\\0.5&1.25&0\\0&0&1\end{pmatrix}.
$$

- **Volume.** $J=1$: simple shear is isochoric, and the unit square becomes a parallelogram of area $1$.
- **Stretches.** Along $\vec N=\vec e_1$, $\lambda=\sqrt{C_{11}}=1$: horizontal fibres keep their length. Along $\vec e_2$, $\lambda=\sqrt{1.25}=1.118$. Along the diagonal $(1,1)/\sqrt2$, $\lambda^2=\tfrac12(1+2\gamma+1+\gamma^2)=1.625$, so $\lambda=1.275$; along $(1,-1)/\sqrt2$, $\lambda^2=0.625$ and $\lambda=0.791$.
- **Angles.** The images of $\vec e_1$ and $\vec e_2$, namely $(1,0)$ and $(0.5,1)$, meet at $63.43^\circ$: the right angle has decreased by $\arctan\gamma=26.57^\circ$.
- **Principal stretches.** The eigenvalues of $C$ give $\lambda=\sqrt{1+\gamma^2/4}\pm\gamma/2=1.281$ and $0.781$ (and $1$ along $\vec e_3$). Their product is $1=J$.
- **Rotation.** The polar decomposition gives a rotation $R$ by $\arctan(\gamma/2)=14.04^\circ$, clockwise for the axes of the figure. Simple shear is a pure stretch plus a rotation, not a pure stretch.
- **Strain.** $E=\tfrac12(C-I)$ has $E_{12}=0.25$ and $E_{22}=0.125$.

![Simple shear with gamma = 0.5 acting on a unit square of material. Left, the reference configuration with a grid and both diagonals; right, the current configuration, a parallelogram of the same area. The diagonal along (1, 1) is stretched by a factor 1.275 and the diagonal along (1, −1) is shortened by a factor 0.791](../../../figures/continuum-mechanics/continuum-kinematics/simple-shear-deformation-gradient.svg)

The figure shows the same unit square before and after. Every grid line stays straight because the deformation is homogeneous, the horizontal lines keep their length, and the two diagonals, which had the same length, end up stretched and shortened by the factors computed above.

## Worked example: a non-uniform deformation

Take the motion $x_1=X_1+0.1X_2^2$, $x_2=X_2(1+0.1X_1)$, $x_3=X_3$, in metres. Then

$$
F=\begin{pmatrix}1&0.2X_2&0\\0.1X_2&1+0.1X_1&0\\0&0&1\end{pmatrix},\qquad J=1+0.1X_1-0.02X_2^2 ,
$$

which changes from point to point. At $\vec X=(1,2,0)\unit{m}$, now at $\vec x=(1.4,2.2,0)\unit{m}$, it gives $F_{11}=1$, $F_{12}=0.4$, $F_{21}=0.2$, $F_{22}=1.1$ and $J=1.02$: the material there has expanded by $2\%$ in volume, and its density has dropped by the same factor. Unlike $C$, $F$ is not symmetric.

**Checking the linearization.** Move by $\dd\vec X=(0,h,0)$ from that point. The exact displacement is $\dd\vec x=(0.4h+0.1h^2,\ 1.1h,\ 0)$, and $F\dd\vec X=(0.4h,\ 1.1h,\ 0)$. The relative error is $0.85\%$ for $h=0.1\unit{m}$, $0.085\%$ for $h=0.01\unit{m}$ and $0.0085\%$ for $h=1\unit{mm}$: it falls in proportion to $h$, as a first-order Taylor expansion should.

**Finite versus small strain.** Here $C_{11}=1.04$, $C_{12}=0.62$, $C_{22}=1.37$, so $E_{11}=0.02$, $E_{12}=0.31$, $E_{22}=0.185$. The small-strain shortcut $\varepsilon=\tfrac12(H+H^{\mathsf T})$ would give $0$, $0.30$ and $0.10$. The two agree only when $H$ is small, because $E=\tfrac12(H+H^{\mathsf T}+H^{\mathsf T}H)$ and the last, quadratic term has been dropped.

## How F changes in time

Differentiate $F_{iJ}=\partial\chi_i/\partial X_J$ with respect to time at fixed $\vec X$. The velocity of the material point is $v_i(\vec\chi(\vec X,t),t)$, so by the chain rule

$$
\dot F_{iJ}=\frac{\partial v_i}{\partial X_J}=\sum_k\frac{\partial v_i}{\partial x_k}\frac{\partial x_k}{\partial X_J},\qquad \dot F=L\,F,\quad L_{ik}=\frac{\partial v_i}{\partial x_k}.
$$

The Eulerian velocity gradient $L$ therefore drives the evolution of the Lagrangian quantity $F$. Using $\frac{\dd}{\dd t}\det F=\det F\,\operatorname{tr}(\dot FF^{-1})$ gives $\dot J=J\operatorname{tr}L=J\,\nabla\cdot\vec v$: the [divergence](../../geometry/vector-and-tensor-calculus/divergence.md) of the velocity is the rate of relative volume change. For the stagnation-point flow $\vec v=(kx,-ky)$ of the prerequisite page, $L=\operatorname{diag}(k,-k)$ and $F=\operatorname{diag}(e^{kt},e^{-kt})$ satisfies $\dot F=LF$, with $J=1$ and $\nabla\cdot\vec v=0$, as it should.

## Checks and common mistakes

Three quick checks catch most errors. A rigid rotation must give $C=I$ and $E=0$. A small shear $\gamma\ll1$ must give $E_{12}\approx\gamma/2$, half the engineering shear angle, which the formula $E_{12}=\gamma/2$ above satisfies exactly. And $J$ must be positive and equal to the product of the principal stretches.

- **Treating $F$ as a strain.** $F$ contains rotation. Strain measures are built from $C=F^{\mathsf T}F$ or from $U$, which remove it.
- **Transposing the indices.** $F_{iJ}=\partial x_i/\partial X_J$, row index current and column index reference. The matrix $\partial X_I/\partial x_j$ is $F^{-1}$, the gradient of the inverse motion.
- **Expecting symmetry.** $F$ is generally not symmetric; $C$, $U$ and $V$ are.
- **Mapping normals with $F$.** Line elements go with $F$, normals with $F^{-\mathsf T}$, as Nanson's formula shows. In simple shear the unit face $X_1=\text{const}$, with normal $\vec e_1$, becomes $\vec n\,\dd a=JF^{-\mathsf T}\vec e_1=(1,-0.5,0)$: a tilted face of area $1.118$. Applying $F$ to the normal would give $(1,0,0)$ and miss both the tilt and the change of area.
- **Using $\det F\ne0$ instead of $\det F>0$.** A negative $J$ would mean the material has been turned inside out.

## Connections

The deformation gradient sits between the description of motion and the theory of strain. It is built from the motion $\vec\chi$ of the [Lagrangian and Eulerian descriptions](lagrangian-and-eulerian-descriptions.md), and it is a second-order tensor in the sense of [Cartesian tensors](../../geometry/vector-and-tensor-calculus/cartesian-tensors.md), connecting two configurations. The *strain tensor* takes $C$ and $E=\tfrac12(C-I)$ as its starting point and reduces, for small displacement gradients, to the familiar infinitesimal strain $\tfrac12(H+H^{\mathsf T})$. The relation $\rho J=\rho_0$ is the Lagrangian form of mass conservation, and Nanson's formula is the key step in defining stresses with respect to the reference configuration, as hyperelastic models of rubber and soft tissue do.
