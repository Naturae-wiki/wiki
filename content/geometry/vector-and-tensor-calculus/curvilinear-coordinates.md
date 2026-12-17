---
id: geometry/vector-and-tensor-calculus/curvilinear-coordinates
title: Curvilinear coordinates
summary: Coordinate systems such as cylindrical and spherical, with scale factors and local orthogonal basis vectors.
prerequisites: [geometry/vector-and-tensor-calculus/laplacian]
tags: [vector-calculus, coordinates, scale-factors]
aliases: [coordinate curvilinee]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

When a problem has cylindrical or spherical symmetry, Cartesian coordinates make the equations needlessly complicated. Orthogonal curvilinear coordinates $(q_1,q_2,q_3)$ adapt the description to the symmetry while keeping a local set of perpendicular unit vectors.

## Scale factors and basis vectors

Write the position as $\vec r(q_1,q_2,q_3)$. The scale factors are $h_i=\left|\partial\vec r/\partial q_i\right|$ and the unit vectors are $\vers e_i=h_i^{-1}\,\partial\vec r/\partial q_i$. For orthogonal systems the line element, volume element and gradient are

$$
\dd\vec r=\sum_i h_i\,\dd q_i\,\vers e_i,\qquad \dd V=h_1h_2h_3\,\dd q_1\dd q_2\dd q_3,\qquad \nabla f=\sum_i\frac{1}{h_i}\frac{\partial f}{\partial q_i}\vers e_i
$$

The basis vectors $\vers e_i$ change from point to point, which is why the vector operators look different from the Cartesian ones.

## Divergence and Laplacian

For a field $\vec A=\sum_iA_i\vers e_i$,

$$
\nabla\cdot\vec A=\frac{1}{h_1h_2h_3}\sum_{\text{cyc}}\frac{\partial}{\partial q_1}\big(h_2h_3A_1\big),\qquad
\nabla^2f=\frac{1}{h_1h_2h_3}\sum_{\text{cyc}}\frac{\partial}{\partial q_1}\left(\frac{h_2h_3}{h_1}\frac{\partial f}{\partial q_1}\right)
$$

where "cyc" means cyclic permutations of $(1,2,3)$.

## The two standard systems

**Cylindrical** $(\rho,\varphi,z)$: $x=\rho\cos\varphi$, $y=\rho\sin\varphi$. The scale factors are $h_\rho=1$, $h_\varphi=\rho$, $h_z=1$, so $\dd V=\rho\,\dd\rho\,\dd\varphi\,\dd z$ and
$$
\nabla^2f=\frac1\rho\frac{\partial}{\partial\rho}\!\left(\rho\frac{\partial f}{\partial\rho}\right)+\frac1{\rho^2}\frac{\partial^2f}{\partial\varphi^2}+\frac{\partial^2f}{\partial z^2}
$$

**Spherical** $(r,\theta,\varphi)$ with polar angle $\theta$: $x=r\sin\theta\cos\varphi$, $y=r\sin\theta\sin\varphi$, $z=r\cos\theta$. The scale factors are $h_r=1$, $h_\theta=r$, $h_\varphi=r\sin\theta$, so $\dd V=r^2\sin\theta\,\dd r\,\dd\theta\,\dd\varphi$ and
$$
\nabla^2f=\frac1{r^2}\frac{\partial}{\partial r}\!\left(r^2\frac{\partial f}{\partial r}\right)+\frac1{r^2\sin\theta}\frac{\partial}{\partial\theta}\!\left(\sin\theta\frac{\partial f}{\partial\theta}\right)+\frac1{r^2\sin^2\theta}\frac{\partial^2f}{\partial\varphi^2}
$$

**Example.** Take $f=r^2$ in spherical coordinates. Then $\nabla^2f=\frac1{r^2}\frac{\partial}{\partial r}(r^2\cdot2r)=\frac{6r^2}{r^2}=6$, matching the Cartesian result for $x^2+y^2+z^2$. For $f=1/r$, $r^2\,\partial_rf=-1$, a constant, so $\nabla^2f=0$ for $r\neq0$.

**Volume check.** A sphere of radius $R=1\unit{m}$ has volume $\int_0^R\!\int_0^\pi\!\int_0^{2\pi}r^2\sin\theta\,\dd\varphi\,\dd\theta\,\dd r=2\pi\cdot2\cdot\frac{R^3}3=\frac{4\pi}{3}\unit{m^3}\approx4.19\unit{m^3}$.

**Dimensional check.** Each term of $\nabla^2f$ has dimension $[f][L]^{-2}$: for angular terms the angles are dimensionless and the factor $1/r^2$ supplies the length scale.
