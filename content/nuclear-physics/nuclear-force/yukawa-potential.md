---
id: nuclear-physics/nuclear-force/yukawa-potential
title: Yukawa potential
summary: Short-range potential from the exchange of a massive meson, linking the force range to the pion mass.
prerequisites: [nuclear-physics/nuclear-force/nucleon-nucleon-scattering]
tags: [nuclear-physics, yukawa-potential, pion-exchange, meson, nuclear-force]
aliases: [potenziale di Yukawa]
references:
  - title: Yukawa potential
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Yukawa_potential
    license: CC-BY-SA-4.0
    note: Checked in words the 1935 paper, the mass estimate of about 200 electron masses, the 1947 pion discovery, the massless limit and the Fourier transform.
  - title: Nuclear force
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Nuclear_force
    license: CC-BY-SA-4.0
    note: Checked the exchange of light mesons as the origin of the force and the repulsion below about 0.7 fm.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The electric force falls off as a power of the distance and reaches to infinity. The nuclear force practically vanishes beyond a few femtometres. In 1935 Hideki Yukawa explained the difference with one number: the mass of the particle that carries the force. The photon has no mass and gives a potential proportional to $1/r$. A carrier with mass gives the same $1/r$ multiplied by a decreasing exponential. From the known range of the nuclear force Yukawa estimated a mass of about 200 electron masses, for a particle nobody had seen. The particle, now called the **pion**, was found in 1947.

## The idea in words

In quantum field theory a force between two particles is described as the exchange of a third, the quantum of a field. One nucleon disturbs the field around it, and the other responds to the disturbance.

If the quantum has mass $m$, making a disturbance costs at least the rest energy $mc^2$. A static source does not supply this energy for good, so the disturbance cannot travel away as a free particle. It stays near the source and dies out over a length fixed by $m$. The only length that can be formed from $m$ and the constants $\hbar$ and $c$ is

$$
\lambda=\frac{\hbar}{mc},
$$

the reduced Compton wavelength of the carrier. A heavy carrier means a short range.

The same estimate is often presented with the uncertainty relation: an energy $mc^2$ may be "borrowed" for a time $\hbar/mc^2$, in which a particle travels at most $\hbar/mc$. This is a way of remembering the result, not a derivation. The derivation below needs no violation of energy conservation.

## Precise statement

The **Yukawa potential** energy between two particles at distance $r$ is

$$
V(r)=-g\,\hbar c\,\frac{e^{-r/\lambda}}{r},\qquad \lambda=\frac{\hbar}{mc},
$$

where $g$ is a dimensionless number that measures the strength. The constant $\hbar c=197.327\unit{MeV\,fm}$ gives $V$ the units of energy. We also use $\kappa=1/\lambda=mc/\hbar$. The minus sign describes attraction, which is what the exchange of a scalar particle (spin zero, no change of sign under reflection) produces between two equal sources. The exchange of a particle of spin one, like the photon, gives repulsion between equal charges.

## Derivation

**The field equation.** A relativistic particle has $E^2=p^2c^2+m^2c^4$, with $E$ the energy and $\vec p$ the momentum. Replacing $E\to\mathrm i\hbar\,\partial/\partial t$ and $\vec p\to-\mathrm i\hbar\nabla$, and applying the result to a field $\phi$, gives

$$
-\hbar^2\frac{\partial^2\phi}{\partial t^2}=-\hbar^2c^2\nabla^2\phi+m^2c^4\phi .
$$

This is the *Klein-Gordon equation*. For a static field the left side vanishes. Dividing by $\hbar^2c^2$ and adding a point source at the origin,

$$
\nabla^2\phi-\kappa^2\phi=-4\pi s\,\delta^3(\vec r),
$$

where $s$ is the strength of the source and $\delta^3$ is the [Dirac delta](../../analysis/distributions-and-function-spaces/dirac-delta.md) in three dimensions. With $\kappa=0$ this is the Poisson equation for a point charge, whose solution is $s/r$.

**The solution.** Away from the origin the field depends only on $r$. Write $\phi=w(r)/r$. For such a function $\nabla^2\phi=w''/r$, so

$$
w''=\kappa^2w\quad\Rightarrow\quad w=A\,e^{-\kappa r}+B\,e^{\kappa r} .
$$

The field must not grow at infinity, so $B=0$. Near the origin the term $\kappa^2\phi$ is negligible compared with the singular source, and $\phi$ must reduce to the solution $s/r$ of the Poisson equation, so $A=s$:

$$
\phi=s\,\frac{e^{-\kappa r}}{r} .
$$

A second nucleon placed in this field has an energy proportional to $\phi$. Collecting the strengths of the two sources into $g\hbar c$ gives the potential stated above.

**In momentum space.** Take the [Fourier transform](../../analysis/fourier-analysis-and-transforms/fourier-transform.md) of the static equation with $e^{-\mathrm i\vec q\cdot\vec r}$. Each gradient becomes a factor $\mathrm i\vec q$, so $-(q^2+\kappa^2)\,\tilde\phi=-4\pi s$, and

$$
\tilde V(q)=-\frac{4\pi g\hbar c}{q^2+\kappa^2} .
$$

In scattering, $\hbar\vec q$ is the momentum transferred, and in the *Born approximation*, valid for a weak potential, the cross section per unit solid angle is proportional to $\tilde V^2$. The mass of the carrier removes the divergence at $q=0$ that Coulomb scattering has.

## Worked example: range and mass

**From the range to the mass.** If the force reaches about $2\unit{fm}$, then

$$
mc^2=\frac{\hbar c}{\lambda}=\frac{197.3\unit{MeV\,fm}}{2\unit{fm}}\approx99\unit{MeV},
$$

or 193 electron masses, close to Yukawa's estimate.

**From the mass to the range.** The pion exists with charges $+$, $-$ and $0$, with $139.57\unit{MeV}$ for the charged ones and $134.98\unit{MeV}$ for the neutral one. The average is $138.04\unit{MeV}$, which gives $\lambda=1.43\unit{fm}$. The factor $e^{-r/\lambda}$ is $0.50$ at $1\unit{fm}$, $0.12$ at $3\unit{fm}$ and $0.03$ at $5\unit{fm}$. Heavier mesons are also exchanged. The omega meson, with $783\unit{MeV}$, has $\lambda=0.25\unit{fm}$ and matters only when the nucleons nearly overlap.

![Left: size of the potential against distance for a massless carrier, the pion and the omega meson, with equal strength. All three look alike at very short distance; the heavier the carrier, the sooner its curve drops. Right: distance times potential on a logarithmic axis. The massless case is horizontal and the others are straight lines whose slopes give the ranges 1.43 fm and 0.25 fm](../../../figures/nuclear-physics/nuclear-force/yukawa-range.svg)

## Worked example: can it bind a deuteron?

For a proton and a neutron in an S wave, with reduced mass $\mu$ and radial function $u(r)$, use the distance $x=\kappa r$. The Schrödinger equation for a state of binding energy $B$ becomes

$$
\frac{\dd^2u}{\dd x^2}=\left(\frac{\gamma^2}{\kappa^2}-G\,\frac{e^{-x}}{x}\right)u,\qquad G=\frac{2\mu c}{\hbar\kappa}\,g=\frac{2\mu}{m}\,g,\qquad\gamma=\frac{\sqrt{2\mu B}}{\hbar} .
$$

Whether the potential binds at all depends on the single number $G$. A numerical solution shows that a bound state exists only if $G>1.680$. The Coulomb potential, by contrast, binds for any strength, because of its long range.

With $2\mu c^2=938.9\unit{MeV}$ and the pion mass, the condition is $g>1.680\times138.04/938.9=0.247$. To obtain the measured $B=2.2246\unit{MeV}$ of the [deuteron](deuteron.md) one needs $G=2.408$, that is $g=0.354$. For comparison, the corresponding number in electromagnetism is the fine-structure constant, $1/137=0.0073$, almost fifty times smaller.

## The real pion

The model above treats the pion as a scalar. The real pion changes sign under reflection (it is *pseudoscalar*), and its coupling to a nucleon depends on the spin. Exchange of one pion gives, apart from a term that acts only at zero distance,

$$
V_\pi=\frac{f^2mc^2}{3}\,(\vec\tau_1\cdot\vec\tau_2)\left[\vec\sigma_1\cdot\vec\sigma_2+S_{12}\left(1+\frac3x+\frac3{x^2}\right)\right]\frac{e^{-x}}{x},\qquad x=\frac{r}{\lambda} .
$$

Here $m$ is the pion mass and $f^2\approx0.075$ is the measured coupling. The $\vec\sigma_i$ are the Pauli spin operators, and $S_{12}$ is the tensor operator defined on the page on the [deuteron](deuteron.md). The $\vec\tau_i$ are the analogous operators for *isospin*, which treat proton and neutron as two states of one particle. The Yukawa function is still there, but multiplied by operators.

For the deuteron, with total isospin zero and total spin one, $\vec\tau_1\cdot\vec\tau_2=-3$ and $\vec\sigma_1\cdot\vec\sigma_2=1$. The central part is then

$$
-f^2mc^2\,\frac{e^{-x}}{x}=-f^2\,\hbar c\,\frac{e^{-r/\lambda}}{r},
$$

a Yukawa potential with $g=0.075$, less than a third of the critical value. The central part of pion exchange alone does not bind the deuteron. The tensor part is much larger, with a factor $1+3+3=7$ already at $r=\lambda$, and is essential for the binding. Its sign, negative for spins end to end, agrees with the positive quadrupole moment of the deuteron.

## Checks

- **Dimensions.** $\hbar/mc$ has units $\mathrm{J\,s/(kg\,m/s)}=\mathrm m$. In $V$, $\hbar c$ is energy times length, divided by a length.
- **Massless limit.** As $m\to0$, $\lambda\to\infty$ and $V\to-g\hbar c/r$. With $g=1/137$ this is the Coulomb energy of a proton and an electron, $-e^2/4\pi\varepsilon_0r$.
- **Heavy limit.** As $m\to\infty$ at fixed $g/m^2$, $\tilde V$ becomes the constant $-4\pi g\hbar c/\kappa^2$, the transform of a contact force $\propto\delta^3(\vec r)$. The weak interaction at low energy, carried by very heavy bosons, looks like this.

## Common mistakes and limits

- **Treating $\lambda$ as a sharp edge.** The potential is not zero beyond $\lambda$; it has only been reduced by a factor $e$ relative to $1/r$.
- **Taking the Yukawa potential as the complete nuclear force.** One-pion exchange describes well only the outer part, beyond about $2\unit{fm}$. At intermediate distances the exchange of two pions matters, and below about $0.7\unit{fm}$ the force becomes repulsive.
- **Picturing the exchanged pion as a ball in flight.** It is *virtual*: it does not satisfy $E^2=p^2c^2+m^2c^4$ and is never detected. Free pions appear only when a collision supplies at least their rest energy.
- **Regarding pions as fundamental.** Nucleons and pions are made of quarks, and the nuclear force is a residue of the strong interaction between them. Pion exchange is the correct description at large distance because the pion is the lightest hadron.

## Connections

The range found here is the one that [nucleon-nucleon scattering](nucleon-nucleon-scattering.md) detects through the effective range. The same function describes the potential of a screened charge in a plasma or an atom, for a different reason: there the exponential comes from a cloud of opposite charge. The exchange of pions among three nucleons at once leads to *three-nucleon forces*.
