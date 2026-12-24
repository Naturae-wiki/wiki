---
id: atomic-molecular-optical-physics/radiation-matter-interaction/doppler-and-collisional-broadening
title: Doppler and collisional broadening
summary: Widening of spectral lines from atomic motion and from collisions with other atoms.
prerequisites: [atomic-molecular-optical-physics/radiation-matter-interaction/spectral-linewidths]
tags: [doppler-broadening, pressure-broadening, voigt-profile, line-shape, spectroscopy]
aliases: [allargamento Doppler, allargamento per collisioni, allargamento per pressione]
references:
  - title: Doppler broadening
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Doppler_broadening
    license: CC-BY-SA-4.0
    note: Checked that the profile is Gaussian and depends on line frequency, mass and temperature, and the statement on saturated absorption.
  - title: Spectral line
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Spectral_line
    license: CC-BY-SA-4.0
    note: Checked impact and quasistatic pressure broadening, the collisional shift, the Dicke effect and the Voigt profile as a convolution.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The yellow light of a sodium lamp has a natural width of about $10\unit{MHz}$, set by the lifetime of the excited atom. Measured in a warm vapour, the same line is more than a hundred times broader. The atoms have not changed; their surroundings have. They move, and they collide. Motion shifts the frequency of each atom by the Doppler effect, and collisions interrupt the light wave while it is being emitted. The two effects give lines of different shape, and from them one can read the temperature and the pressure of a gas that may be on a laboratory bench or in a distant star.

## The idea in words

**Motion.** An atom moving towards the observer is seen at a slightly higher frequency, one moving away at a slightly lower one. In a gas the velocities are spread out, so the observed line is the sum of many narrow lines at different positions. Each atom keeps its own sharp frequency. This is **inhomogeneous** broadening: different atoms contribute to different parts of the line.

**Collisions.** Imagine a singer whose steady note is interrupted at random and restarted out of step. Over a long time the sound no longer has a sharp pitch. A collision briefly shifts the energy levels of an atom and so changes the phase of its oscillation. Every atom suffers this equally. This is **homogeneous** broadening: the line of each single atom becomes wider.

## Precise statement

Let $\nu_0$ be the line frequency of an atom at rest, $M$ the mass of the atom in $\mathrm{kg}$, $T$ the absolute temperature, $k_\text{B}$ the Boltzmann constant and $c$ the speed of light. For a gas in thermal equilibrium, the **Doppler profile** is a Gaussian,

$$
g_\text{D}(\nu)=\frac{1}{\sigma_\nu\sqrt{2\pi}}\,e^{-(\nu-\nu_0)^2/2\sigma_\nu^2},\qquad \sigma_\nu=\nu_0\sqrt{\frac{k_\text{B}T}{Mc^2}},
$$

with full width at half maximum

$$
\Delta\nu_\text{D}=2\sqrt{2\ln2}\;\sigma_\nu=\nu_0\sqrt{\frac{8k_\text{B}T\ln2}{Mc^2}} .
$$

If collisions that randomize the phase strike each atom at the average rate $\gamma_\text{c}$, in $\mathrm{s^{-1}}$, the line of a single atom remains a Lorentzian. Its width grows from the natural value $\Gamma/2\pi$ to

$$
\Delta\nu_\text{L}=\frac{\Gamma}{2\pi}+\frac{\gamma_\text{c}}{\pi},\qquad \gamma_\text{c}=n\,\sigma\,\bar v_\text{rel},
$$

where $n$ is the number of perturbing particles per unit volume, $\sigma$ the cross-section for a phase-changing collision, in $\mathrm{m^2}$, and $\bar v_\text{rel}$ the mean relative speed. The collisional part $\gamma_\text{c}/\pi$ is proportional to pressure at fixed temperature.

## Derivation of the Doppler profile

Let $v_z$ be the velocity of the atom towards the observer. For $|v_z|\ll c$ the [Doppler effect](../../mechanics/mechanical-waves/doppler-effect.md) gives the observed frequency

$$
\nu=\nu_0\Big(1+\frac{v_z}{c}\Big).
$$

In thermal equilibrium the probability of a velocity component between $v_z$ and $v_z+\dd v_z$ is proportional to the Boltzmann factor $e^{-Mv_z^2/2k_\text{B}T}\,\dd v_z$. This is one component of the [Maxwell distribution](../../thermodynamics/kinetic-theory-of-gases/distribution-of-molecular-speeds.md). It is a Gaussian of standard deviation $\sqrt{k_\text{B}T/M}$.

Substitute $v_z=c(\nu-\nu_0)/\nu_0$. The exponent becomes $-Mc^2(\nu-\nu_0)^2/(2k_\text{B}T\nu_0^2)$, a Gaussian in $\nu$ with the $\sigma_\nu$ given above. It falls to one half when $(\nu-\nu_0)^2=2\sigma_\nu^2\ln2$, which gives the full width.

## Derivation of the collisional width

Assume that a collision lasts much less than the time between collisions, and that afterwards the phase of the oscillating dipole is completely random. This is the **impact approximation** for strong collisions.

If collisions occur at random with rate $\gamma_\text{c}$, the probability that an atom has had none after a time $t$ is $e^{-\gamma_\text{c}t}$. Atoms that have collided contribute dipoles with random phases, which average to zero. The average dipole therefore decays as

$$
e^{-\Gamma t/2}\times e^{-\gamma_\text{c}t}=e^{-(\Gamma+2\gamma_\text{c})t/2}.
$$

On the page about [spectral linewidths](spectral-linewidths.md), a dipole decaying as $e^{-\Gamma t/2}$ gave a Lorentzian of angular width $\Gamma$. Replacing $\Gamma$ by $\Gamma+2\gamma_\text{c}$ and dividing by $2\pi$ gives $\Delta\nu_\text{L}$. The factor $2$ appears because the collision acts on the amplitude, while $\Gamma$ describes the decay of the energy.

The collision rate follows from kinetic theory. In a time $t$ the atom sweeps, relative to the perturbers, a volume $\sigma\bar v_\text{rel}t$, which contains $n\sigma\bar v_\text{rel}t$ of them.

## Both together: the Voigt profile

If velocity and collisions are independent, each velocity group contributes a Lorentzian centred on its own shifted frequency. The sum is the [convolution](../../analysis/fourier-analysis-and-transforms/convolution.md) of the Gaussian and the Lorentzian, called the **Voigt profile**. It has no elementary formula, but its full width is given to better than $0.1\,\%$ in the cases computed here by

$$
\Delta\nu_\text{V}\approx0.5346\,\Delta\nu_\text{L}+\sqrt{0.2166\,\Delta\nu_\text{L}^2+\Delta\nu_\text{D}^2} .
$$

The widths do not simply add. A Lorentzian that is much narrower than the Gaussian hardly changes the width, but it controls the wings. The Gaussian falls so fast that far from the centre only the Lorentzian is left.

![Left: Doppler profiles of the sodium D2 line at 300 K, solid, and 500 K, dashed, with full widths of 1.32 and 1.70 GHz. Right: logarithmic scale at 300 K. The Voigt profile, dashed, follows the Doppler curve near the centre and the dotted natural Lorentzian in the wings; the two parts cross at 2.2 GHz](../../../figures/atomic-molecular-optical-physics/radiation-matter-interaction/doppler-voigt-profiles.svg)

## Worked example: sodium vapour with argon

The sodium D2 line has $\nu_0=5.088\times10^{14}\unit{Hz}$, wavelength $\lambda=589.2\unit{nm}$ in vacuum and natural width $9.83\unit{MHz}$. The mass is $M=22.99\unit{u}=3.818\times10^{-26}\unit{kg}$.

**Doppler width.** At $T=300\unit{K}$, $k_\text{B}T/Mc^2=1.207\times10^{-12}$, so $\sigma_\nu/\nu_0=1.10\times10^{-6}$ and

$$
\Delta\nu_\text{D}=2.355\times1.10\times10^{-6}\times5.088\times10^{14}\unit{Hz}=1.32\unit{GHz},
$$

which is $134$ times the natural width. In wavelength it is $1.5\times10^{-3}\unit{nm}$. At $500\unit{K}$ the width grows by $\sqrt{500/300}=1.29$, to $1.70\unit{GHz}$.

**Collisions.** Add argon at $500\unit{K}$, and assume the round value $\sigma=1.0\times10^{-18}\unit{m^2}$, chosen for illustration. The mean relative speed is $\bar v_\text{rel}=\sqrt{8k_\text{B}T/\pi\mu}=852\unit{m/s}$, with $\mu$ the reduced mass of the pair. At $1.0\unit{kPa}$ the density is $n=p/k_\text{B}T=1.45\times10^{23}\unit{m^{-3}}$, so $\gamma_\text{c}=1.23\times10^8\unit{s^{-1}}$: one collision every $8.1\unit{ns}$. The results for three pressures are

| argon pressure | $\gamma_\text{c}/\pi$ | $\Delta\nu_\text{L}$ | total width $\Delta\nu_\text{V}$ |
|---|---|---|---|
| $1\unit{kPa}$ | $39\unit{MHz}$ | $49\unit{MHz}$ | $1.73\unit{GHz}$ |
| $10\unit{kPa}$ | $393\unit{MHz}$ | $403\unit{MHz}$ | $1.925\unit{GHz}$ |
| $100\unit{kPa}$ | $3.93\unit{GHz}$ | $3.94\unit{GHz}$ | $4.60\unit{GHz}$ |

At $1\unit{kPa}$ collisions make the Lorentzian part five times the natural width, yet the total barely differs from the Doppler width. Near atmospheric pressure collisions dominate.

These numbers describe one component of the line. Real sodium has a ground state split by [hyperfine structure](../one-electron-atoms/hyperfine-structure.md) into two levels $1.77\unit{GHz}$ apart, so a vapour at $300\unit{K}$ shows two partly overlapping peaks.

## Checks

**Dimensions.** $k_\text{B}T/Mc^2$ is a ratio of energies. $n\sigma\bar v_\text{rel}$ has units $\mathrm{m^{-3}\,m^2\,m\,s^{-1}}=\mathrm{s^{-1}}$.

**Limits.** As $T\to0$ the Doppler width vanishes, and as $n\to0$ the Lorentzian returns to the natural width. To make the Doppler width of sodium equal to the natural one, the formula requires $T=0.017\unit{K}$.

**Mass.** For equal temperature and frequency, light atoms have broader lines. At $300\unit{K}$ the hydrogen line Hα has $\Delta\nu_\text{D}=5.6\unit{GHz}$.

## Common mistakes and limits

- **Adding widths of different shape.** Two Lorentzian widths add, two Gaussian widths add in quadrature, and a mixture needs the Voigt profile.
- **Saying that Doppler broadening shifts the line.** In a gas at rest the shifts to either side balance, apart from a relativistic correction of order $k_\text{B}T/Mc^2$. Collisions, in contrast, often do shift the centre, because the perturbing force moves the levels in a preferred direction.
- **Treating the collision as a loss of energy.** Phase-changing collisions broaden the line even if the excited atom survives them. Collisions that remove the excitation broaden it as well.
- **Using the impact picture at any pressure.** At high density, or in the far wings, the duration of a collision matters. The opposite, quasistatic limit treats the perturbers as fixed.
- **Expecting collisions always to broaden.** If collisions change the velocity but hardly disturb the phase, and the mean free path is much shorter than the wavelength, the Doppler width itself is reduced. This *Dicke narrowing* is important for microwave lines.
- **Reading a temperature from any width.** Turbulence, rotation of a star and absorption within the source also broaden lines.

## Connections

The page adds two mechanisms to the natural width of [spectral linewidths](spectral-linewidths.md). The distinction between homogeneous and inhomogeneous broadening has a practical use. A weak, narrow-band laser interacts mainly with atoms in a narrow range of velocities along the beam, and *precision spectroscopy* uses this to resolve lines hidden under the Doppler profile. *Laser cooling* attacks the cause and reduces the velocities. The collision rate $\gamma_\text{c}$ is a dephasing rate in the *optical Bloch equations*.
