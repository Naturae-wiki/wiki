---
id: differential-equations/greens-functions/method-of-images
title: "Method of images"
summary: "Satisfying boundary conditions by adding fictitious sources outside the domain."
prerequisites: [differential-equations/partial-differential-equations/laplace-and-poisson-equations, differential-equations/greens-functions/greens-functions-for-boundary-value-problems]
tags: [green-functions, electrostatics, boundary-conditions]
aliases: [metodo delle immagini, metodo delle cariche immagine]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

The method of images solves a Poisson problem in a region with a boundary by replacing the boundary with fictitious sources placed outside the region. If the image sources make the potential satisfy the boundary condition, uniqueness of the solution of the Poisson equation guarantees that inside the region the result is the true one.

## Idea

Inside a region $V$, the potential $\phi$ obeys $\nabla^2\phi=-\rho/\varepsilon_0$ with $\rho$ the real charge density, and $\phi$ must take prescribed values (or normal derivatives) on the boundary $\partial V$. The free-space solution of a point charge $q$ at $\vec r_0$ is $q/(4\pi\varepsilon_0|\vec r-\vec r_0|)$. Adding point charges located outside $V$ does not change $\nabla^2\phi$ inside $V$, because those charges contribute nothing to the equation there. If their positions and values are chosen so that the boundary condition holds, the problem is solved. In terms of [Green's functions](greens-functions-for-boundary-value-problems.md), $G=G_0+G_\text{image}$, with $G_0=1/(4\pi|\vec r-\vec r'|)$ the free-space part and $G_\text{image}$ a homogeneous solution inside $V$ that cancels $G_0$ on the boundary.

## Grounded conducting plane

Place a charge $q$ at height $d$ above the grounded plane $z=0$, with the conductor at $z\le 0$. The image is a charge $-q$ at $z=-d$. For $z>0$,

$$
\phi(x,y,z)=\frac{q}{4\pi\varepsilon_0}\left[\frac{1}{\sqrt{x^2+y^2+(z-d)^2}}-\frac{1}{\sqrt{x^2+y^2+(z+d)^2}}\right].
$$

At $z=0$ the two terms are equal, so $\phi=0$ on the plane. The induced surface charge density is $\sigma=-\varepsilon_0\,\partial\phi/\partial z|_{z=0}=-qd/\big[2\pi(s^2+d^2)^{3/2}\big]$ with $s^2=x^2+y^2$; its integral over the plane is $-q$, which equals the image charge. The images only describe the field in $z>0$; the real field in the conductor is zero.

**Numerical example.** A charge $q=1\unit{nC}$ is $d=2\unit{cm}$ above the plane. The force on it is that of the image charge at distance $2d=4\unit{cm}$:

$$
F=\frac{q^2}{4\pi\varepsilon_0(2d)^2}=\frac{8.99\times10^{9}\cdot(10^{-9})^2}{(0.04)^2}\unit{N}\approx5.6\times10^{-6}\unit{N},
$$

directed towards the plane. The energy of the system is $-q^2/(16\pi\varepsilon_0 d)$, half of the pair energy $-q^2/(8\pi\varepsilon_0 d)$ of the real charge and its image, because the field exists only in $z>0$.

## Other geometries and limits

A grounded conducting sphere of radius $R$ with a charge $q$ at distance $a>R$ from its centre has a single image of charge $-qR/a$ at distance $R^2/a$ from the centre. For $a\to\infty$ the image charge tends to zero, as it should; for $a\to R$ it tends to $-q$ and sits at the same point. Two conducting planes at a right angle need three images (with signs $-,+,-$). Dielectric interfaces also work, with images of charges $\pm(\varepsilon_1-\varepsilon_2)/(\varepsilon_1+\varepsilon_2)\,q$. The same method applies to heat flow with an insulated or fixed-temperature wall, to potential flow past a wall, and to waves reflecting at a boundary.
