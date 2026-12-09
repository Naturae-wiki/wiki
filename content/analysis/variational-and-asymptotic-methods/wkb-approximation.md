---
id: analysis/variational-and-asymptotic-methods/wkb-approximation
title: "WKB approximation"
summary: "A semiclassical approximation for solutions of ODEs with a large or small parameter, with turning point connection."
prerequisites: [analysis/variational-and-asymptotic-methods/asymptotic-expansions, differential-equations/special-functions/airy-functions]
tags: [wkb, semiclassical, quantum-mechanics, asymptotics]
aliases: [approssimazione WKB]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

The WKB method (Wentzel, Kramers, Brillouin) gives approximate solutions of linear second-order equations in which the coefficients vary slowly compared with the wavelength. In quantum mechanics it is the bridge between wave and classical mechanics, valid when $\hbar$ is small compared with the typical action.

## The approximation

Consider the stationary Schrödinger equation in one dimension,

$$
\psi''(x)+\frac{p(x)^2}{\hbar^2}\,\psi(x)=0,\qquad p(x)=\sqrt{2m\,\big(E-V(x)\big)} ,
$$

where $m$ is the mass, $E$ the energy, $V$ the potential and $p$ the local classical momentum. If $p$ were constant the solutions would be $e^{\pm ipx/\hbar}$. For slowly varying $p$, writing $\psi=e^{iS/\hbar}$ and expanding $S=S_0+\hbar S_1+\cdots$ in the sense of [asymptotic expansions](asymptotic-expansions.md) gives, at leading order,

$$
\psi(x)\approx\frac{C_\pm}{\sqrt{p(x)}}\exp\!\left(\pm\frac{i}{\hbar}\int^x p(x')\,\dd x'\right).
$$

The phase accumulates the local wavelength, and the factor $1/\sqrt p$ keeps the probability flux constant: the particle is more likely to be found where it moves slowly. The condition for validity is that the de Broglie wavelength changes little over a wavelength, $\hbar\,|\dd p/\dd x|\ll p^2$. In a forbidden region $E<V$, $p$ is imaginary and the exponentials become real, one growing and one decaying.

## Turning points and quantisation

At a classical turning point $E=V$, $p\to0$ and the approximation breaks down. Near it the potential is approximately linear, $V\approx E+V'(x_t)(x-x_t)$, and the exact solution is an [Airy function](../../differential-equations/special-functions/airy-functions.md). Matching the Airy function to the WKB forms on both sides gives connection formulas: a decaying exponential on the forbidden side joins a cosine with phase shifted by $\pi/4$ on the allowed side. For a particle bound between two turning points $a$ and $b$ this leads to the Bohr-Sommerfeld rule

$$
\int_a^b p(x)\,\dd x=\left(n+\tfrac12\right)\pi\hbar,\qquad n=0,1,2,\dots,
$$

or $\oint p\,\dd x=(n+\tfrac12)\,h$ over a full cycle, with $h=2\pi\hbar$.

## Worked example

For the harmonic oscillator $V=\tfrac12m\omega^2x^2$ the phase-space orbit of energy $E$ is an ellipse with semi-axes $\sqrt{2mE}$ (in $p$) and $\sqrt{2E/(m\omega^2)}$ (in $x$), so $\oint p\,\dd x=\pi\sqrt{2mE}\sqrt{2E/(m\omega^2)}=2\pi E/\omega$. Setting this equal to $(n+\tfrac12)\,2\pi\hbar$ gives $E_n=(n+\tfrac12)\hbar\omega$, which is exact for this potential. For $\omega=10^{15}\unit{rad/s}$ we have $\hbar\omega=1.055\times10^{-19}\unit{J}=0.658\unit{eV}$, so $E_2=2.5\,\hbar\omega=1.65\unit{eV}$.

## Limits and other uses

For a large quantum number $n$ the method becomes more accurate, and in the limit $\hbar\to0$ it gives the classical motion. The same technique solves the problem of tunnelling through a barrier: the transmission probability is approximately $\exp\big(-\tfrac2\hbar\int|p|\,\dd x\big)$ over the forbidden region, which explains alpha decay and the Fowler-Nordheim field emission. The method also applies to light in a medium with a slowly varying refractive index and to waves in the ocean or the atmosphere.
