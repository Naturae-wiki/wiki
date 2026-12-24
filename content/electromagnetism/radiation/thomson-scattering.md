---
id: electromagnetism/radiation/thomson-scattering
title: Thomson scattering
summary: Scattering of radiation by a free charge, with its cross section and polarization properties.
prerequisites:
- electromagnetism/radiation/larmor-formula
tags: [electromagnetism, radiation, scattering, cross-section, polarization, free-electron]
aliases: [diffusione Thomson, scattering Thomson]
references:
  - title: "First Determination of the True Mass of Coronal Mass Ejections: A Novel Approach to Using the Two STEREO Viewpoints"
    author: "Robin C. Colaninno, Angelos Vourlidas"
    url: https://arxiv.org/abs/0903.4344
    license: public-domain
    note: "Checked that light of the solar corona is sunlight scattered by electrons through Thomson scattering, with a strength that depends on the angle."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A light wave passes over an electron that is free to move. The electric field of the wave shakes the electron to and fro, at the frequency of the light. A shaken charge is an accelerated charge, so it radiates, at the same frequency and in almost all directions. The energy it sends out was taken from the wave. Seen from outside, a little of the light has been *scattered*: it has left the beam and goes elsewhere, with its colour unchanged.

This is Thomson scattering, named after J. J. Thomson. Two features make it remarkable. The electron, which has no known size, behaves as a target with a definite area. And that area is the same for all light, from radio waves to soft X-rays, as long as the electron is really free and each photon carries little energy.

## What is assumed

A plane wave in vacuum, linearly polarized along the unit vector $\vers e$, travels along $z$ with angular frequency $\omega$. At the electron, which has charge $-e$ and mass $m$, its electric field is $\vec E = E_0\,\vers e\cos\omega t$. We assume that

1. the electron is **free**, or bound so weakly that its natural frequencies are much lower than $\omega$;
2. its speed stays **much less than** $c$;
3. the photon energy $\hbar\omega$ is **much less than** $mc^2 = 511\unit{keV}$, so that the recoil from single photons can be ignored;
4. the force due to the electron's own radiation is negligible.

The second assumption has two uses. It allows the [Larmor formula](larmor-formula.md), and it lets us drop the magnetic force, which is smaller than the electric one by the factor $v/c$, because $B = E/c$ in the wave. It also means that the electron moves much less than a wavelength in one cycle, so the field it feels is the field at a fixed point.

## Differential cross section

**Motion.** Newton's law gives the acceleration directly:

$$
\vec a = -\frac{eE_0}{m}\,\vers e\cos\omega t
$$

The frequency appears only inside the cosine. The *size* of the acceleration does not depend on it, and this is why the final result will not either.

**Radiated power.** Let $\Theta$ be the angle between $\vers e$ and the direction of observation. Put $a^2$ into the angular form of Larmor's formula and average over a period, with $\langle\cos^2\omega t\rangle = \tfrac12$:

$$
\left\langle\frac{\dd P}{\dd\Omega}\right\rangle = \frac{e^2\langle a^2\rangle}{16\pi^2\varepsilon_0c^3}\sin^2\Theta = \frac{e^4E_0^2}{32\pi^2\varepsilon_0m^2c^3}\sin^2\Theta
$$

**Incident intensity.** The mean energy flux of the wave, in $\mathrm{W/m^2}$, is $I = \tfrac12\varepsilon_0cE_0^2$.

**The ratio.** The stronger the wave, the more is scattered, always in proportion. What characterizes the electron is the ratio of scattered power per unit solid angle to incident intensity, the **differential cross section**, an area per steradian:

$$
\frac{\dd\sigma}{\dd\Omega} = \frac{1}{I}\left\langle\frac{\dd P}{\dd\Omega}\right\rangle = \frac{e^4}{16\pi^2\varepsilon_0^2m^2c^4}\sin^2\Theta = r_e^2\sin^2\Theta
$$

where

$$
r_e = \frac{e^2}{4\pi\varepsilon_0mc^2} = 2.818\times10^{-15}\unit m
$$

is the **classical electron radius**. It is the distance at which the electrostatic energy of two elementary charges equals $mc^2$, and is not a measured size of the electron.

## Total cross section

Adding over all directions, with $\int\sin^2\Theta\,\dd\Omega = 8\pi/3$ as for Larmor's formula,

$$
\sigma_T = \frac{8\pi}{3}\,r_e^2 = 6.652\times10^{-29}\unit{m^2}
$$

This is the **Thomson cross section**. A wave of intensity $I$ loses the power $\sigma_TI$ to each electron, as if the electron were an opaque disc of that area. In a gas with $n_e$ free electrons per unit volume that scatter independently, a beam weakens as $e^{-n_e\sigma_Tx}$ along its path $x$. Light travels on average the distance $1/n_e\sigma_T$ before being scattered.

## Unpolarized light, and how it becomes polarized

Sunlight has no preferred $\vers e$. Let $\theta$ be the **scattering angle**, between the incident direction and the outgoing one. These two directions define the scattering plane. Unpolarized light is an equal mixture, without fixed phase relation, of two linear polarizations; choose them as follows.

- **Perpendicular to the scattering plane.** The outgoing direction is always at right angles to $\vers e$: $\Theta = 90^\circ$ and $\dd\sigma/\dd\Omega = r_e^2$ at every $\theta$.
- **In the scattering plane.** Now $\Theta = 90^\circ - \theta$ (up to a sign), so $\sin^2\Theta = \cos^2\theta$ and $\dd\sigma/\dd\Omega = r_e^2\cos^2\theta$.

Each carries half the intensity, hence

$$
\left(\frac{\dd\sigma}{\dd\Omega}\right)_\text{unpol} = \frac{r_e^2}{2}\,(1 + \cos^2\theta)
$$

Integrating, $\frac{r_e^2}{2}\,2\pi\int_{-1}^1(1 + u^2)\,\dd u = \pi r_e^2\cdot\frac83$, the same $\sigma_T$. Forward and backward scattering are equally strong, and at $90^\circ$ there is half as much.

The two parts leave with different strengths, so the scattered light is **partially polarized**, perpendicular to the scattering plane. Its degree of polarization is the difference of the two intensities over their sum:

$$
\Pi = \frac{1 - \cos^2\theta}{1 + \cos^2\theta}
$$

At $\theta = 90^\circ$ this is 1: the light is completely polarized. The reason is simple. The electron can only move across the incident beam, and seen from the side, the part of its motion along the line of sight radiates nothing towards us. Nothing is left but motion along a single line.

![Left: an unpolarized beam travels to the right and shakes an electron up and down and across the page. An observer above the beam, at 90 degrees, receives only the wave made by the motion across the page. Right: differential cross section in units of the classical electron radius squared against scattering angle, for incident light polarized perpendicular to the scattering plane (dashed), in the plane (dotted) and unpolarized (solid)](../../../figures/electromagnetism/radiation/thomson-geometry-and-angles.svg)

## The push of the light

The wave travels along $z$ and brings the momentum $I/c$ per unit area and time. The scattered light carries away none on balance, since the pattern is the same in opposite directions. The momentum of the light removed from the beam therefore stays with the electron, as a mean force along the beam:

$$
\langle F\rangle = \frac{\sigma_TI}{c}
$$

The motion computed above seems to give no such force: without damping, $v$ is a quarter of a cycle out of step with $B$ and $\langle\vec v\times\vec B\rangle = 0$. The small lag produced by the electron's *radiation reaction*, neglected in the fourth assumption, supplies it.

## Worked examples

**An electron in sunlight.** Above the atmosphere $I = 1361\unit{W/m^2}$. Treat it as one wave of $500\unit{nm}$, so $E_0 = 1.01\unit{kV/m}$ and $\omega = 3.77\times10^{15}\unit{rad/s}$. The acceleration amplitude is $eE_0/m = 1.78\times10^{14}\unit{m/s^2}$, but the electron moves only $eE_0/m\omega^2 = 1.3\times10^{-17}\unit m$ and reaches $1.6\times10^{-10}c$. The second assumption is safe. The scattered power is $\sigma_TI = 9.1\times10^{-26}\unit W$. In photons of $2.48\unit{eV}$ that is $2.3\times10^{-7}$ a second, or one in about 50 days.

**A transparent gas.** The Sun's corona, taken as $n_e = 10^{15}\unit{m^{-3}}$ over a path of $10^8\unit m$ (rounded values for its inner part), scatters the fraction $n_e\sigma_Tx = 7\times10^{-6}$ of the light crossing it. That faint, polarized glow is part of what shows round the Sun in a total eclipse.

**When it fails: a strong laser.** For $\lambda = 800\unit{nm}$ and $I = 10^{22}\unit{W/m^2}$, the formula gives the maximum speed $eE_0/m\omega = 0.68c$. The magnetic force is no longer small and the motion must be treated relativistically.

## Checks and limiting cases

- **Dimensions.** $e^2/4\pi\varepsilon_0$ is an energy times a length, so $r_e$ is a length and $\sigma_T$ an area.
- **Heavy charges.** $r_e \propto 1/m$ and $\sigma_T \propto 1/m^2$. A proton scatters $1836^2 = 3.4\times10^6$ times less. In ionized matter only the electrons count.
- **Sign of the charge.** The result contains $e^4$: a positron scatters exactly like an electron.
- **Along the polarization.** $\Theta = 0$ gives zero, as for any oscillating charge.

## Common mistakes and limits

- **Confusing the two angles.** $\Theta$ starts from the electric field, $\theta$ from the beam. $\sin^2\Theta$ is for polarized light, $\tfrac12(1 + \cos^2\theta)$ for unpolarized.
- **Applying it to bound electrons in visible light.** In air or glass the natural frequencies lie *above* that of the light. The electron is held back by its atom, and one finds the $1/\lambda^4$ law of *Rayleigh scattering* instead.
- **Applying it to hard X-rays.** When $\hbar\omega$ is not small compared with $mc^2$, the electron recoils, the scattered photon has less energy and the cross section falls. This is *Compton scattering*. The first correction to $\sigma_T$ is the factor $1 - 2\hbar\omega/mc^2$, about $4\%$ at $10\unit{keV}$.
- **Always adding intensities.** $N$ electrons at random positions many wavelengths apart scatter $N$ times the power of one, away from the forward direction. $N$ electrons packed within much less than a wavelength move together and scatter $N^2$ times. In a plasma this depends on the wavelength and the angle.

## Connections

The page feeds the [Larmor formula](larmor-formula.md) with the acceleration produced by a light wave, whose energy flux comes from [Poynting's theorem](../maxwells-equations/poynting-theorem.md). The degree of polarization can be measured with the filters of [polarization of light](../../optics/wave-optics/polarization-of-light.md). The same calculation with a spring that binds the electron gives *Rayleigh scattering* at low frequency. Thomson scattering helps to make ionized gas opaque inside stars and in the early Universe, and light scattered by a laboratory plasma tells its density and temperature.
