---
id: statistical-mechanics/quantum-statistics/blackbody-radiation
title: Blackbody radiation
summary: The thermal spectrum of a photon gas, given by Planck's law.
prerequisites:
  - statistical-mechanics/quantum-statistics/bose-einstein-statistics
tags: [statistical-mechanics, blackbody-radiation, planck-law, photon-gas]
aliases: [radiazione di corpo nero, legge di Planck, gas di fotoni]
references:
  - title: Planck's law
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Planck%27s_law
    license: CC-BY-SA-4.0
    note: Checked the frequency and wavelength forms, the factor 4π/c between radiance and energy density, both peak constants and the 1900-1905 history.
  - title: Photon gas
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Photon_gas
    license: CC-BY-SA-4.0
    note: Checked that the chemical potential is zero, that the photon number adjusts itself to the temperature, and that the pressure does not depend on volume.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Every warm object glows. A person glows in the infrared, a stove ring in dull red, the Sun in white. If the object absorbs all the light that falls on it, the spectrum of its glow depends on nothing but its temperature: not on the material, the shape or the colour. This universal spectrum is called blackbody radiation. Classical physics could not account for it, and the formula that Max Planck found in 1900 led him to the idea that energy is exchanged in quanta.

## The idea in words

Take a closed box with opaque walls kept at a fixed temperature. The walls emit and absorb light until the light inside is in equilibrium with them. If a tiny hole is drilled in the box, light entering it bounces around and is almost surely absorbed before it finds the way out. The hole is therefore a nearly perfect absorber, a **black body**, and what comes out of it is a sample of the equilibrium radiation inside.

The light in the box can be described in two equivalent ways. It is a set of [standing waves](../../mechanics/mechanical-waves/standing-waves.md), each a mode with its own frequency. It is also a gas of photons, where a mode containing $n$ photons has $n$ quanta of energy. Photons are bosons, so [Bose-Einstein statistics](bose-einstein-statistics.md) tells us how many are in each mode. The spectrum is then a product of three factors: how many modes there are at each frequency, how many photons each holds, and how much energy each photon carries.

High-frequency modes are numerous, but a single quantum of theirs costs much more than the available thermal energy. They stay empty, and this keeps the total energy finite.

## Precise statement

Let $\nu$ be the frequency in hertz, $T$ the absolute temperature, $h$ the Planck constant, $c$ the speed of light in vacuum and $k_\text{B}$ the Boltzmann constant. The energy per unit volume and unit frequency of equilibrium radiation is given by **Planck's law**:

$$
u_\nu(T) = \frac{8\pi h\nu^3}{c^3}\,\frac{1}{e^{h\nu/k_\text{B}T}-1}
$$

in $\mathrm{J\,m^{-3}\,Hz^{-1}}$. The power that a black surface emits per unit area, per unit solid angle along the normal and per unit frequency is the **spectral radiance** $B_\nu = c\,u_\nu/4\pi$. Integrating over all frequencies gives the total energy density $u$ and the total power $M$ emitted per unit area of surface, the **Stefan-Boltzmann law**:

$$
u = aT^4,\quad a = \frac{8\pi^5k_\text{B}^4}{15h^3c^3} = 7.566\times10^{-16}\unit{J\,m^{-3}\,K^{-4}};\qquad
M = \sigma T^4,\quad \sigma = \frac{ac}{4} = 5.670\times10^{-8}\unit{W\,m^{-2}\,K^{-4}}
$$

## Derivation

**Step 1: counting modes.** Take a cube of side $L$ and volume $V = L^3$ with periodic boundary conditions. The waves $e^{\mathrm i\vec k\cdot\vec r}$ fit if each component of the wave vector $\vec k$ is a multiple of $2\pi/L$, so each allowed $\vec k$ occupies a volume $8\pi^3/V$. There are two independent polarizations for each $\vec k$. The number of modes with magnitude between $k$ and $k+\dd k$ is

$$
2\cdot\frac{4\pi k^2\,\dd k}{8\pi^3/V} = \frac{V k^2}{\pi^2}\,\dd k = V\,\frac{8\pi\nu^2}{c^3}\,\dd\nu
$$

where the last form uses $k = 2\pi\nu/c$. The shape of the box does not matter when it is much larger than the wavelengths involved.

**Step 2: photons per mode.** A mode with $n$ photons has energy $nh\nu$ above its lowest level. The walls create and absorb photons freely, so the photon number is not conserved and adjusts itself until the [Helmholtz free energy](../../thermodynamics/thermodynamic-potentials/helmholtz-free-energy.md) $F$ is a minimum: $(\partial F/\partial N)_{T,V} = 0$. This derivative is the chemical potential, so $\mu = 0$. With $\varepsilon = h\nu$, the Bose-Einstein distribution gives

$$
\bar n = \frac{1}{e^{h\nu/k_\text{B}T}-1}
$$

**Step 3: the product.** Multiplying modes per unit volume and frequency, $8\pi\nu^2/c^3$, by the energy per photon $h\nu$ and by $\bar n$ gives Planck's law.

**Step 4: the total energy.** Put $x = h\nu/k_\text{B}T$:

$$
u = \int_0^\infty u_\nu\,\dd\nu = \frac{8\pi(k_\text{B}T)^4}{h^3c^3}\int_0^\infty\frac{x^3}{e^x-1}\,\dd x
$$

Expand $\frac{1}{e^x-1} = \sum_{m\ge1}e^{-mx}$. Each term gives $\int_0^\infty x^3e^{-mx}\,\dd x = 6/m^4$, and $\sum_m 1/m^4 = \pi^4/90$, so the integral is $\pi^4/15$. This reproduces $u = aT^4$.

**Step 5: the emitted flux.** The radiation in the box travels equally in all directions. The energy crossing unit area of the hole per unit time from directions within $\dd\Omega$ at angle $\theta$ to the normal is $u\,c\cos\theta\,\dd\Omega/4\pi$. Summing over the outward hemisphere,

$$
M = \frac{uc}{4\pi}\int_0^{2\pi}\dd\varphi\int_0^{\pi/2}\cos\theta\sin\theta\,\dd\theta = \frac{uc}{4\pi}\cdot2\pi\cdot\frac12 = \frac{uc}{4}
$$

## Where the spectrum peaks

As a function of frequency, $u_\nu\propto x^3/(e^x-1)$. Setting the derivative to zero gives $3(1-e^{-x}) = x$, with solution $x = 2.821$, so $\nu_\text{max} = 2.821\,k_\text{B}T/h$, that is $58.79\unit{GHz}$ per kelvin.

Spectra are often plotted against wavelength $\lambda = c/\nu$. The energy in a band is the same however it is labelled, so $B_\lambda = B_\nu\,|\dd\nu/\dd\lambda| = B_\nu\,c/\lambda^2$:

$$
B_\lambda(T) = \frac{2hc^2}{\lambda^5}\,\frac{1}{e^{hc/\lambda k_\text{B}T}-1}
$$

The extra factor moves the maximum. The condition becomes $5(1-e^{-x}) = x$, with solution $x = 4.965$, and gives **Wien's displacement law** $\lambda_\text{max}T = 2.898\times10^{-3}\unit{m\,K}$.

![Left: Planck's spectrum against x = hν/kT, with its peak at x = 2.82; the Rayleigh-Jeans curve (dashed) follows it only for small x and then runs away, while Wien's curve (dotted) follows it for large x. Right: radiance against wavelength at 6000, 5000 and 4000 K; the peak grows and moves to shorter wavelengths as the temperature rises, and lies in or near the shaded visible band](../../../figures/statistical-mechanics/quantum-statistics/planck-spectrum.svg)

## Worked example: the Sun and a warm room

The Sun radiates approximately like a black body at $5772\unit{K}$.

- **Flux:** $M = 5.670\times10^{-8}\times5772^4 = 6.29\times10^7\unit{W/m^2}$, about $63\unit{MW}$ from each square metre.
- **Peak:** $\lambda_\text{max} = 2.898\times10^{-3}/5772 = 502\unit{nm}$, in the green. Integrating Planck's law numerically puts $37\,\%$ of the power between $400$ and $700\unit{nm}$.
- **Photons per mode at $500\unit{nm}$:** $x = hc/\lambda k_\text{B}T = 4.985$, so $\bar n = 0.0069$. Even at the brightest part of the solar spectrum most modes are empty.

For a black surface at $300\unit{K}$ the flux is $459\unit{W/m^2}$ and the peak lies at $9.66\unit{\mu m}$, in the infrared. At $500\unit{nm}$ now $x = 95.9$ and $\bar n\approx2\times10^{-42}$, which is why a room with the lamps off is dark.

## Checks and limits

**Low frequency.** For $h\nu\ll k_\text{B}T$, $e^x-1\approx x$ and $u_\nu\approx8\pi\nu^2k_\text{B}T/c^3$. This is the **Rayleigh-Jeans law**: modes times the classical energy $k_\text{B}T$ per mode given by [equipartition](../../thermodynamics/kinetic-theory-of-gases/equipartition-of-energy.md). The constant $h$ has dropped out, as it must in a classical result. Used at all frequencies, it would give an infinite total energy, the "ultraviolet catastrophe".

**High frequency.** For $h\nu\gg k_\text{B}T$, $u_\nu\approx(8\pi h\nu^3/c^3)\,e^{-h\nu/k_\text{B}T}$, the form proposed by Wien before Planck.

**Dimensions.** $h\nu^3/c^3$ has units $\mathrm{J\,s\cdot s^{-3}/(m^3\,s^{-3})} = \mathrm{J\,s\,m^{-3}}$, energy per volume and frequency.

**Pressure.** A photon of energy $E$ has momentum $E/c$, and the kinetic argument used for a gas gives a pressure $u/3$. At $5772\unit{K}$, $u = 0.84\unit{J/m^3}$ and the pressure is only $0.28\unit{Pa}$; since it grows as $T^4$, it becomes important inside massive stars.

## Common mistakes

- **Converting the peak with $\lambda = c/\nu$.** The two spectra are different densities. For the Sun $\nu_\text{max} = 339\unit{THz}$, which corresponds to $883\unit{nm}$, not to $502\unit{nm}$.
- **Thinking that a black body looks black.** It absorbs everything, but it also emits more thermal radiation than any other body at the same temperature.
- **Using $\sigma T^4$ for any surface.** Real surfaces emit a fraction of it, the emissivity, which may depend on wavelength. The law also describes emission only, not the net exchange with the surroundings.
- **Confusing $u$, $B_\nu$ and $M$.** They differ by factors of $c$, $4\pi$ and $4$.
- **Assuming a fixed number of photons.** Heating the box creates photons: their density is $16\pi\zeta(3)(k_\text{B}T/hc)^3$, with $\zeta(3) = 1.202$, and it grows as $T^3$.

## Connections

Planck presented his formula in October 1900 as an improvement on Wien's, and then derived it by assuming energy elements $h\nu$. The derivation here, from photons as bosons with $\mu = 0$, applies [Bose-Einstein statistics](bose-einstein-statistics.md). The engineering side of the subject, with emissivities and heat exchange, is on the [thermal radiation](../../thermodynamics/temperature-and-heat/thermal-radiation.md) page, and the balance between sunlight and infrared emission sets the temperature of a planet in [Earth's radiative balance](../../geophysics/climate-and-energy/earths-radiative-balance.md). The energy quantum $h\nu$ returns in the *photoelectric effect* and the *Bohr model*, and the same counting applied to sound waves in a crystal gives the *phonon gas*.
