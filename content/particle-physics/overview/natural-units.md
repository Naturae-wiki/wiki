---
id: particle-physics/overview/natural-units
title: Natural units
summary: System where hbar and c are set to one, expressing mass, energy and momentum in electronvolts.
prerequisites: []
tags: [particle-physics, units, dimensional-analysis, planck-constant, speed-of-light]
aliases: [unità naturali, sistema di unità naturali]
references:
  - title: Natural units
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Natural_units
    license: CC-BY-SA-4.0
    note: Checked the defining constants of the particle-physics system, alpha = e^2/(4 pi) with epsilon_0 = 1, Planck units, and that tracking dimensions lets the constants be restored uniquely.
  - title: Planck constant
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Planck_constant
    license: CC-BY-SA-4.0
    note: Checked that h is exact in the SI since 2019 and the values of hbar in J s and in eV s, from which hbar c = 197.327 MeV fm follows with the exact speed of light.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

Particle physics lives where relativity and quantum mechanics both matter, and so two constants appear in almost every formula: the speed of light $c$ and the reduced Planck constant $\hbar$. In SI units they are awkward numbers, $3\times10^8\unit{m/s}$ and $10^{-34}\unit{J\,s}$, and carrying them through a calculation adds clutter without adding physics. *Natural units* set $\hbar = c = 1$. The result is that energy, mass and momentum are all measured in electronvolts, while length and time are both measured in inverse electronvolts. A single number then describes a particle's mass, the distance it can probe and the time scale of its decays. This page explains why that is allowed, how to convert back, and the handful of conversion factors worth memorizing.

## The idea in words

Units are human choices. Measuring height in feet and depth in fathoms works, but it hides the fact that both are lengths, and converting needs a factor. Relativity shows that space and time are mixed by motion, so measuring them in different units (metres and seconds) is like measuring north in miles and east in kilometres: $c$ is just the conversion factor. Choosing $c = 1$ means measuring distance in light-seconds, or time in metres of light travel.

Quantum mechanics does the same for energy and frequency. A photon's energy is $\hbar\omega$, a particle's momentum is $\hbar k$: $\hbar$ converts angular frequency into energy and wavenumber into momentum. Choosing $\hbar = 1$ means measuring energy in units of inverse time. With both choices made, only one unit is left, and particle physicists pick the electronvolt, with its multiples MeV, GeV and TeV. The picture to keep in mind is a single ruler on which an energy, a length and a time are the same mark, as the figure below shows: higher energy means shorter distance and shorter time.

## Precise statement

In natural units

$$
\hbar = c = 1,
$$

and the dimensions of all mechanical quantities reduce to powers of energy:

$$
[E] = [m] = [p] = \mathrm{eV},\qquad [L] = [T] = \mathrm{eV}^{-1}.
$$

The conversion factors back to SI follow from $\hbar = 6.582120\times10^{-16}\unit{eV\,s}$ and $c = 299\,792\,458\unit{m/s}$, both exact in the SI ($c$ since 1983, $\hbar$ since 2019):

$$
\hbar c = 197.327\unit{MeV\,fm},
$$

$$
1\unit{GeV^{-1}} = 0.1973\unit{fm}\ \text{(length)} = 6.582\times10^{-25}\unit{s}\ \text{(time)},\qquad 1\unit{GeV} = 1.783\times10^{-27}\unit{kg}\ \text{(mass)},
$$

and, for cross sections, $1\unit{GeV^{-2}} = 0.3894\unit{mb}$. Many authors also set Boltzmann's constant $k_B = 1$, so that temperature is an energy, with $1\unit{eV} = 11\,605\unit{K}$. In the usual particle-physics convention the vacuum permittivity is also 1 (Heaviside–Lorentz units), so the fine-structure constant is $\alpha = e^2/(4\pi) \approx 1/137.036$ and the elementary charge is the pure number $e = \sqrt{4\pi\alpha} \approx 0.303$.

## Where the conversions come from

**From one unit to the others.** In SI, $\hbar$ has dimensions of energy times time and $c$ of length per time. Setting $\hbar = 1$ makes energy the inverse of time; setting $c = 1$ makes length the same as time. Hence a time $t$ in seconds corresponds to an energy $\hbar/t$, and a length $\ell$ in metres corresponds to an energy $\hbar c/\ell$. Mass becomes energy through $mc^2$, and momentum through $pc$. The numbers above are these relations evaluated: $\hbar c = 6.582120\times10^{-16}\unit{eV\,s}\times2.997925\times10^{8}\unit{m/s} = 1.97327\times10^{-7}\unit{eV\,m}$, which is $197.327\unit{MeV\,fm}$ because $1\unit{fm} = 10^{-15}\unit{m}$. For mass, $1\unit{GeV}/c^2 = 1.602177\times10^{-10}\unit{J}/(2.997925\times10^{8}\unit{m/s})^2 = 1.783\times10^{-27}\unit{kg}$. For area, $(0.19733\unit{fm})^2 = 0.038938\unit{fm^2}$, and with $1\unit{mb} = 0.1\unit{fm^2}$ that is $0.3894\unit{mb}$.

**Restoring $\hbar$ and $c$.** A result in natural units can always be turned back into SI, and in only one way. Suppose a formula gives a quantity whose SI dimensions are known, say a length, as a combination of energies. Multiply by $\hbar^a c^b$ and choose $a$ and $b$ so that the dimensions come out right. Because $\hbar$ brings energy times time and $c$ brings length per time, matching the powers of energy and of time fixes $a$ and $b$ uniquely. For example, the reduced Compton wavelength is $\lambda = 1/m$ in natural units; a length needs $\hbar c$ divided by an energy, and the energy here is $mc^2$, so $\lambda = \hbar c/(mc^2) = \hbar/(mc)$.

**Why this costs nothing.** Physical laws relate quantities, and any consistent choice of units leaves the relations true. What setting constants to 1 throws away is bookkeeping, not information: the dimensions are still known and the constants can always be put back.

## Worked examples

**Size of a proton's quantum fuzziness.** The proton mass is $938.3\unit{MeV}$. Its reduced Compton wavelength is $1/m = \hbar c/(mc^2) = 197.3/938.3\unit{fm} = 0.210\unit{fm}$, a quarter of the proton's own radius.

**Range of the nuclear force.** Exchanging a pion of mass $139.6\unit{MeV}$ gives a force of range about $1/m_\pi = 197.3/139.6\unit{fm} = 1.41\unit{fm}$, the size of a nucleus, as discussed under [particles and interactions](particles-and-interactions.md).

**Lifetime from a width.** An unstable particle with decay width $\Gamma$ (an energy) lives for $\tau = 1/\Gamma$. For the $Z$ boson, $\Gamma = 2.495\unit{GeV}$, so $\tau = 6.582\times10^{-25}\unit{s}/2.495 = 2.64\times10^{-25}\unit{s}$: far too short to see a track, which is why the $Z$ is identified only from its decay products.

**Temperature as energy.** Room temperature, $300\unit{K}$, is $k_BT = 300/11\,605\unit{eV} = 0.0259\unit{eV}$, and the energy of the LHC collisions, $13.6\unit{TeV}$, corresponds to a length $197.3\unit{MeV\,fm}/(1.36\times10^{7}\unit{MeV}) = 1.5\times10^{-5}\unit{fm}$.

![Three logarithmic scales on one horizontal position: energy E, the length ħc/E and the time ħ/E. Marked from left to right are room-temperature thermal energy, the binding energy of hydrogen, the electron, pion and proton masses, the Z boson mass and the LHC collision energy; each corresponds to a length and a time read straight down](../../../figures/particle-physics/overview/energy-length-time-scales.svg)

## Checks

- **Electron Compton wavelength.** In natural units $2\pi/m_e = 2\pi\times197.327/0.511\unit{fm} = 2426\unit{fm} = 2.426\unit{pm}$, the measured Compton wavelength $h/(m_ec)$ of the electron.
- **Restoring an equation.** The relativistic energy relation $E^2 = p^2 + m^2$ must have every term in units of energy squared. Restoring constants gives $E^2 = p^2c^2 + m^2c^4$, the familiar SI form; in the limit $p \to 0$ it gives $E = mc^2$.
- **Dimensionless numbers are unchanged.** The fine-structure constant is $e^2/(4\pi\varepsilon_0\hbar c) \approx 1/137$ in SI and $e^2/(4\pi) \approx 1/137$ in natural units: a pure number must come out the same in every unit system.

## Common mistakes

- **Forgetting to convert back.** An answer of "$0.2$" for a length means $0.2\unit{GeV^{-1}}$ or $0.2\unit{MeV^{-1}}$; quoting it in metres needs the factor $\hbar c$.
- **Mixing $h$ and $\hbar$.** Natural units set $\hbar = h/(2\pi)$ to 1, not $h$. A frequency $\nu$ and an angular frequency $\omega = 2\pi\nu$ differ by $2\pi$.
- **Assuming one convention for charge.** In Gaussian-style units $\alpha = e^2$, not $e^2/(4\pi)$; check which a text uses before comparing formulas.
- **Thinking natural units are unique.** Atomic physics sets the electron mass and charge to 1 instead, and Planck units also set Newton's constant to 1. "Natural" depends on the problem.
- **Writing masses as "eV" without thinking.** Strictly a mass is $\mathrm{eV}/c^2$ and a momentum $\mathrm{eV}/c$; dropping the $c$ is the convention, not a change in what is measured.

## Connections

Natural units are the language of [particles and interactions](particles-and-interactions.md) and of the [fine structure](../../atomic-molecular-optical-physics/one-electron-atoms/fine-structure.md) of atoms, where $\alpha$ sets the size of the effect. *Relativistic kinematics* uses $E^2 = p^2 + m^2$ and invariant masses in GeV throughout, and *particle decays* uses $\tau = 1/\Gamma$ to connect measured widths and lifetimes.
