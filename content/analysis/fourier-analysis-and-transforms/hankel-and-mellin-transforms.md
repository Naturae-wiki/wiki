---
id: analysis/fourier-analysis-and-transforms/hankel-and-mellin-transforms
title: Hankel and Mellin transforms
summary: Integral transforms adapted to radial symmetry and to scale invariance.
prerequisites: [analysis/fourier-analysis-and-transforms/fourier-transform]
tags: [hankel, mellin, integral-transform]
aliases: [trasformate di Hankel e di Mellin, trasformata di Hankel, trasformata di Mellin]
references:
  - title: "Hankel transform"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Hankel_transform"
    license: "CC-BY-SA-4.0"
    note: "Hankel part only: definition, relation to the two-dimensional Fourier transform, effect on the Laplacian."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

The [Fourier transform](fourier-transform.md) is the natural tool when nothing changes if you shift the origin. Other problems have other symmetries. A circular aperture looks the same from every direction in its plane, and a power law looks the same at every magnification. The **Hankel transform** is the Fourier transform adapted to the first case, *rotations about a point*, and the **Mellin transform** is the Fourier transform adapted to the second, *changes of scale*. In both cases the idea is the same: expand the function in shapes that the symmetry leaves alone, and the operations tied to that symmetry become simple multiplications.

## The Hankel transform

For a function $f(r)$ of a distance $r\ge0$, the Hankel transform of order $\nu\ge-\frac12$ and its inverse are

$$
F_\nu(k)=\int_0^\infty f(r)\,J_\nu(kr)\,r\,\dd r,\qquad f(r)=\int_0^\infty F_\nu(k)\,J_\nu(kr)\,k\,\dd k,
$$

where $J_\nu$ is the [Bessel function](../../differential-equations/special-functions/bessel-functions.md) of the first kind and $k\ge0$ is a radial wavenumber in $\mathrm{m^{-1}}$. The units of $F_\nu$ are those of $f$ times $\mathrm{m^2}$. The two formulas have the same form: the transform is its own inverse.

It comes from the Fourier transform in two dimensions. Let $f$ depend only on $r=|\vec r|$ and use polar coordinates, with $\varphi$ the angle between $\vec k$ and $\vec r$:

$$
\hat f(\vec k)=\int f(r)\,e^{-\mathrm{i}\vec k\cdot\vec r}\,\dd^2r=\int_0^\infty f(r)\left[\int_0^{2\pi}e^{-\mathrm{i}kr\cos\varphi}\,\dd\varphi\right]r\,\dd r .
$$

The bracket is an integral representation of a Bessel function, equal to $2\pi J_0(kr)$. So $\hat f(\vec k)=2\pi F_0(k)$. Plane waves from all directions, added up evenly, make a circular ripple $J_0(kr)$, and the Hankel transform is the expansion in such ripples. A function proportional to $e^{\mathrm{i}m\varphi}$, with $m$ an integer, leads in the same way to order $m$.

## How it simplifies the Laplacian

For a function of $r$ alone, the Laplacian in the plane is $\nabla^2f=\frac1r\frac{\dd}{\dd r}\left(r\frac{\dd f}{\dd r}\right)$. Take its transform of order zero and integrate by parts twice, for an $f$ that is smooth at the origin and decays fast enough for the boundary terms to vanish:

$$
\int_0^\infty\frac{\dd}{\dd r}\!\left(r\frac{\dd f}{\dd r}\right)J_0(kr)\,\dd r=-\int_0^\infty r\,\frac{\dd f}{\dd r}\,\frac{\dd J_0(kr)}{\dd r}\,\dd r=\int_0^\infty f\,\frac{\dd}{\dd r}\!\left(r\frac{\dd J_0(kr)}{\dd r}\right)\dd r .
$$

Bessel's equation of order zero says that $\frac{\dd}{\dd r}\left(r\frac{\dd}{\dd r}J_0(kr)\right)=-k^2r\,J_0(kr)$. Hence the transform of $\nabla^2f$ is $-k^2F_0(k)$. A differential operator has become a multiplication, just as $\dd^2/\dd x^2$ becomes $-k^2$ under the Fourier transform. The heat equation $\partial_tu=D\nabla^2u$, with $D$ the diffusivity, therefore gives $F_0(k,t)=F_0(k,0)\,e^{-Dk^2t}$ at once.

A Gaussian shows this at work. The transform of $e^{-r^2/(2\sigma^2)}$ is $\sigma^2e^{-\sigma^2k^2/2}$, again a Gaussian; at $k=0$ it equals $\sigma^2$, the value of $\int_0^\infty e^{-r^2/(2\sigma^2)}\,r\,\dd r$. Multiplying by $e^{-Dk^2t}$ only replaces $\sigma^2$ in the exponent by $\sigma^2+2Dt$. A round warm spot therefore stays Gaussian while it spreads, and its squared width grows in proportion to time. The prefactor $\sigma^2$ stays fixed, so the temperature at the centre falls by the factor $\sigma^2/(\sigma^2+2Dt)$ and the total heat is conserved.

## Worked example: light through a circular hole

Far from an aperture, the diffracted amplitude is the two-dimensional Fourier transform of the aperture. For a uniform hole of radius $R$, $f=1$ for $r<R$ and zero outside. The identity $\frac{\dd}{\dd x}\left[xJ_1(x)\right]=xJ_0(x)$ gives

$$
F_0(k)=\int_0^RJ_0(kr)\,r\,\dd r=\frac{1}{k^2}\int_0^{kR}x\,J_0(x)\,\dd x=\frac{R\,J_1(kR)}{k}.
$$

As $k\to0$, $J_1(x)\approx x/2$ and $F_0\to R^2/2$, which is $\int_0^Rr\,\dd r$ as it must be. The left panel of the figure shows the result. It first vanishes at $kR=3.832$.

Light of wavelength $\lambda$ leaving at angle $\theta$ has transverse wavenumber $k=2\pi\sin\theta/\lambda$. With diameter $D=2R$, the first dark ring is at

$$
\sin\theta=\frac{3.832}{\pi}\,\frac{\lambda}{D}=1.22\,\frac{\lambda}{D}.
$$

For a telescope with $D=100\unit{mm}$ and $\lambda=550\unit{nm}$ this is $\theta=6.71\times10^{-6}\unit{rad}$, or $1.38$ arcseconds. Two stars much closer than this merge into one spot. A wider telescope narrows the pattern, the usual inverse relation between a function and its transform.

![Left: the order-zero Hankel transform of a uniform disk of radius $R$, divided by its value at zero; it starts at 1, first vanishes at $kR = 3.83$ and then oscillates with small amplitude. Right: $e^{-x}$ (solid) and $e^{-4x}$ (dashed) against $\ln x$; the two curves have the same shape, displaced by $\ln 4$, so a change of scale has become a shift.](../../../figures/analysis/fourier-analysis-and-transforms/hankel-disk-and-mellin-dilation.svg)

## The Mellin transform

For $f(x)$ defined on $x>0$, the Mellin transform and its inverse are

$$
\tilde f(s)=\int_0^\infty x^{s-1}f(x)\,\dd x,\qquad f(x)=\frac{1}{2\pi\mathrm{i}}\int_{c-\mathrm{i}\infty}^{c+\mathrm{i}\infty}\tilde f(s)\,x^{-s}\,\dd s ,
$$

with $s$ complex and dimensionless. If $f$ behaves as $x^{-a}$ near zero and as $x^{-b}$ at infinity, the integral converges in the **strip** $a<\mathrm{Re}\,s<b$, and $c$ must lie inside it.

Substitute $x=e^u$, so that $\dd x/x=\dd u$:

$$
\tilde f(s)=\int_{-\infty}^\infty f(e^u)\,e^{su}\,\dd u .
$$

On a vertical line $s=c+\mathrm{i}\omega$ this is a Fourier transform in the variable $u=\ln x$. A dilation $x\to ax$ shifts $\ln x$ by $\ln a$, as the right panel of the figure shows, and a Fourier transform turns shifts into factors. Directly, with $y=ax$ and $a>0$,

$$
\int_0^\infty x^{s-1}f(ax)\,\dd x=a^{-s}\,\tilde f(s).
$$

In the same way $x\,\dd/\dd x$, the operator that generates changes of scale, becomes algebraic. Integrating by parts inside the strip, $\int_0^\infty x^{s}f'(x)\,\dd x=-s\,\tilde f(s)$.

## Worked example: an integral from thermal radiation

For $f(x)=e^{-x}$ the definition gives the [gamma function](../../differential-equations/special-functions/gamma-and-beta-functions.md), $\tilde f(s)=\Gamma(s)$ for $\mathrm{Re}\,s>0$. The scaling rule then gives $a^{-s}\Gamma(s)$ for $e^{-ax}$. With $a=2$ and $s=3$ that is $2/8=0.25$, the value of $\int_0^\infty x^2e^{-2x}\dd x$.

Use this on a harder function. For $x>0$, the geometric series gives $\frac{1}{e^x-1}=\sum_{n=1}^\infty e^{-nx}$, and transforming term by term, for $\mathrm{Re}\,s>1$,

$$
\int_0^\infty\frac{x^{s-1}}{e^x-1}\,\dd x=\Gamma(s)\sum_{n=1}^\infty\frac{1}{n^s}=\Gamma(s)\,\zeta(s),
$$

where $\zeta$ is the Riemann zeta function. At $s=4$ this is $6\times\pi^4/90=\pi^4/15=6.494$, the number that sets the total energy radiated by a black body.

**Poles and small $x$.** $\Gamma(s)$ has poles at $s=-n$ with residues $(-1)^n/n!$. Closing the inverse integral to the left collects the terms $\frac{(-1)^n}{n!}x^n$, which is the Taylor series of $e^{-x}$. In general the poles to the left of the strip list the powers in the behaviour of $f$ near $x=0$, and those to the right list the powers at large $x$. This makes the transform a standard source of asymptotic expansions.

## Common mistakes and limits

- **Dropping the weight $r$.** The Hankel integral uses $r\,\dd r$, the area element of the plane, not $\dd r$.
- **Mixing conventions.** Some books put $\sqrt{kr}$ in place of $r$, or absorb the $2\pi$ of $\hat f=2\pi F_0$. Check before using a table.
- **Using order zero for everything.** The rule $\nabla^2\to-k^2$ with $J_0$ needs a function without angular dependence. For $e^{\mathrm{i}m\varphi}$ the order must be $m$.
- **Ignoring the strip.** The same formula $\tilde f(s)$ can belong to different functions in different strips.
- **Transforming a pure power.** $x^{-a}$ alone has an empty strip and no Mellin transform in the ordinary sense.

## Connections

Both transforms build on the [Fourier transform](fourier-transform.md). The Hankel transform serves [separation of variables](../../differential-equations/partial-differential-equations/separation-of-variables.md) in cylindrical coordinates and problems with the [Laplace and Poisson equations](../../differential-equations/partial-differential-equations/laplace-and-poisson-equations.md), such as the potential of a charged disk. The Mellin transform is close to the two-sided form of the [Laplace transform](laplace-transform.md), with $t=-\ln x$. It leads to [asymptotic expansions](../variational-and-asymptotic-methods/asymptotic-expansions.md) and describes products of independent random variables, as [convolution](convolution.md) describes their sums.
