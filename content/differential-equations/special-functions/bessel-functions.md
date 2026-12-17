---
id: differential-equations/special-functions/bessel-functions
title: Bessel functions
summary: Solutions of Bessel's equation, arising in cylindrical and spherical wave problems.
prerequisites: [differential-equations/ordinary-differential-equations/frobenius-method, differential-equations/special-functions/gamma-and-beta-functions]
tags: [bessel, cylindrical-waves, special-functions]
aliases: [funzioni di Bessel]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Bessel functions are the radial solutions of the Laplace and Helmholtz equations in cylindrical coordinates. They describe the vibrations of a circular drum, waves in a cylindrical waveguide, diffraction by a circular aperture and heat flow in a rod.

## Bessel's equation and series

Separating $\nabla^2u+k^2u=0$ in cylindrical coordinates $(\rho,\varphi,z)$ gives, for the radial factor $R(\rho)$ with $x=k\rho$,

$$
x^2y''+x\,y'+(x^2-\nu^2)\,y=0,
$$

where $\nu\ge0$ is the order (an integer when the problem is periodic in the angle $\varphi$). The [Frobenius method](../ordinary-differential-equations/frobenius-method.md) at the regular singular point $x=0$ gives the solution regular there, the Bessel function of the first kind,

$$
J_\nu(x)=\sum_{k=0}^\infty\frac{(-1)^k}{k!\,\Gamma(k+\nu+1)}\left(\frac x2\right)^{2k+\nu}.
$$

The [gamma function](gamma-and-beta-functions.md) makes the formula valid for non-integer $\nu$. For non-integer $\nu$ the second solution is $J_{-\nu}$; in general one uses the Neumann function $Y_\nu$, which diverges at $x=0$ (logarithmically for $\nu=0$). For integer $n$, $J_{-n}=(-1)^nJ_n$.

## Properties

Useful relations are the recurrences $J_{\nu-1}+J_{\nu+1}=\frac{2\nu}{x}J_\nu$ and $J_{\nu-1}-J_{\nu+1}=2J_\nu'$, and $\frac{\dd}{\dd x}[x^\nu J_\nu]=x^\nu J_{\nu-1}$. For large $x$,

$$
J_\nu(x)\simeq\sqrt{\frac{2}{\pi x}}\cos\!\left(x-\frac{\nu\pi}{2}-\frac\pi4\right),
$$

so $J_\nu$ oscillates like a damped cosine, with amplitude falling as $x^{-1/2}$ (energy conservation in two dimensions). Its zeros $j_{\nu,s}$ ($s=1,2,\dots$) satisfy the orthogonality relation $\int_0^a J_\nu(j_{\nu,s}\rho/a)J_\nu(j_{\nu,s'}\rho/a)\,\rho\,\dd\rho=0$ for $s\neq s'$, with weight $\rho$. For half-integer order Bessel functions are elementary: $J_{1/2}(x)=\sqrt{2/(\pi x)}\sin x$, and the spherical Bessel functions $j_\ell(x)=\sqrt{\pi/(2x)}J_{\ell+1/2}(x)$ give, e.g., $j_0=\sin x/x$. Modified Bessel functions $I_\nu$, $K_\nu$ solve the equation with $x^2\to-x^2$ and describe decay instead of oscillation.

## Worked examples

**Series value.** For $\nu=0$ and $x=1$:
$$
J_0(1)=1-\frac14+\frac1{64}-\frac1{2304}+\dots=1-0.25+0.015625-0.000434+0.000007\approx0.7652 .
$$
The first zeros of $J_0$ are $j_{0,1}\approx2.4048$ and $j_{0,2}\approx5.5201$, spaced by $3.1153$, close to the asymptotic spacing $\pi$.

**Circular drum.** A membrane of radius $a$ fixed at the rim has normal modes $u=J_m(j_{m,s}\rho/a)\cos(m\varphi)\cos(\omega t)$ with frequencies $\omega_{ms}=j_{m,s}\,c/a$, where $c$ is the wave speed. For $a=0.20\unit{m}$ and $c=100\unit{m/s}$, the lowest mode ($m=0$, $s=1$) has $\omega=2.4048\times100/0.20=1202\unit{rad/s}$, i.e. $f=\omega/2\pi\approx191\unit{Hz}$. Since $j_{0,2}/j_{0,1}\approx2.30$, the second axisymmetric mode is not an octave or harmonic overtone, unlike the string, which makes a drum sound less pitched.

## Use in physics

Besides drums, Bessel functions describe the Fraunhofer diffraction of a circular aperture (the Airy pattern $[2J_1(x)/x]^2$), modes of optical fibres and cylindrical cavities, the temperature distribution in a cylinder and the radial part of free-particle states in two dimensions. They are linked to Fourier analysis by the [Hankel transform](../../analysis/fourier-analysis-and-transforms/hankel-and-mellin-transforms.md). In the limit $x\to0$, $J_\nu(x)\simeq(x/2)^\nu/\Gamma(\nu+1)$.
