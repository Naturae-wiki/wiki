---
id: quantum-mechanics/scattering/scattering-cross-section
title: Scattering cross section
summary: Measure of the scattering probability, defined as the ratio of scattered flux per solid angle to incident flux.
prerequisites:
  - quantum-mechanics/three-dimensional-problems/central-potentials
tags: [quantum-mechanics, scattering, cross-section, scattering-amplitude]
aliases: [sezione d'urto quantistica, sezione d'urto di diffusione, ampiezza di diffusione]
references:
  - title: Scattering amplitude
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Scattering_amplitude
    license: CC-BY-SA-4.0
    note: "Checked in words the asymptotic form (plane wave plus outgoing spherical wave), the amplitude as a length, and the cross section as its squared modulus."
  - title: Neutron scattering length
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Neutron_scattering_length
    license: CC-BY-SA-4.0
    note: "Checked the scattering length 6.65 fm and the relation of the cross section to 4 pi times the squared length."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Much of what is known about nuclei, atoms and their forces comes from sending particles at a target and counting how many come out in each direction. The result of the count is expressed as a cross section. The general meaning of this quantity, its units and its relation to event rates and luminosity are explained in [Cross sections](../../particle-physics/overview/cross-sections.md). This page answers the quantum question: how is the cross section obtained from a wave function?

## The idea in words

Classically, a particle with a given impact parameter follows one path and leaves at one angle. In quantum mechanics a particle with a well-defined momentum has no definite impact parameter. It is described by a wave that covers the whole target. The target disturbs the wave, and a new wave spreads out from it in all directions, like the ripples that leave a post standing in the path of water waves.

Far from the target the total wave has two parts: the incident plane wave, which continues as if nothing had happened, and an outgoing spherical wave. The spherical wave is not equally strong in all directions. The function that gives its strength and phase in each direction is the **scattering amplitude** $f$. Its squared modulus is the differential cross section. The whole theory of potential scattering is about calculating $f$ from the potential.

## Precise statement

A particle of mass $\mu$ and energy $E>0$ moves in a potential energy $V(\vec r)$ that is localized: it vanishes, or falls faster than $1/r$, far from the origin. For two particles that interact with each other, $\vec r$ is their separation, $\mu$ is their reduced mass and $E$ is the energy in the centre-of-mass frame, as in [Central potentials](../three-dimensional-problems/central-potentials.md). The **wave number** is

$$
k=\frac{\sqrt{2\mu E}}{\hbar}
$$

in $\mathrm{m^{-1}}$. The beam travels along $z$. The scattering state is the solution of the stationary Schrödinger equation with energy $E$ that has the asymptotic form

$$
\psi(\vec r)\;\longrightarrow\;e^{\mathrm ikz}+f(\theta,\varphi)\,\frac{e^{\mathrm ikr}}{r}\qquad(r\to\infty)
$$

Here $\theta$ is the angle from the beam axis and $\varphi$ is the azimuth. The overall normalization of $\psi$ is irrelevant, so the incident wave is given unit amplitude. The function $f$ then has the dimension of a length. For a central potential nothing distinguishes one azimuth from another, and $f=f(\theta)$.

The **differential cross section** is the number of particles scattered per unit time into a small solid angle, divided by that solid angle and by the incident flux. It is

$$
\frac{\dd\sigma}{\dd\Omega}=|f(\theta,\varphi)|^2,\qquad
\sigma=\int|f|^2\,\dd\Omega
$$

where $\dd\Omega=\sin\theta\,\dd\theta\,\dd\varphi$. The first quantity is in $\mathrm{m^2/sr}$ and the second, the **total cross section**, is in $\mathrm{m^2}$.

## Derivation

**Why this asymptotic form.** Where $V=0$, the wave function obeys $\nabla^2\psi+k^2\psi=0$. For a state of definite $\ell$, write the radial part as $u(r)/r$. Far away the centrifugal term is negligible, so $u''=-k^2u$ and $u$ is a combination of $e^{\mathrm ikr}$ and $e^{-\mathrm ikr}$. With the time factor $e^{-\mathrm iEt/\hbar}$, the first describes a wave that moves outwards and the second one that moves inwards. The scattered wave is produced at the target, so only $e^{\mathrm ikr}/r$ is allowed. This choice is a boundary condition; the Schrödinger equation by itself permits both.

**Incident flux.** The probability current of a wave function is

$$
\vec j=\frac{\hbar}{\mu}\,\mathrm{Im}\,(\psi^*\nabla\psi)
$$

For $e^{\mathrm ikz}$ the gradient is $\mathrm ik\,e^{\mathrm ikz}$ along $z$, so $j_\text{inc}=\hbar k/\mu=v$, the speed of the particles times a unit density.

**Scattered flux.** For $\psi_\text{sc}=f\,e^{\mathrm ikr}/r$ the radial derivative is

$$
\frac{\partial\psi_\text{sc}}{\partial r}=f\left(\frac{\mathrm ik}{r}-\frac1{r^2}\right)e^{\mathrm ikr}
$$

Multiplying by $\psi_\text{sc}^*$ gives $|f|^2(\mathrm ik/r^2-1/r^3)$. The second term is real and does not contribute. The radial current is therefore $j_r=\frac{\hbar k}{\mu}\,|f|^2/r^2$. The angular components fall as $1/r^3$ and carry nothing outwards.

**Ratio.** A detector at distance $r$ that covers the solid angle $\dd\Omega$ has area $r^2\,\dd\Omega$. The rate into it is $j_r\,r^2\,\dd\Omega=v|f|^2\,\dd\Omega$. Dividing by $j_\text{inc}=v$ and by $\dd\Omega$ gives $\dd\sigma/\dd\Omega=|f|^2$. The factor $r^2$ has cancelled, so the result does not depend on where the detector stands.

**The interference term.** The full current also contains products of the incident and the scattered wave. They oscillate as $e^{\mathrm ikr(1-\cos\theta)}$. For $\theta\ne0$ and large $r$ this phase turns many times across any detector of finite size, and the average vanishes. In addition, a real beam has a finite width. It is much wider than the target, but a detector placed at an angle lies outside it. Only in the forward direction does the interference survive. There it removes from the transmitted beam exactly the particles that appear in the scattered wave, as conservation of probability demands. This is the content of the *Optical theorem*.

![Left: plane wavefronts reach a target, and circular wavefronts with the same spacing leave it; a detector at angle θ covers a solid angle dΩ. Right: angular distribution for the amplitude 4 + 3 cos θ in fm, strongly forward, compared with the sum of the two squares, which is symmetric about 90 degrees](../../../figures/quantum-mechanics/scattering/amplitude-and-angular-distribution.svg)

## Worked example: slow neutrons on carbon

A slow neutron has a wavelength thousands of times larger than a nucleus, so the scattered wave is the same in all directions and $f$ is a constant. For a fixed carbon-12 nucleus $f=-b$ with $b=6.65\unit{fm}$, a length measured by experiment. Then

$$
\frac{\dd\sigma}{\dd\Omega}=b^2=44.2\unit{fm^2/sr},\qquad
\sigma=4\pi b^2=556\unit{fm^2}=5.56\unit{b}
$$

using $1\unit{b}=100\unit{fm^2}$. The tabulated cross section is $5.56\unit{b}$ for carbon-12 and $5.55\unit{b}$ for natural carbon.

**Counting rate.** Let the incident flux be $10^7$ neutrons per $\mathrm{cm^2}$ and second, on $0.100\unit{g}$ of carbon-12, which contains $N=5.02\times10^{21}$ nuclei. A detector of area $10\unit{cm^2}$ at $1\unit{m}$ covers $\Delta\Omega=10/100^2=1.0\times10^{-3}\unit{sr}$. If the nuclei scatter independently, the detected rate is

$$
10^7\times5.02\times10^{21}\times(4.42\times10^{-25})\times10^{-3}\approx22\unit{s^{-1}}
$$

with all lengths in centimetres. In a crystal the independence fails: waves from different nuclei interfere, and the angular distribution shows diffraction peaks.

## Worked example: interference in the amplitude

At higher energy the amplitude depends on the angle. Take as a model $f=(4+3\cos\theta)\unit{fm}$. The total cross section is

$$
\sigma=2\pi\int_{-1}^{1}(4+3c)^2\,\dd c=4\pi\left(16+\frac93\right)=76\pi\approx239\unit{fm^2}
$$

with $c=\cos\theta$. The cross term $24c$ integrates to zero, so it does not change $\sigma$. It does change the distribution: $\dd\sigma/\dd\Omega$ is $49\unit{fm^2/sr}$ forwards and $1\unit{fm^2/sr}$ backwards. The forward hemisphere receives $62\pi$ of the $76\pi$, that is 82% of the particles. An observer who added $16+9\cos^2\theta$ would predict equal halves. The right panel of the figure shows the difference.

## Checks

**Dimensions.** In $e^{\mathrm ikz}+f\,e^{\mathrm ikr}/r$ the first term is a pure number, so $f/r$ must be one and $f$ is a length. Hence $|f|^2$ is an area.

**Conservation.** The scattered rate through a sphere of radius $r$ is $v\int|f|^2\,\dd\Omega=v\sigma$, the same for every large $r$. The factor $1/r$ in the wave is what makes this true.

**No potential.** If $V=0$ the plane wave is the exact solution, $f=0$ and $\sigma=0$.

## Common mistakes

- **Adding cross sections instead of amplitudes.** Contributions to the same final state add in $f$, before squaring.
- **Taking $|f|^2$ as a probability.** It is an area per steradian. A probability appears only after multiplying by a solid angle and by a number of targets per unit area.
- **Mixing frames.** The angle $\theta$ here belongs to the relative motion, or centre-of-mass frame. For a target much heavier than the projectile it equals the laboratory angle. For equal masses with the target at rest, the laboratory angle is $\theta/2$, and the angular distribution must be converted. The total cross section is the same in both frames.
- **Using the formula in the beam.** At $\theta=0$ the detector also receives the unscattered wave, so $|f(0)|^2$ is found by extrapolating from small angles.
- **Applying the asymptotic form to a Coulomb potential.** The $1/r$ potential distorts the waves at any distance, and an additional phase that grows as $\ln r$ is needed.

## Limits and connections

The formula assumes elastic scattering of a spinless, distinguishable particle. If the target can be excited, each final state has its own amplitude, and the outgoing speed $v'$ differs from $v$, which adds a factor $v'/v$. For identical particles the amplitudes at $\theta$ and $\pi-\theta$ must be combined before squaring. A classical calculation of $\dd\sigma/\dd\Omega$, from the relation between impact parameter and angle, is given for [Rutherford scattering](../../mechanics/gravitation-and-central-forces/rutherford-scattering.md).

Two routes lead from $V$ to $f$. The *Lippmann-Schwinger equation* builds the outgoing condition into an integral equation, whose first iteration is the *Born approximation*. For central potentials the *Partial wave expansion* solves the radial equation for each $\ell$ and adds the results.
