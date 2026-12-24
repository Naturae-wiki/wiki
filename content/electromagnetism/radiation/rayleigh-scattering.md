---
id: electromagnetism/radiation/rayleigh-scattering
title: Rayleigh scattering
summary: Scattering of light by particles much smaller than the wavelength, with intensity growing as the inverse fourth power of wavelength.
prerequisites:
- electromagnetism/radiation/oscillating-dipole-radiation
- electromagnetism/fields-in-matter/polarization
tags: [electromagnetism, radiation, scattering, polarizability, atmosphere, blue-sky]
aliases: [diffusione di Rayleigh, scattering di Rayleigh]
references:
  - title: "Rayleigh scattering"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Rayleigh_scattering"
    license: "CC-BY-SA-4.0"
    note: "Inverse fourth power of wavelength, sixth power of size, size condition, fluctuations, losses in fibres; nitrogen cross section 5.1e-31 m² at 532 nm, in line with the value for air."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Look at the sky away from the Sun. The light you see did not come from there: it was on its way to somewhere else and the air turned some of it towards you. The turning is done by single molecules. The electric field of the light pulls the electrons of a molecule one way and then the other, the molecule becomes an oscillating dipole, and an oscillating dipole radiates in nearly all directions.

This is **Rayleigh scattering**, worked out by Lord Rayleigh in the late nineteenth century. It applies to any object much smaller than the wavelength: a molecule in air, a fine speck in water, a tiny irregularity frozen into glass. Its signature is a strong preference for short wavelengths. Halve the wavelength and sixteen times as much is scattered.

## Setting

A plane wave in vacuum has wavelength $\lambda$, angular frequency $\omega$, wavenumber $k = \omega/c = 2\pi/\lambda$, and linearly polarized electric field of amplitude $E_0$. It meets a neutral particle of size $a$. We assume that

1. $a \ll \lambda$, so that at each instant the particle feels a uniform field;
2. the response is linear and equal in all directions: the induced [dipole moment](../electrostatics-in-vacuum/electric-dipole.md) is $\vec p = \alpha\vec E$, where $\alpha$, in $\mathrm{C\,m^2/V}$, is the **polarizability**;
3. $\omega$ is far below the natural frequencies of the particle, so $\alpha$ is real and keeps nearly its static value.

The third assumption holds for the electrons of nitrogen and oxygen in visible light, because their main resonances are in the ultraviolet.

## The cross section

The particle is a dipole of amplitude $p_0 = \alpha E_0$ swinging at the frequency of the light. The page on [dipole radiation](oscillating-dipole-radiation.md) gives its mean power,

$$
\langle P\rangle = \frac{p_0^2\omega^4}{12\pi\varepsilon_0c^3} = \frac{\alpha^2E_0^2\omega^4}{12\pi\varepsilon_0c^3}
$$

The incident wave brings the mean energy flux $I = \tfrac12\varepsilon_0cE_0^2$, in $\mathrm{W/m^2}$. The ratio is an area, the **scattering cross section**: the size of the piece of beam whose energy is scattered.

$$
\sigma = \frac{\langle P\rangle}{I} = \frac{\alpha^2\omega^4}{6\pi\varepsilon_0^2c^4} = \frac{8\pi}{3}\left(\frac{\alpha}{4\pi\varepsilon_0}\right)^2k^4
$$

The last form is the one to remember. The quantity $\alpha/4\pi\varepsilon_0$ is a volume, usually of the order of the particle's own or smaller. Its square times $k^4$ is an area. If $\alpha$ does not change with frequency, then

$$
\sigma \propto \frac{1}{\lambda^4}
$$

The fourth power has a plain origin. The radiated field is proportional to the *acceleration* of the charges, which is $\omega^2$ times their displacement. Power goes as the square of the field.

**Pattern and polarization.** For polarized light the scattered intensity goes as $\sin^2\Theta$, where $\Theta$ is the angle from the incident electric field. For unpolarized light, let $\theta$ be the angle between the incident and outgoing directions. Half of the light has its field perpendicular to the plane of these two directions, with $\Theta = 90^\circ$. The other half has it in that plane, with $\sin^2\Theta = \cos^2\theta$. The average is

$$
\frac{\dd\sigma}{\dd\Omega} = \frac{3\sigma}{16\pi}\,(1 + \cos^2\theta)
$$

whose integral over all directions is $\sigma$. The two halves have become unequal, so the scattered light is partially polarized, completely so at $\theta = 90^\circ$.

## Two kinds of particle

**A small sphere.** A uniformly [polarized](../fields-in-matter/polarization.md) sphere has the internal field $-\vec P/3\varepsilon_0$ due to its bound charges. For a sphere of radius $a$ and relative permittivity $\varepsilon_r = n^2$ in vacuum, $\vec P = \varepsilon_0(n^2 - 1)\vec E_\text{in}$ and $\vec E_\text{in} = \vec E - \vec P/3\varepsilon_0$. Eliminating $\vec E_\text{in}$,

$$
\vec P = 3\varepsilon_0\,\frac{n^2 - 1}{n^2 + 2}\,\vec E,\qquad \frac{\alpha}{4\pi\varepsilon_0} = a^3\,\frac{n^2 - 1}{n^2 + 2}
$$

since $\vec p = \tfrac43\pi a^3\vec P$. Therefore

$$
\sigma = \frac{8\pi}{3}\,k^4a^6\left(\frac{n^2 - 1}{n^2 + 2}\right)^2
$$

The *sixth* power of the radius appears because all parts of the particle radiate in step: twice the volume gives four times the power.

**A molecule of a gas.** Its polarizability can be read from the refractive index $n$ of the gas. With $N$ molecules per unit volume and $n - 1 \ll 1$, each feels nearly the average field, and $P = N\alpha E = \varepsilon_0(n^2 - 1)E$. Since $n^2 - 1 \approx 2(n - 1)$,

$$
\frac{\alpha}{4\pi\varepsilon_0} = \frac{n - 1}{2\pi N},\qquad \sigma = \frac{32\pi^3(n - 1)^2}{3N^2\lambda^4}
$$

A macroscopic measurement, how much a gas bends light, thus tells how brightly it glows from the side. It also contains $N$, and was once used to count molecules.

## Why the molecules don't cancel each other

A cube of air one wavelength ($500\unit{nm}$) on a side holds some three million molecules. Their waves overlap, so why may we add powers rather than fields?

Divide the gas into cells much smaller than $\lambda$. If every cell held exactly the same number of molecules, then for each cell there would be another whose wave arrives in opposition, in every direction but straight ahead. Nothing would be scattered sideways. In a gas the number $M$ in a cell fluctuates. For molecules placed independently, the variance of $M$ equals its mean, $\langle(\Delta M)^2\rangle = \langle M\rangle$. The uniform part cancels. The deviations of different cells are independent, so the powers they scatter add, and each is proportional to $\langle(\Delta M)^2\rangle = \langle M\rangle$. The total is the number of molecules times the power of one, just as if each acted alone.

So a gas scatters because it is irregular. In a liquid or a good crystal, neighbours keep their distances, fluctuations are much smaller, and the scattering per molecule is far weaker. Straight ahead all the waves do stay in step; their sum with the incident wave gives the refractive index.

A beam crossing the gas loses the fraction $N\sigma\,\dd x$ of its intensity in each length $\dd x$. Hence

$$
I(x) = I_0\,e^{-N\sigma x}
$$

provided light scattered twice does not come back into the beam.

## Worked example: clean air

At $15\,^\circ\mathrm C$ and $101\,325\unit{Pa}$, $N = 2.55\times10^{25}\unit{m^{-3}}$ and $n - 1 = 2.79\times10^{-4}$ for green light. Then $\alpha/4\pi\varepsilon_0 = 1.74\times10^{-30}\unit{m^3}$, the cube of $0.12\unit{nm}$: the size of a molecule. At $500\unit{nm}$

$$
\sigma = \frac{32\pi^3\,(2.79\times10^{-4})^2}{3\,(2.55\times10^{25})^2\,(5.00\times10^{-7})^4}\unit{m^2} = 6.3\times10^{-31}\unit{m^2}
$$

Light of this colour would travel $1/N\sigma = 62\unit{km}$ in sea-level air before weakening by a factor $e$. We neglect here that air molecules are not perfectly isotropic, which raises $\sigma$ by about $5\%$, and that $n$ depends slightly on $\lambda$.

**The whole atmosphere.** The weight of the air column equals the pressure, so above each square metre there are $101\,325/(9.81\times4.81\times10^{-26}) = 2.15\times10^{29}$ molecules, each of mean mass $4.81\times10^{-26}\unit{kg}$. Light from an overhead Sun crosses them once. When the Sun is on the horizon the path holds about 38 times as many. The transmitted fraction is $e^{-\sigma\times\text{column}}$:

| wavelength | overhead | on the horizon |
|---|---|---|
| $450\unit{nm}$ (blue) | $0.81$ | $0.0004$ |
| $550\unit{nm}$ (green) | $0.91$ | $0.029$ |
| $650\unit{nm}$ (red) | $0.95$ | $0.16$ |

At noon a fifth of the blue is removed and only a twentieth of the red. The light taken out of the beam is the blue sky. At sunset almost nothing but red comes through.

![Left: sunlight reaches an observer through a thin layer of air when the Sun is overhead and through a much longer path when it is low (the thickness of the layer is exaggerated). Right: computed share of light that crosses clean air without being scattered, against wavelength, with the Sun overhead (solid) and on the horizon (dashed)](../../../figures/electromagnetism/radiation/rayleigh-atmosphere-paths.svg)

**Why not a violet sky?** The $1/\lambda^4$ law favours violet over blue. But sunlight contains less violet, some of it is removed high up, and the eye is less sensitive to it. The mixture that arrives looks to us like pale blue.

## Checks and limiting cases

- **Dimensions.** $\alpha/4\pi\varepsilon_0$: $\mathrm{(C\,m^2/V)/(C/(V\,m))} = \mathrm{m^3}$. Squared and multiplied by $k^4$ it is $\mathrm{m^6\,m^{-4}} = \mathrm{m^2}$.
- **Matched particle.** If $n = 1$, the particle does not differ from its surroundings and $\sigma = 0$.
- **Long waves.** $\sigma \to 0$ as $\lambda \to \infty$. Clean air is no obstacle for radio.
- **Free electron.** An electron without a spring obeys $m\ddot x = -eE$, so $x_0 = eE_0/m\omega^2$ and $|\alpha| = e^2/m\omega^2$. The $\omega^4$ cancels and $\sigma = \frac{8\pi}{3}(e^2/4\pi\varepsilon_0mc^2)^2$, the constant cross section of *Thomson scattering*. Compared with it, the molecule at $500\unit{nm}$ scatters about 100 times less: its electrons are held back.

## Common mistakes and limits

- **Explaining white clouds in this way.** Cloud droplets are larger than the wavelength. They scatter all colours nearly equally, and need the full theory of *Mie scattering*. The formulas here require roughly $ka \lesssim 0.3$.
- **Saying that blue light is absorbed.** The energy is not kept by the molecule; it is sent elsewhere with the same frequency.
- **Blaming dust.** Clean air alone makes the blue. Dust and haze whiten it.
- **Expecting perfect polarization at $90^\circ$ from the Sun.** Light scattered more than once, light reflected by the ground and the anisotropy of molecules reduce it.
- **Using the law near a resonance.** There $\alpha$ changes quickly with frequency and has a part out of phase with the field, and $\sigma$ becomes very large.

## Connections

The page joins the power of an [oscillating dipole](oscillating-dipole-radiation.md) with the response of matter described by [polarization](../fields-in-matter/polarization.md). The frequency dependence of $\alpha$, constant here, is calculated in the *Lorentz oscillator model*, which contains Rayleigh scattering, resonance and *Thomson scattering* as its three regimes. In glass fibres, scattering by frozen density fluctuations sets a lower limit to the losses at short wavelengths. The polarization of skylight can be seen through the filters of [polarization of light](../../optics/wave-optics/polarization-of-light.md).
