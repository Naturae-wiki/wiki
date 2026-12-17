---
id: differential-equations/special-functions/airy-functions
title: Airy functions
summary: Solutions of the equation y'' = x y, describing behavior near a turning point.
prerequisites: [differential-equations/ordinary-differential-equations/second-order-linear-odes]
tags: [airy, turning-point, wkb]
aliases: [funzioni di Airy]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Airy functions solve the simplest linear second-order equation whose coefficient changes sign, $y''=xy$: oscillatory on one side and exponentially growing or decaying on the other. They are the universal local description of any wave near a turning point or caustic, including a quantum particle in a uniform field and light near a rainbow.

## The equation and its solutions

The Airy equation

$$
y''(x)=x\,y(x)
$$

has two independent real solutions, $\mathrm{Ai}(x)$, which decays for $x\to+\infty$, and $\mathrm{Bi}(x)$, which grows. An integral representation is $\mathrm{Ai}(x)=\frac1\pi\int_0^\infty\cos\!\left(\tfrac13t^3+xt\right)\dd t$. Their values at the origin are

$$
\mathrm{Ai}(0)=\frac{1}{3^{2/3}\,\Gamma(2/3)}\approx0.3550,\qquad \mathrm{Ai}'(0)=-\frac{1}{3^{1/3}\,\Gamma(1/3)}\approx-0.2588 ,
$$

with the [gamma function](gamma-and-beta-functions.md). The second-order linear ODE has two free initial constants; Ai is the combination that decays on the right. Ai is also expressible via [Bessel functions](bessel-functions.md) of order $\pm1/3$.

## Asymptotic behaviour

With $\zeta=\tfrac23|x|^{3/2}$,

$$
\mathrm{Ai}(x)\simeq\frac{e^{-\zeta}}{2\sqrt\pi\,x^{1/4}}\quad(x\to+\infty),\qquad \mathrm{Ai}(-x)\simeq\frac{\sin\left(\zeta+\pi/4\right)}{\sqrt\pi\,x^{1/4}}\quad(x\to+\infty).
$$

To the right of the origin it decays faster than any exponential in $x$; to the left it oscillates with local wavenumber $\sqrt{|x|}$ and slowly decreasing amplitude. The zeros are all negative: $a_1\approx-2.338$, $a_2\approx-4.088$, $a_3\approx-5.521$. The WKB approximation fails at the turning point $x=0$ and has to be joined to the Airy function through the matching of these two forms, giving the connection formulas.

## Worked examples

**Value at the origin.** $3^{2/3}=2.0801$ and $\Gamma(2/3)=1.3541$, so $\mathrm{Ai}(0)=1/(2.0801\times1.3541)=0.3550$.

**Quantum particle in a linear potential.** For $V(x)=Fx$ the Schrödinger equation $-\frac{\hbar^2}{2m}\psi''+Fx\psi=E\psi$ becomes the Airy equation in the variable $s=(x-E/F)/\ell$, with the length

$$
\ell=\left(\frac{\hbar^2}{2mF}\right)^{1/3},\qquad \psi(x)=\mathrm{Ai}\!\left(\frac{x-E/F}{\ell}\right).
$$

Dimensionally $\hbar^2/(mF)$ has $\mathrm{J^2s^2/(kg\,N)}=\mathrm m^3$, so $\ell$ is a length. Take a neutron ($m=1.675\times10^{-27}\unit{kg}$) bouncing above a mirror at $x=0$ in gravity, $F=mg$. Then $\ell=\left(\hbar^2/(2m^2g)\right)^{1/3}=5.87\unit{\mu m}$. The mirror requires $\psi(0)=0$, which means $-E/(F\ell)$ is a zero of Ai, so $E_n=-a_n\,mg\ell$; for the lowest state $E_1=2.338\,mg\ell=2.254\times10^{-31}\unit{J}\approx1.41\unit{peV}$ (about $1.4\times10^{-12}\unit{eV}$), which classically corresponds to a height of $E_1/(mg)=13.7\unit{\mu m}$. Such levels have been observed with ultracold neutrons.

## Use in physics

Airy functions describe the field near an optical caustic (rainbow intensity pattern), the tunnelling of a particle through a triangular barrier (for example field emission), the electron states in a uniform electric field and the wave function near the classical turning point of any smooth potential, since near the turning point any $V(x)$ can be linearized. As $x\to+\infty$ the solution is purely evanescent and as $x\to-\infty$ purely oscillatory.
