---
id: differential-equations/special-functions/spherical-harmonics
title: Spherical harmonics
summary: Angular eigenfunctions of the Laplacian on the sphere, labeled by degree and order.
prerequisites: [differential-equations/special-functions/legendre-polynomials, differential-equations/partial-differential-equations/separation-of-variables]
tags: [spherical-harmonics, angular-momentum, sphere]
aliases: [armoniche sferiche]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

The spherical harmonics $Y_\ell^m(\theta,\varphi)$ are functions on the unit sphere that serve as a Fourier basis for the angular variables. They are the eigenfunctions of the angular part of the Laplacian and, in quantum mechanics, of the angular momentum operators $\hat L^2$ and $\hat L_z$.

## Definition

Separating Laplace's or Helmholtz's equation in spherical coordinates $(r,\theta,\varphi)$ by [separation of variables](../partial-differential-equations/separation-of-variables.md) leaves the angular equation

$$
\left[\frac{1}{\sin\theta}\frac{\partial}{\partial\theta}\left(\sin\theta\,\frac{\partial}{\partial\theta}\right)+\frac{1}{\sin^2\theta}\frac{\partial^2}{\partial\varphi^2}\right]Y=-\ell(\ell+1)\,Y ,
$$

whose regular solutions exist for integer $\ell=0,1,2,\dots$ and $m=-\ell,\dots,\ell$:

$$
Y_\ell^m(\theta,\varphi)=\sqrt{\frac{2\ell+1}{4\pi}\frac{(\ell-m)!}{(\ell+m)!}}\;P_\ell^m(\cos\theta)\,e^{\mathrm{i}m\varphi},
$$

where $P_\ell^m$ is the associated [Legendre function](legendre-polynomials.md) (it reduces to $P_\ell$ when $m=0$). Sign conventions (the Condon–Shortley phase $(-1)^m$) vary between books. The first few are

$$
Y_0^0=\frac{1}{\sqrt{4\pi}},\quad Y_1^0=\sqrt{\frac{3}{4\pi}}\cos\theta,\quad Y_1^{\pm1}=\mp\sqrt{\frac{3}{8\pi}}\sin\theta\,e^{\pm\mathrm{i}\varphi}.
$$

## Orthonormality and completeness

With $\dd\Omega=\sin\theta\,\dd\theta\,\dd\varphi$,

$$
\int Y_\ell^{m*}\,Y_{\ell'}^{m'}\,\dd\Omega=\delta_{\ell\ell'}\delta_{mm'},\qquad \sum_{\ell=0}^\infty\sum_{m=-\ell}^{\ell}Y_\ell^m(\Omega)\,Y_\ell^{m*}(\Omega')=\delta(\Omega-\Omega').
$$

Therefore every square-integrable function on the sphere expands as $f(\theta,\varphi)=\sum f_{\ell m}Y_\ell^m$. The addition theorem states $\sum_mY_\ell^m(\Omega)Y_\ell^{m*}(\Omega')=\frac{2\ell+1}{4\pi}P_\ell(\cos\gamma)$, with $\gamma$ the angle between the two directions. Parity: $Y_\ell^m(\pi-\theta,\varphi+\pi)=(-1)^\ell Y_\ell^m(\theta,\varphi)$.

## Worked example

Check the addition theorem for $\ell=1$ at $\Omega=\Omega'$ (so $\gamma=0$):

$$
\sum_{m}|Y_1^m|^2=\frac{3}{4\pi}\cos^2\theta+2\cdot\frac{3}{8\pi}\sin^2\theta=\frac{3}{4\pi}\approx0.2387,
$$

which equals $\frac{2\ell+1}{4\pi}P_1(1)=\frac3{4\pi}$ and is independent of direction, as it must be by rotational symmetry. There are $2\ell+1$ functions of each degree, so $\ell=3$ gives $7$. The total number of independent harmonics up to degree $\ell_\text{max}$ is $(\ell_\text{max}+1)^2$; for $\ell_\text{max}=2$ it is $9$.

## Use in physics

In quantum mechanics $\hat L^2Y_\ell^m=\hbar^2\ell(\ell+1)Y_\ell^m$ and $\hat L_zY_\ell^m=\hbar mY_\ell^m$, so $Y_\ell^m$ are the angular parts of the hydrogen orbitals ($\ell=0,1,2,3$ are s, p, d, f) and the $2\ell+1$ degeneracy of a central potential follows. In electrostatics the potential outside a charge distribution is $\sum_{\ell m}\frac{4\pi}{2\ell+1}\frac{q_{\ell m}}{r^{\ell+1}}Y_\ell^m$ with multipole moments $q_{\ell m}$. In cosmology the temperature fluctuations of the microwave background are expanded in $Y_\ell^m$, with degree $\ell$ corresponding to an angular scale of roughly $180^\circ/\ell$. In the limit of $\ell\to\infty$ locally the harmonics resemble plane waves with wavelength $2\pi/\ell$ radians.
