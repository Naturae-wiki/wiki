---
id: condensed-matter-physics/optical-and-dielectric-properties/plasmons
title: Plasmons
summary: Quantized collective oscillations of the electron density in a metal, setting its plasma frequency and optical reflectivity.
prerequisites:
  - condensed-matter-physics/optical-and-dielectric-properties/dielectric-function
tags: [condensed-matter, plasma-frequency, collective-excitations, metals, optical-properties]
aliases: [plasmoni, plasmone]
references:
  - title: "Plasmon"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Plasmon
    license: CC-BY-SA-4.0
    note: "Checked the 1952 proposal by Pines and Bohm, reflection below the plasma frequency, and the role of interband transitions in gold and copper."
  - title: "refractiveindex.info database: aluminium (Rakić 1995)"
    author: M. N. Polyanskiy and contributors
    url: https://github.com/polyanskiy/refractiveindex.info-database/blob/main/database/data/main/Al/nk/Rakic.yml
    license: CC0-1.0
    note: "Values of n and kappa of aluminium used in the figure, the peak of the loss function and the reflectivities."
  - title: "refractiveindex.info database: silver (Johnson and Christy 1972)"
    author: M. N. Polyanskiy and contributors
    url: https://github.com/polyanskiy/refractiveindex.info-database/blob/main/database/data/main/Ag/nk/Johnson.yml
    license: CC0-1.0
    note: "Values of n and kappa of silver used in the figure and for the loss peak at 3.9 eV."
  - title: "Intrinsic and extrinsic plasmons in the hard x-ray photoelectron spectra of nearly free electron metals"
    author: M. Balal, S. Sarkar, P. Bhakuni, A. Gloskovskii, A. Chakrabarti, S. R. Barman
    url: https://arxiv.org/abs/2404.16620
    license: CC-BY-4.0
    note: "Measured bulk plasmon energies of Al (15.3 eV) and Mg (10.6 eV) and surface plasmon of Mg (7.5 eV)."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Aluminium reflects visible light, and ultraviolet light too, but for photons above about $15\unit{eV}$ it becomes transparent. A fast electron shot through an aluminium foil often loses about $15\unit{eV}$, sometimes twice or three times that amount. Both facts have the same origin. The conduction electrons of a metal can oscillate all together, at a frequency set by their density, and the energy of this motion comes in steps. One step is a **plasmon**.

## The idea in words

A metal is a gas of mobile electrons in a fixed background of positive ions. Pull all the electrons slightly to one side. One face of the metal becomes negative and the other positive, and the field between them pulls the electrons back. They pass the neutral position, overshoot, and swing back and forth.

The motion is **collective**. The restoring force on each electron comes from the displacement of all the others, through the long range of the electric force. The more electrons there are, the stronger the pull and the faster the swing. In ordinary metals the energy of one quantum is several electronvolts, far more than heat can supply.

## Precise statement

Oscillating quantities are written with $e^{-\mathrm i\omega t}$, as on the page on the [dielectric function](dielectric-function.md), so that $\varepsilon''>0$ means absorption. For $\mathcal N$ free electrons per unit volume, of charge $-e$ and mass $m_e$, the **plasma frequency** is

$$
\omega_p = \sqrt{\frac{\mathcal Ne^2}{\varepsilon_0m_e}}
$$

with $\varepsilon_0$ the vacuum permittivity and $\omega_p$ in $\mathrm{rad/s}$. A plasmon of long wavelength has the energy $\hbar\omega_p$. If collisions are neglected, the dielectric function at long wavelength is

$$
\varepsilon(\omega) = 1-\frac{\omega_p^2}{\omega^2}
$$

It is negative below $\omega_p$, zero at $\omega_p$ and positive above. In general, plasmons of the bulk are found where $\varepsilon(q,\omega) = 0$, with $q$ the wave vector.

## Derivation

**Restoring force.** Displace all electrons of a slab by $x$ along its normal. A layer of charge $-\mathcal Nex$ per unit area appears on one face, and $+\mathcal Nex$ is left bare on the other. Between them the field is $E = \mathcal Nex/\varepsilon_0$, pointing along the displacement. Each electron feels the force $-eE$:

$$
m_e\ddot x = -\frac{\mathcal Ne^2}{\varepsilon_0}\,x
$$

This is a [harmonic oscillator](../../mechanics/oscillations/harmonic-oscillator.md) of frequency $\omega_p$.

**The same result from $\varepsilon$.** A free electron obeys $m_e\ddot x = -eE$. With $e^{-\mathrm i\omega t}$ this gives $x = eE/(m_e\omega^2)$, and the dipole moment per unit volume $P = -\mathcal Nex$ leads to the formula for $\varepsilon$ above. Now look for an oscillation with no external charge, so that $\nabla\cdot\vec D = 0$. For a **longitudinal** wave, with $\vec E$ parallel to $\vec q$, this means $\varepsilon_0\varepsilon\,\mathrm i\vec q\cdot\vec E = 0$. A field can exist without external charges only if $\varepsilon = 0$, that is, at $\omega = \omega_p$.

**Transverse waves.** Light has $\vec E$ perpendicular to its wave vector $\vec k$, and $\nabla\cdot\vec D = 0$ holds automatically. It obeys $c^2k^2 = \omega^2\varepsilon(\omega)$, so

$$
\omega^2 = \omega_p^2+c^2k^2
$$

Above $\omega_p$ the wave travels through the metal. Below $\omega_p$, $k = \mathrm i\sqrt{\omega_p^2-\omega^2}/c$ is imaginary. The field dies out inside the metal over the length $c/\sqrt{\omega_p^2-\omega^2}$. With no collisions nothing is absorbed, so all the light is reflected.

**Short wavelengths.** Electrons move, at speeds up to the Fermi velocity $v_F$. An electron with velocity $\vec v$ feels a wave at the shifted frequency $\omega-\vec q\cdot\vec v$, so its contribution contains $1/(\omega-\vec q\cdot\vec v)^2$ in place of $1/\omega^2$. For small $q$ we expand and average over the Fermi sphere, where the mean of $\vec q\cdot\vec v$ is zero:

$$
\left\langle\frac1{(\omega-\vec q\cdot\vec v)^2}\right\rangle\simeq\frac1{\omega^2}\left(1+\frac{3\langle(\vec q\cdot\vec v)^2\rangle}{\omega^2}\right),\qquad\langle(\vec q\cdot\vec v)^2\rangle = \frac{q^2\langle v^2\rangle}3 = \frac{q^2v_F^2}5
$$

The mean of $v^2$ is $\tfrac35v_F^2$, as for the energy of the [free Fermi gas](../electrons-in-solids/free-fermi-gas.md). Setting $\varepsilon = 0$ and replacing $\omega$ by $\omega_p$ in the small term,

$$
\omega^2\simeq\omega_p^2+\tfrac35v_F^2q^2
$$

The same argument with thermal speeds gives the [Langmuir waves](../../plasma-physics/waves-and-instabilities/langmuir-waves.md) of a hot plasma. This calculation keeps the average field of the electrons and leaves out the remaining correlations between them.

**The quantum.** Each long-wavelength mode is a harmonic oscillator, so its energy changes in steps of $\hbar\omega$. David Pines and David Bohm proposed this description of the electron gas in a metal in 1952.

## Worked example: aluminium

Aluminium has three conduction electrons per atom and $\mathcal N = 1.81\times10^{29}\unit{m^{-3}}$. Then

$$
\omega_p = \sqrt{\frac{1.81\times10^{29}\times(1.602\times10^{-19})^2}{8.854\times10^{-12}\times9.109\times10^{-31}}}\unit{rad/s} = 2.40\times10^{16}\unit{rad/s},\qquad\hbar\omega_p = 15.8\unit{eV}
$$

A photon of this energy has a wavelength of $79\unit{nm}$, in the extreme ultraviolet. Well below $\omega_p$, light enters the metal only to a depth of about $c/\omega_p = 12.5\unit{nm}$.

**Comparison.** A fast electron passing through a solid loses energy $\hbar\omega$ with a probability proportional to the **loss function** $\mathrm{Im}[-1/\varepsilon(\omega)]$, which peaks where $\varepsilon$ is close to zero. Optical data for aluminium give a peak at $15.0\unit{eV}$ with a width of about $0.5\unit{eV}$. Photoelectron spectra show losses at multiples of $15.3\unit{eV}$. The free-electron value is right to about $5\,\%$, with no adjustable constant. For magnesium, with two electrons per atom, the formula gives $10.9\unit{eV}$ and the experiment $10.6\unit{eV}$.

![Left: reflectivity at normal incidence of aluminium, solid, and silver, dashed, from measured optical constants, and of a free-electron gas without collisions, dotted. Each metal loses most of its reflectivity near its plasmon energy. Right: the energy-loss function has a peak at that energy, 15.0 eV for aluminium and 3.9 eV for silver, whose curve is multiplied by ten](../../../figures/condensed-matter-physics/optical-and-dielectric-properties/metal-reflectivity-and-loss.svg)

**Reflectivity.** Measured aluminium reflects $92$ to $93\,\%$ between $4$ and $10\unit{eV}$, $55\,\%$ at $15\unit{eV}$ and $7\,\%$ at $18\unit{eV}$. It does not reach $100\,\%$ because electrons are scattered and because some light lifts electrons between bands. The dip at $1.5\unit{eV}$ is caused by such an interband transition.

**Heat.** At $300\unit K$ the thermal energy $k_\text{B}T$, with $k_\text{B}$ the Boltzmann constant, is $0.026\unit{eV}$. The mean number of thermal plasmons in a mode is about $e^{-15.8/0.026}\sim10^{-265}$. Plasmons must be excited by fast particles or by light.

## Bound electrons shift the plasmon

In silver one conduction electron per atom gives $\hbar\omega_p = 9.0\unit{eV}$, but the loss peak is at $3.9\unit{eV}$. The electrons of the filled $d$ bands are not free, yet they are polarized by the field and weaken it. If they add a roughly constant amount to the dielectric function,

$$
\varepsilon(\omega) = \varepsilon_b-\frac{\omega_p^2}{\omega^2}\qquad\Rightarrow\qquad\varepsilon = 0\ \text{ at }\ \omega = \frac{\omega_p}{\sqrt{\varepsilon_b}}
$$

where $\varepsilon_b$ is the background value. Silver's real part vanishes at $3.8\unit{eV}$, which requires $\varepsilon_b = (9.0/3.8)^2 = 5.6$.

The same formula, with the effective mass of the band in place of $m_e$, describes doped semiconductors. In gallium arsenide with $5\times10^{24}\unit{m^{-3}}$ conduction electrons, mass $0.067\,m_e$ and $\varepsilon_b = 10.9$, the plasmon has only about $0.10\unit{eV}$, corresponding to infrared light of $13\unit{\mu m}$. The position of this *plasma edge* is used to measure the density of carriers.

## Plasmons at a surface

A charge oscillation can also be bound to the surface of a metal. Its potential falls off as $e^{-q|z|}$ on both sides of the surface $z = 0$. The normal component of the field then has opposite signs on the two sides, and continuity of the normal component of $\vec D$ requires $\varepsilon(\omega) = -1$ if the outside is vacuum. For free electrons this gives

$$
\omega_s = \frac{\omega_p}{\sqrt2}
$$

In magnesium the measured bulk value of $10.6\unit{eV}$ predicts $7.5\unit{eV}$, and a surface plasmon is observed at $7.5\unit{eV}$. The derivation neglects retardation, so it holds for $q\gg\omega/c$. At smaller $q$ the surface plasmon mixes with light.

## Checks

**Dimensions.** $e^2/\varepsilon_0$ has units $\mathrm{J\,m} = \mathrm{kg\,m^3\,s^{-2}}$. Multiplied by $\mathcal N/m_e$ it gives $\mathrm{s^{-2}}$.

**High frequency.** For $\omega\gg\omega_p$, $\varepsilon\to1$ and light travels as in vacuum.

**Where the plasmon ends.** The energy $\hbar\omega(q)$ grows slowly with $q$. A single electron at the Fermi surface can absorb a wave vector $q$ and gain up to $\hbar^2q^2/2m_e+\hbar v_Fq$. When the two energies are equal, the plasmon can hand all its energy to one electron and quickly decays. In aluminium, with $v_F = 2.0\times10^6\unit{m/s}$, this happens at $q\approx1.1\times10^{10}\unit{m^{-1}}$, a wavelength of $0.57\unit{nm}$. At shorter wavelengths the electrons no longer act together.

## Common mistakes and limits

- **Expecting light to excite a bulk plasmon directly.** Light is transverse and the plasmon longitudinal. In a uniform metal and at normal incidence they do not couple, although both are governed by the same $\omega_p$.
- **Confusing the plasmon with an excited electron.** No single electron carries the $15\unit{eV}$. It belongs to the collective motion.
- **Using the free-electron formula for every metal.** It fails badly for silver, and in transition metals the $d$ electrons cannot be divided simply into free and bound.
- **Explaining the colour of gold by its plasma frequency.** The yellow of gold and the red of copper come from interband transitions that absorb blue and green light.
- **Forgetting damping.** With scattering, $\varepsilon$ never vanishes at a real frequency. The plasmon has a finite lifetime, and the loss peak a width.

## Connections

The page applies the [dielectric function](dielectric-function.md) to free electrons. *Polaritons* treats the mixing of light with other excitations and uses the same condition $\varepsilon = 0$ for longitudinal lattice vibrations. The *random phase approximation* derives $\varepsilon(q,\omega)$ of the electron gas systematically, including the decay of the plasmon into single electrons.
