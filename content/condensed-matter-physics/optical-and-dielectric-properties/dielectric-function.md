---
id: condensed-matter-physics/optical-and-dielectric-properties/dielectric-function
title: Dielectric function
summary: The frequency- and wave-vector-dependent response of a solid to electromagnetic fields, linking to refractive index and absorption.
prerequisites:
  - condensed-matter-physics/electrons-in-solids/metals-insulators-and-semiconductors
tags: [condensed-matter, optical-properties, permittivity, refractive-index, absorption]
aliases: [funzione dielettrica, permittività complessa]
references:
  - title: "Permittivity"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Permittivity
    license: CC-BY-SA-4.0
    note: "Checked that with time dependence exp(-iωt) a positive imaginary part means absorption, and the link with causality."
  - title: "refractiveindex.info database: silicon (Green 2008)"
    author: M. N. Polyanskiy and contributors
    url: https://github.com/polyanskiy/refractiveindex.info-database/blob/main/database/data/main/Si/nk/Green-2008.yml
    license: CC0-1.0
    note: "Values of n and kappa of silicon at 300 K from 0.25 to 1.45 μm, used in the figure, the table and the Kramers-Kronig check."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A silicon wafer looks like a dark mirror, yet an infrared camera sees through it. Glass is transparent, and copper is not. All of these facts are contained in one complex function of frequency, the **dielectric function** $\varepsilon(\omega)$, which says how strongly the charges in a solid respond to an electric field. This page defines it, connects it with what an optical experiment measures, and shows how the energy bands of a solid determine it.

## The idea in words

An electric field pushes the electrons of a solid one way and the nuclei the other. The displaced charges create a field of their own, which adds to the first. The dielectric function summarizes this reaction in a single number for each frequency.

The number is complex because the charges do not answer instantly. Think of pushing a child on a swing. Far below the natural frequency the swing follows the push. Far above it, it hardly moves, and in the opposite direction. Near resonance it lags by a quarter period and absorbs energy at every push. The part of the response in step with the field bends and slows light. The part that lags absorbs it.

## Precise statement and sign convention

We write every oscillating quantity as the real part of a complex amplitude times $e^{-\mathrm i\omega t}$, for example $\vec E(t) = \mathrm{Re}(\vec E_0e^{-\mathrm i\omega t})$. This is the convention of the pages on *Linear response* and on the [Kramers-Kronig relations](../../analysis/complex-analysis/kramers-kronig-relations.md). Here $\omega$ is the angular frequency.

Let $\vec P$ be the electric dipole moment per unit volume. In a weak field it is proportional to the field, with the dimensionless **susceptibility** $\chi$:

$$
\vec P = \varepsilon_0\,\chi(\omega)\,\vec E,\qquad
\vec D = \varepsilon_0\vec E+\vec P = \varepsilon_0\,\varepsilon(\omega)\,\vec E,\qquad
\varepsilon(\omega) = 1+\chi(\omega) = \varepsilon'(\omega)+\mathrm i\,\varepsilon''(\omega)
$$

Here $\varepsilon_0$ is the vacuum permittivity and $\vec E$ the average field inside the solid. The function $\varepsilon$ is dimensionless. We take it as a scalar, which is correct for cubic crystals; in others it is a tensor.

The field may also vary in space, as $e^{\mathrm i\vec q\cdot\vec r}$, and then $\varepsilon$ depends on the wave vector $\vec q$ too. Visible light has $q\sim10^7\unit{m^{-1}}$, about a thousand times less than the size of the Brillouin zone, so for optics we set $q = 0$.

**Conductivity.** The current of the bound and free charges together is $\vec\jmath = \partial\vec P/\partial t = -\mathrm i\omega\vec P$. If we call $\sigma = \jmath/E$ the conductivity, then

$$
\varepsilon(\omega) = 1+\frac{\mathrm i\,\sigma(\omega)}{\varepsilon_0\omega}
$$

A solid with a finite conductivity $\sigma_0$ at zero frequency therefore has $\varepsilon''\to\sigma_0/\varepsilon_0\omega$, which grows without limit as $\omega\to0$.

## From the dielectric function to optics

**Refractive index.** For a transverse wave $e^{\mathrm i(kz-\omega t)}$ in a non-magnetic solid, Maxwell's equations give $kE = \omega B$ and $kB = \omega\varepsilon E/c^2$, with $c$ the speed of light in vacuum. Hence

$$
k = \frac\omega c\,N,\qquad N = n+\mathrm i\kappa = \sqrt{\varepsilon},\qquad
\varepsilon' = n^2-\kappa^2,\quad\varepsilon'' = 2n\kappa
$$

The real part $n$ is the **refractive index** and $\kappa\ge0$ the **extinction coefficient**.

**Absorption.** The field contains the factor $e^{-\omega\kappa z/c}$. The intensity is proportional to its square and decays as $e^{-\alpha z}$, with the **absorption coefficient**

$$
\alpha = \frac{2\omega\kappa}c = \frac{\omega\,\varepsilon''}{n\,c}
$$

**Reflection.** At normal incidence on a flat surface, let the incident, reflected and transmitted fields be $1$, $r$ and $t$. Continuity of $E$ gives $1+r = t$. Continuity of $B$, which is proportional to $N$ times $E$ and reversed for the wave going back, gives $1-r = Nt$. The reflected fraction of the intensity is

$$
R = |r|^2 = \left|\frac{1-N}{1+N}\right|^2 = \frac{(n-1)^2+\kappa^2}{(n+1)^2+\kappa^2}
$$

**Heating.** The power absorbed per unit volume is the period average of $\vec E\cdot\partial\vec P/\partial t$, which is $\tfrac12\varepsilon_0\,\omega\,\varepsilon''(\omega)|E_0|^2$. In thermal equilibrium a solid cannot give out net energy, so $\varepsilon''\ge0$ for $\omega>0$.

## Where the dielectric function comes from

**One oscillator.** Take $\mathcal N$ electrons per unit volume, each of charge $-e$ and mass $m_e$, bound by a spring of natural frequency $\omega_0$ with damping rate $\gamma$. The displacement obeys $m_e(\ddot x+\gamma\dot x+\omega_0^2x) = -eE$. With $e^{-\mathrm i\omega t}$ each time derivative becomes a factor $-\mathrm i\omega$, so $x = -(e/m_e)E/(\omega_0^2-\omega^2-\mathrm i\gamma\omega)$. Since $P = -\mathcal Nex$,

$$
\varepsilon(\omega) = 1+\frac{\omega_p^2}{\omega_0^2-\omega^2-\mathrm i\gamma\omega},\qquad\omega_p^2 = \frac{\mathcal Ne^2}{\varepsilon_0m_e}
$$

This is the resonance of the [driven oscillator](../../mechanics/oscillations/driven-oscillator.md). The constant $\omega_p$ is the **plasma frequency**. Free electrons have $\omega_0 = 0$, the case treated in *Plasmons*.

**Energy bands.** In a crystal at low temperature, a photon lifts an electron from a full valence band $E_v(\vec k)$ to an empty conduction band $E_c(\vec k)$. The photon's wave vector is negligible, so $\vec k$ stays the same: a **direct** transition. Each pair of states with $E_c(\vec k)-E_v(\vec k) = \hbar\omega$ contributes to $\varepsilon''(\omega)$, with a weight set by a quantum-mechanical matrix element. Below the smallest direct separation this process is impossible. If the top of the valence band and the bottom of the conduction band lie at different $\vec k$, as in silicon, light can still be absorbed above the gap with the help of a lattice vibration, but much more weakly.

![Left: real part, solid, and imaginary part, dashed, of the dielectric function of one damped oscillator; the real part is negative from just above the resonance to the point marked by a circle. Right: the same functions of silicon at 300 K. Absorption is allowed above the gap at 1.12 eV but becomes strong only near 3.4 eV, where direct transitions begin](../../../figures/condensed-matter-physics/optical-and-dielectric-properties/oscillator-and-silicon.svg)

## Worked example: silicon

At a wavelength of $0.50\unit{\mu m}$ (photon energy $2.48\unit{eV}$) silicon has $n = 4.294$ and $\kappa = 0.0442$ at $300\unit K$. Then

- $\varepsilon' = 4.294^2-0.0442^2 = 18.4$ and $\varepsilon'' = 2\times4.294\times0.0442 = 0.38$;
- $\alpha = 4\pi\kappa/\lambda = 1.11\times10^6\unit{m^{-1}}$, where $\lambda$ is the wavelength in vacuum, so the intensity falls by a factor $e$ in $0.90\unit{\mu m}$;
- $R = (3.294^2+0.0442^2)/(5.294^2+0.0442^2) = 0.39$.

| $\lambda$ (μm) | $\hbar\omega$ (eV) | $\varepsilon'$ | $\varepsilon''$ | $R$ | $1/\alpha$ |
|---|---|---|---|---|---|
| $1.10$ | $1.13$ | $12.5$ | $2.2\times10^{-4}$ | $0.31$ | $2.9\unit{mm}$ |
| $0.80$ | $1.55$ | $13.5$ | $0.040$ | $0.33$ | $12\unit{\mu m}$ |
| $0.50$ | $2.48$ | $18.4$ | $0.38$ | $0.39$ | $0.90\unit{\mu m}$ |
| $0.35$ | $3.54$ | $21.6$ | $32$ | $0.57$ | $9.5\unit{nm}$ |

The absorption length changes by more than five powers of ten, while the reflectivity does not even double. Just above the gap, transitions need help from the lattice. Above $3.4\unit{eV}$ they are direct.

**The size of $\varepsilon'$.** Silicon has $2.0\times10^{29}$ valence electrons per cubic metre, so $\hbar\omega_p = 16.6\unit{eV}$. The oscillator model gives the measured infrared value $\varepsilon' = 12.1$ if $\hbar\omega_0 = 16.6/\sqrt{11.1} = 5.0\unit{eV}$, close to the energies of strong absorption in the figure. This is a rough model: a small separation between the bands means a large refractive index.

## Checks

**Dimensions.** $\sigma/\varepsilon_0\omega$ has units $(\mathrm{A\,V^{-1}m^{-1}})/(\mathrm{A\,s\,V^{-1}m^{-1}\,s^{-1}})$, a pure number.

**High frequency.** For $\omega\gg\omega_0$ the oscillator gives $\varepsilon\to1-\omega_p^2/\omega^2$: the charges are too slow to follow, and the solid approaches vacuum.

**Causality.** The solid cannot respond before the field arrives. For an insulator this links the two parts:

$$
\varepsilon'(\omega) = 1+\frac2\pi\,\mathrm P\!\!\int_0^\infty\frac{\omega'\varepsilon''(\omega')}{\omega'^2-\omega^2}\,\dd\omega'
$$

where $\mathrm P$ is the principal value. Put the silicon data between $1.0$ and $4.96\unit{eV}$ into the integral, with $\hbar\omega = 0.855\unit{eV}$. The result is $8.9$, or $80\,\%$ of the measured $\varepsilon'-1 = 11.1$. The rest comes from absorption at higher energies. Even where silicon is perfectly clear, its refractive index comes from what it absorbs elsewhere.

## Dependence on the wave vector

A static charge placed in a metal shows why $\vec q$ matters. Its potential $\phi$ shifts the energies of nearby electrons by $-e\phi$, and electrons flow in until the highest filled level is again the same everywhere. The electron density rises by $e\phi\,g(E_F)$, where $g(E_F)$ is the density of states at the Fermi energy per unit volume. For a potential varying as $e^{\mathrm i\vec q\cdot\vec r}$, Poisson's equation reads $\varepsilon_0q^2\phi = \rho_\text{ext}-e^2g(E_F)\phi$, with $\rho_\text{ext}$ the density of the added charge. The potential is therefore reduced by the factor

$$
\varepsilon(q,0) = 1+\frac{k_s^2}{q^2},\qquad k_s^2 = \frac{e^2g(E_F)}{\varepsilon_0}
$$

This **Thomas-Fermi** result holds for fields that vary slowly on the scale of the distance between electrons. For copper, treated as a [free Fermi gas](../electrons-in-solids/free-fermi-gas.md) with $8.49\times10^{28}\unit{m^{-3}}$ electrons, $1/k_s = 0.055\unit{nm}$. This is less than the distance between atoms, so the formula is only an estimate there, but the conclusion stands: a metal hides a static charge almost completely.

## Common mistakes and limits

- **Mixing sign conventions.** With $e^{+\mathrm i\omega t}$, common in engineering, one writes $\varepsilon = \varepsilon'-\mathrm i\varepsilon''$. Combining formulas of both kinds turns absorption into amplification.
- **Using the static constant for light.** Water has $\varepsilon\approx80$ at low frequency but $n^2\approx1.8$ for visible light, because its molecules cannot turn fast enough.
- **Reading a negative $\varepsilon'$ as absorption.** If $\varepsilon'<0$ and $\varepsilon'' = 0$, $N$ is imaginary: the wave does not propagate, and all of it is reflected.
- **Assuming that strong absorption makes a solid look black.** A large $\kappa$ also gives a large $R$, as in metals.
- **Taking the oscillators literally.** The field acting on one atom differs from the average field $\vec E$, and the electrons belong to bands. In a dense solid $\omega_0$ is an effective parameter.

## Connections

The page builds on the bands and gaps of [metals, insulators and semiconductors](../electrons-in-solids/metals-insulators-and-semiconductors.md). For an ideal metal, *Plasmons* studies the frequency at which $\varepsilon = 0$. *Excitons* corrects the absorption near the gap for the attraction between the electron and the hole it leaves. *Polaritons* follows light through a resonance, where the wave and the oscillators mix.
