---
id: atomic-molecular-optical-physics/radiation-matter-interaction/spectral-linewidths
title: Spectral linewidths
summary: Finite width of spectral lines from natural decay, related to the lifetime of the excited state.
prerequisites: [atomic-molecular-optical-physics/radiation-matter-interaction/electric-dipole-transitions]
tags: [natural-linewidth, lorentzian, lifetime, spontaneous-emission, spectroscopy]
aliases: [larghezza delle righe spettrali, larghezza naturale di riga]
references:
  - title: Spectral line
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Spectral_line
    license: CC-BY-SA-4.0
    note: Checked that lifetime broadening gives an unshifted Lorentzian profile, its link to the uncertainty principle, and that the width changes if the decay rate is modified.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A spectral line is never infinitely sharp. Even an isolated atom at rest, disturbed by nothing, emits light spread over a small range of frequencies. The reason is that the excited state lives for a finite time. The light it emits is a wave of finite duration, and such a wave does not have one exact frequency. The resulting width, called the **natural linewidth**, is fixed by the lifetime and is the starting point for understanding every other kind of broadening.

## The idea in words

To measure the pitch of a note you must listen for some time. A note that lasts a hundredth of a second cannot have a pitch defined much better than a hundred cycles per second, because you cannot tell apart two pitches that drift out of step by less than about one cycle while the note lasts.

Light from a decaying atom behaves in the same way. The atom acts as an oscillating dipole whose amplitude dies away. A quick decay means a short wave train and a broad line. A slow decay means a long wave train and a narrow line. The figure shows two examples.

![Left: field of a decaying wave with lifetime 3τ, top, and τ, bottom; dashed lines are the envelopes. Right: the spectra. The longer wave has the narrow dashed line shape of width 1/(3τ), the shorter one the broad solid line shape of width 1/τ; both enclose the same area](../../../figures/atomic-molecular-optical-physics/radiation-matter-interaction/natural-linewidth.svg)

## Precise statement

Let the upper state $b$ decay spontaneously at the total rate $\Gamma=\sum A$, in $\mathrm{s^{-1}}$. The sum runs over the Einstein coefficients of all [electric dipole transitions](electric-dipole-transitions.md) to lower levels (and any other decay, if present). The lifetime is $\tau=1/\Gamma$. Let the lower state $a$ be stable. The light emitted in the transition $b\to a$, of angular frequency $\omega_{ba}=(E_b-E_a)/\hbar$, is distributed as

$$
g(\omega)=\frac{\Gamma}{2\pi}\,\frac{1}{(\omega-\omega_{ba})^2+\Gamma^2/4},\qquad \int g(\omega)\,\dd\omega=1 .
$$

This curve is a **Lorentzian**. The **line shape** $g(\omega)$ has units of $\mathrm{s}$, and $g(\omega)\,\dd\omega$ is the fraction of the light between $\omega$ and $\omega+\dd\omega$. The peak value is $2/(\pi\Gamma)$. The **full width at half maximum** (FWHM) is

$$
\Delta\omega=\Gamma=\frac1\tau,\qquad \Delta\nu=\frac{\Gamma}{2\pi}=\frac{1}{2\pi\tau}
$$

in angular frequency and in ordinary frequency $\nu=\omega/2\pi$. If the lower state also decays, at the total rate $\Gamma_a$, write $\Gamma_b$ for the rate $\Gamma$ of the upper one. The width becomes the sum of the two rates, $\Delta\omega=\Gamma_b+\Gamma_a$.

## Derivation

**The decaying dipole.** The probability of finding the atom still in $b$ falls as $e^{-\Gamma t}$, so the amplitude $c_b$ falls as $e^{-\Gamma t/2}$. The oscillating dipole that radiates arises from the product of the amplitudes of $a$ and $b$, so it carries one factor $c_b$. The emitted field therefore has the form, for $t\ge0$,

$$
\mathcal E(t)=\mathcal E_0\,e^{-\Gamma t/2}\,e^{-i\omega_{ba}t},
$$

of which the real part is meant. This is the step where a classical picture stands in for a full quantum calculation. Treating the quantized field coupled to the atom, as Weisskopf and Wigner did, gives the same spectrum when $\Gamma\ll\omega_{ba}$.

**The spectrum.** The amplitude of the component at frequency $\omega$ is the [Fourier transform](../../analysis/fourier-analysis-and-transforms/fourier-transform.md)

$$
\tilde{\mathcal E}(\omega)=\int_0^\infty\mathcal E(t)\,e^{i\omega t}\,\dd t=\mathcal E_0\int_0^\infty e^{[i\Delta-\Gamma/2]t}\,\dd t=\frac{\mathcal E_0}{\Gamma/2-i\Delta},\qquad \Delta=\omega-\omega_{ba}.
$$

The quantity $\Delta$ is the detuning, with the same sign as on the page about dipole transitions. The energy at each frequency is proportional to $|\tilde{\mathcal E}|^2=\mathcal E_0^2/(\Delta^2+\Gamma^2/4)$.

**Normalization and width.** Since $\int\dd\Delta/(\Delta^2+\Gamma^2/4)=2\pi/\Gamma$, dividing by this integral gives $g(\omega)$. The curve falls to half its peak when $\Delta^2=\Gamma^2/4$, that is at $\Delta=\pm\Gamma/2$. The distance between these points is $\Gamma$.

**Unstable lower state.** If $a$ also decays, its amplitude carries a factor $e^{-\Gamma_at/2}$, and the dipole falls as $e^{-(\Gamma_a+\Gamma_b)t/2}$. The same integral then gives the sum of the rates.

**Absorption.** An atom absorbs over the same range of frequencies. In the rate $W=B\rho(\omega_{ba})$ for broadband light of spectral energy density $\rho$, one replaces $\rho(\omega_{ba})$ by $\int\rho(\omega)\,g(\omega)\,\dd\omega$. If $\rho$ varies little across the line, the integral reduces to $\rho(\omega_{ba})$ and the earlier result returns.

## Worked example: three lines

**Lyman-α.** The page on dipole transitions gives $A=6.27\times10^8\unit{s^{-1}}$ for $2p\to1s$, and the ground state is stable. Therefore

$$
\Delta\nu=\frac{6.27\times10^8\unit{s^{-1}}}{2\pi}=99.8\unit{MHz}.
$$

In energy the width is $\hbar\Gamma=4.13\times10^{-7}\unit{eV}$, compared with a photon energy of $10.2\unit{eV}$. In wavelength it is $\Delta\lambda=\lambda^2\Delta\nu/c=4.9\times10^{-6}\unit{nm}$. The ratio $\omega_{ba}/\Gamma$, the *quality factor* of the oscillation, is $2.5\times10^7$.

**A line of Hα.** For $3d\to2p$ in hydrogen the upper level decays at $6.47\times10^7\unit{s^{-1}}$. If the lower level were stable, the width would be $10.3\unit{MHz}$. But $2p$ decays almost ten times faster than $3d$. The width is

$$
\Delta\nu=\frac{(0.647+6.27)\times10^8\unit{s^{-1}}}{2\pi}=110\unit{MHz},
$$

most of it due to the *lower* level.

**The sodium D2 line.** The upper level $3p_{3/2}$ decays to the ground state $3s_{1/2}$ with $\Gamma=6.18\times10^7\unit{s^{-1}}$, calculated from a theoretical dipole matrix element. The lifetime is $16.2\unit{ns}$ and the width $9.83\unit{MHz}$. The later pages of this section use this line.

## Relation to the uncertainty principle

The spread of photon energy, taken as the FWHM, satisfies $\Delta E\,\tau=\hbar$. This is often presented as an energy–time uncertainty relation. It does express the same fact, that a state which changes over a time $\tau$ cannot have an energy defined much better than $\hbar/\tau$. Two cautions apply. The equality holds for exponential decay with these particular definitions of the two widths, and is not a general law. And energy is still conserved: the distribution describes the photon energies found in many decays.

## Checks

**Dimensions.** $\Gamma$ and $\Delta$ are both in $\mathrm{s^{-1}}$, so $g$ is in $\mathrm{s}$ and $g\,\dd\omega$ is a pure number.

**Long lifetime.** As $\Gamma\to0$ the peak $2/(\pi\Gamma)$ grows, the width shrinks and the area stays $1$. The line shape approaches a [Dirac delta](../../analysis/distributions-and-function-spaces/dirac-delta.md), the infinitely sharp line.

**Extended wings.** Half of the light lies within $\pm\Gamma/2$ of the centre. The fraction within $\pm10\,\Gamma$ is $\frac2\pi\arctan20=0.968$, so $3\,\%$ lies further out. A Gaussian of the same FWHM would have practically nothing there.

## Common mistakes

- **Losing a factor $2\pi$.** $\Gamma$ is a width in angular frequency. A width quoted in hertz is $\Gamma/2\pi$. For sodium, $6.18\times10^7\unit{s^{-1}}$ and $9.83\unit{MHz}$ are the same width.
- **Confusing full and half width.** The half width at half maximum is $\Gamma/2$, and some authors use the letter $\gamma$ for it.
- **Using the rate of one branch.** The $3p$ level of hydrogen decays to $2s$ at $2.25\times10^7\unit{s^{-1}}$ and to $1s$ at $1.67\times10^8\unit{s^{-1}}$. The width of the line $3p\to2s$ is set by the total, $30.2\unit{MHz}$, not by its own rate. The branching determines how strong a line is.
- **Forgetting the lower level**, as the Hα example shows.
- **Taking the Lorentzian as exact.** Far from resonance, where $|\Delta|$ is no longer small compared with $\omega_{ba}$, the factor $\omega^3$ in the emission rate and other levels change the shape.
- **Expecting to see the natural width directly.** In an ordinary gas other effects usually hide it.

## Limits and connections

The natural width belongs to a free atom in empty space. Thermal radiation or a laser adds stimulated transitions, which shorten the lifetime. Surrounding the atom with mirrors can speed up or slow down spontaneous emission, and the width follows. An observation lasting only a time $T$ adds a width of order $1/T$ in frequency.

In a gas, motion and impacts usually dominate, as described in *Doppler and collisional broadening*. The dipole decay rate $\Gamma/2$ found here reappears in the *optical Bloch equations* as the decay rate of the coherence. Very narrow lines, from levels whose dipole decay is forbidden, are the basis of *precision spectroscopy*. The width of $2p$ also explains why the [Lamb shift](../one-electron-atoms/lamb-shift.md) is hard to measure accurately: the $1058\unit{MHz}$ interval between $2s_{1/2}$ and $2p_{1/2}$ is only about ten times the width of the $2p$ level.
