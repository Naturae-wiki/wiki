---
id: cosmology/large-scale-structure/cmb-anisotropies
title: CMB anisotropies
summary: Small temperature fluctuations in the cosmic microwave background and their angular power spectrum with acoustic peaks.
prerequisites: [cosmology/large-scale-structure/cosmological-perturbations]
tags: [cosmology, cosmic-microwave-background, acoustic-peaks, angular-power-spectrum, sound-horizon]
aliases: [anisotropie della radiazione cosmica di fondo, anisotropie della CMB]
references:
  - title: "Cosmic microwave background"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Cosmic_microwave_background
    license: CC-BY-SA-4.0
    note: "COBE discovery of anisotropy (1992), first peak from TOCO, BOOMERanG and MAXIMA (1999-2000), what each peak measures."
  - title: "SPT-3G D1: CMB temperature and polarization power spectra and cosmology from 2019 and 2020 observations"
    author: Camphuis et al.
    url: https://arxiv.org/abs/2506.20707
    license: CC-BY-4.0
    note: "Abstract: SPT consistent with Planck and ACT in the standard model; 2.8 sigma difference between CMB and DESI DR2."
  - title: "The Atacama Cosmology Telescope: DR6 Power Spectra, Likelihoods and LCDM Parameters"
    author: Louis et al.
    url: https://arxiv.org/abs/2503.14452
    license: CC-BY-4.0
    note: "Abstract: spectra well fit by the standard model; no departure from flatness."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The cosmic microwave background (CMB) is light that has travelled freely since the universe became transparent, at a redshift near 1090. It has almost the same temperature, $T_0 = 2.7255\unit K$, in every direction. The differences that remain, about one part in $10^5$ on broad patches of sky, are a photograph of the young universe. They show the density fluctuations before gravity had time to turn them into galaxies.

The photograph is not of random noise. Before transparency, light and ordinary matter formed one hot fluid that rang like a bell. Gravity squeezed the fluid into dense regions, the pressure of light pushed it out again, and sound waves of every wavelength ran for some $370\,000$ years. Then the light escaped, and each wave was caught at whatever stage it had reached. Those caught at full compression or full rarefaction give the strongest temperature contrast. This is why the fluctuations are strongest at certain angular sizes, the **acoustic peaks**. As the physics of the fluid is simple and well known, the peaks measure the contents and geometry of the universe.

## Describing a map statistically

Let $\Delta T(\vers n)$ be the difference from the mean temperature in the direction $\vers n$, once the *dipole* due to our own motion is removed. Expand it in [spherical harmonics](../../differential-equations/special-functions/spherical-harmonics.md),

$$
\Delta T(\vers n) = \sum_{\ell\ge2}\sum_{m=-\ell}^{\ell}a_{\ell m}\,Y_\ell^m(\vers n) .
$$

The multipole $\ell$ corresponds roughly to an angular size $180^\circ/\ell$. If the sky is a random pattern with no preferred direction, the coefficients satisfy

$$
\langle a_{\ell m}\,a^*_{\ell'm'}\rangle = C_\ell\,\delta_{\ell\ell'}\,\delta_{mm'},
$$

and the numbers $C_\ell$, in $\mathrm{K^2}$, are the **angular power spectrum**. The addition theorem $\sum_m|Y_\ell^m|^2 = (2\ell + 1)/4\pi$ gives the variance of the temperature at a point,

$$
\langle\Delta T^2\rangle = \sum_\ell\frac{2\ell + 1}{4\pi}\,C_\ell \approx \int D_\ell\,\frac{\dd \ell}{\ell},\qquad D_\ell = \frac{\ell(\ell + 1)}{2\pi}\,C_\ell .
$$

So $D_\ell$ is approximately the contribution of each unit interval of $\ln \ell$, and it is what is usually plotted.

**Cosmic variance.** We see one sky. For each $\ell$ it offers only $2\ell + 1$ coefficients from which to estimate $C_\ell$. If they are Gaussian, the mean of their squares scatters with a relative standard deviation

$$
\frac{\Delta C_\ell}{C_\ell} = \sqrt{\frac{2}{2\ell + 1}},
$$

which is $63\%$ at $\ell = 2$ and $7\%$ at $\ell = 220$. No instrument can do better.

## The ringing fluid

Consider the plasma of photons, electrons and baryons before the light was released. Photons scatter so often that they move with the baryons as a single fluid. Dark matter does not scatter; its clumps supply a gravitational potential $\phi$ (in $\mathrm{m^2/s^2}$, negative in a dense region). Let $\Theta = \Delta T/T$ be the local temperature contrast, $\vec v$ the velocity of the fluid, and use *conformal time* $\tau$, with $\dd\tau = \dd t/a$, and comoving coordinates. Primes are derivatives in $\tau$. The derivation assumes small waves, perfect coupling, a constant potential, and a constant ratio $R$ defined below.

**Continuity.** The photon number density is proportional to $T^3$, so its contrast is $3\Theta$, and conservation gives $3\Theta' = -\nabla\cdot\vec v$.

**Momentum.** Photons have energy density $\rho_\gamma c^2$ and pressure $\rho_\gamma c^2/3$, and their inertia is $\rho_\gamma + p/c^2 = \frac43\rho_\gamma$. Baryons add inertia $\rho_b$ but almost no pressure. With

$$
R = \frac{3\rho_b}{4\rho_\gamma},
$$

the total is $\frac43\rho_\gamma(1 + R)$. As $\rho_\gamma \propto T^4$, the pressure perturbation is $\frac43\rho_\gamma c^2\Theta$. The equation of motion is, after dividing by $\frac43\rho_\gamma$,

$$
(1 + R)\,\vec v\,' = -c^2\nabla\Theta - (1 + R)\nabla\phi .
$$

**Combining.** Take the divergence, use the continuity equation and pass to a wave of comoving wavenumber $k$, for which $\nabla^2 \to -k^2$:

$$
\Theta'' + k^2c_s^2\,\Theta = -\frac{k^2}{3}\,\phi,\qquad c_s = \frac{c}{\sqrt{3(1 + R)}} .
$$

This is a [harmonic oscillator](../../mechanics/oscillations/harmonic-oscillator.md) pushed by a constant force, as a mass on a spring is by its weight. The speed of sound $c_s$ is $c/\sqrt3$ for pure light, and baryons reduce it. The oscillation is about the displaced equilibrium $\Theta = -(1 + R)\phi/c^2$.

**What we see.** Light climbing out of a potential well loses energy, so the observed contrast is $\Theta + \phi/c^2$. For the kind of initial condition that simple inflation produces, a long wave in the matter era starts at rest with $\Theta = -\frac23\phi/c^2$, a result of general relativity. The solution at time $\tau_*$, when the light escaped, is then

$$
\boxed{\;\Theta + \frac{\phi}{c^2} = \frac{\phi}{c^2}\left[-R + \left(\frac13 + R\right)\cos(k r_s)\right],\qquad r_s = \int_0^{\tau_*}c_s\,\dd\tau\;}
$$

The length $r_s$ is the comoving **sound horizon**, the distance that sound had covered.

## Reading the peaks

**Very long waves**, $kr_s \ll 1$, had no time to move. The bracket is $\frac13$, and $\Delta T/T = \phi/3c^2$. This is the *Sachs-Wolfe effect*. Dense regions look slightly *cold*. It produces the plateau at small $\ell$.

**Extrema** occur at $kr_s = n\pi$. A wave of comoving wavelength $2\pi/k$ at comoving distance $d_M$ is seen mainly at $\ell \approx kd_M$, so peaks are spaced by

$$
\Delta \ell \approx \pi\,\frac{d_M}{r_s} .
$$

**Odd and even peaks differ.** At $n = 1, 3, \dots$ the fluid is compressed in the wells, and the bracket is $-(\frac13 + 2R)$. At $n = 2, 4, \dots$ it is rarefied, and the bracket is $\frac13$. The weight of the baryons makes compressions stronger. The ratio of the first two peaks therefore measures the baryon density.

**Short waves are damped.** Photons are not perfectly tied to the baryons. They diffuse from hot to cold regions, and release is not instantaneous. Beyond $\ell \approx 1000$ the peaks fade.

![(a) Square of the observed temperature contrast against wavenumber at the moment of release, in the simple model of the text without damping. With baryons (solid, R = 0.62) the compression peaks tower over the rarefaction peaks. Without them (dashed) all are equal. (b) Full numerical spectrum for a flat universe. The first three peaks are numbered, and the band is the cosmic variance for multipoles below 400. With half the baryons and the same total matter (dashed) the first peak is lower and the second higher.](../../../figures/cosmology/large-scale-structure/acoustic-oscillations-and-angular-spectrum.svg)

The simple model exaggerates the contrast between odd and even peaks. In reality the potential decays while radiation is important, which boosts waves that entered the horizon early, and the motion of the fluid adds a Doppler contribution between the peaks. The more matter there is, the smaller the boost. The density of dark matter is therefore read mainly from the third and higher peaks. The right panel was computed with CAMB, a program that solves the full equations.

## Worked examples

Take $H_0 = 70\unit{km\,s^{-1}\,Mpc^{-1}}$, $\Omega_m = 0.31$, $\Omega_r = 8.5\times10^{-5}$, a flat universe, and a baryon density $\Omega_bh^2 = 0.0224$, where $h = 0.70$.

**Baryon loading.** Today photons have $\Omega_\gamma h^2 = 2.47\times10^{-5}$. Since $\rho_b/\rho_\gamma \propto a$, at redshift 1090 $R = \frac34\times(0.0224/2.47\times10^{-5})/1091 = 0.62$. The sound speed was $0.45\,c$.

**The acoustic scale.** With $c\,\dd\tau = c\,\dd z/H(z)$, numerical integration gives

$$
r_s = \int_{1090}^\infty\frac{c_s\,\dd z}{H(z)} = 142\unit{Mpc},\qquad d_M = \int_0^{1090}\frac{c\,\dd z}{H(z)} = 1.344\times10^4\unit{Mpc} .
$$

The sound horizon covers $r_s/d_M = 0.0106\unit{rad} = 0.61^\circ$, a little more than the full Moon. The peak spacing should be $\pi d_M/r_s = 297$. In the computed spectrum the first three peaks are at $\ell = 218$, $529$ and $800$, with spacings of $311$ and $271$. The first is not at 297, mainly because the potentials were still decaying when those waves began to oscillate, which shifts the phase, and partly because each wave is spread over a range of $\ell$ below $kd_M$. All the peaks move together with $d_M/r_s$.

**Weighing the curvature.** Change $\Omega_K$ from $0$ to $0.05$ at fixed $H_0$ and physical densities of matter and radiation. $r_s$ is unchanged. In an open space distant objects cover smaller angles, and CAMB finds the first peak at $\ell = 233$ instead of $218$. The measured position fits a space that is flat to within about half a per cent, once other data are used to fix $H_0$.

**Size of the plateau.** Inflation-like fluctuations have curvature amplitude $\sqrt{A_s} = 4.6\times10^{-5}$, and in the matter era $\phi = \frac35c^2\zeta$ in magnitude. So $\Delta T/T = \zeta/5$, which is $25\unit{\mu K}$ per unit interval of $\ln \ell$, or $D_\ell \approx 620\unit{\mu K^2}$. The full calculation gives about $820$ at $\ell = 10$. The difference comes from the slight tilt of the initial spectrum, from the motion of the fluid and from effects along the path of the light.

## Measurements

The discovery of the anisotropies with the COBE satellite was announced in 1992, at angles above about $7^\circ$. Balloon and ground experiments located the first peak around 2000. The WMAP and Planck satellites then mapped the whole sky, Planck to about $5$ arcminutes, limited by cosmic variance over much of the range shown. Telescopes in Chile (ACT) and at the South Pole (SPT) extend the spectrum to smaller angles. Their results of 2025 agree with Planck, and the model with six parameters fits the microwave background data well. Tensions appear when other data are added: in the 2025 SPT analysis the parameters from the background differ by $2.8$ standard deviations from those that the galaxy distances of the DESI survey prefer.

**Polarisation.** Light scattered by electrons that see an uneven sky is partly polarised. The CMB is polarised at a level of a few microkelvin, with peaks that fall between those of the temperature, because polarisation follows the velocity of the fluid. This confirms the acoustic picture independently. A swirling component on large angles would reveal *primordial gravitational waves*. None has been identified as of 2026.

## Checks and limits

- **Dimensions.** $kc_s$ is an inverse time. $\phi/c^2$ and $R$ are pure numbers.
- **No baryons.** For $R = 0$ the bracket is $\frac13\cos kr_s$, and all peaks of its square are equal.
- **No pressure.** For $R \to \infty$, $c_s \to 0$ and the fluid falls freely like dark matter.
- **Breakdown.** Perfect coupling fails on scales below the photon mean free path, and at release itself.

## Common mistakes

- **Taking hot spots for dense regions at all scales.** On the largest scales dense regions appear cold. At the first peak they appear hot.
- **Confusing the CMB peaks with a preferred size of galaxies.** They are phases of sound waves at one instant.
- **Thinking that one $\ell$ is one wavelength.** Waves inclined to the line of sight spread over smaller $\ell$, which smooths the peaks.
- **Reading $H_0$ directly from the first peak.** The angle gives a ratio of two lengths, and both depend on the model.
- **Calling cosmic variance an instrumental error.** It is the scarcity of independent samples.

## Connections

The oscillations are the pressure-supported solutions of [cosmological perturbations](cosmological-perturbations.md). *Recombination* sets the moment of release, and *cosmic microwave background* treats the average radiation. The same sound waves leave the acoustic bump in the *matter power spectrum*. The peaks supply most of the precision of the *cosmological parameters*.
