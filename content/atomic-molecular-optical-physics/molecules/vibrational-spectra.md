---
id: atomic-molecular-optical-physics/molecules/vibrational-spectra
title: Vibrational spectra
summary: Spectra from transitions between vibrational levels, modeled by harmonic and anharmonic oscillators.
prerequisites: [atomic-molecular-optical-physics/molecules/born-oppenheimer-approximation]
tags: [molecules, spectroscopy, infrared, anharmonic-oscillator, morse-potential]
aliases: [spettri vibrazionali, spettri roto-vibrazionali]
references:
  - title: Rotational–vibrational spectroscopy
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Rotational%E2%80%93vibrational_spectroscopy
    license: CC-BY-SA-4.0
    note: Checked the selection rules, the P and R branches and their positions, the missing Q branch, the dependence of B on v, and the infrared inactivity of homonuclear molecules.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The atoms of a molecule are never at rest: they vibrate about their equilibrium distance, typically $10^{13}$ to $10^{14}$ times per second. These frequencies are those of infrared light, and many molecules absorb infrared at sharply defined wavelengths. The positions of the absorption bands measure the stiffness of the chemical bonds. They serve to identify substances in the laboratory, and they are the reason why carbon dioxide and water vapour trap heat in the atmosphere while nitrogen and oxygen hardly do.

## The idea in words

Picture two balls joined by a spring. For small oscillations the spring is ideal, and quantum mechanics gives a ladder of equally spaced energies. Light can move the molecule up one rung, if the vibration makes an electric dipole oscillate. All such jumps would have the same frequency, so an ideal spring would give a single line.

A real bond differs in two ways. It breaks if stretched far enough, so the spring weakens and the rungs come closer together near the top. And the molecule rotates while it vibrates, so the single line splits into a comb of lines. The figure shows both effects for hydrogen chloride.

![Left: Morse curve and vibrational levels of hydrogen chloride up to v = 12, computed from its measured constants, with the parabola of the harmonic approximation, dashed. Right: calculated lines of the fundamental band at 300 K, with the P branch dashed, the R branch solid, and a gap at the band origin](../../../figures/atomic-molecular-optical-physics/molecules/hcl-vibrational-spectrum.svg)

## Precise statement

In the [Born-Oppenheimer approximation](born-oppenheimer-approximation.md) the nuclei of a diatomic molecule move on a curve $U(r)$ with a minimum at $r_e$. Let $\mu$ be the [reduced mass](../../mechanics/gravitation-and-central-forces/reduced-mass.md), $x=r-r_e$ the stretch, and $k=U''(r_e)$ the **force constant**, in $\mathrm{N/m}$.

**Harmonic approximation.** With $U\approx\tfrac12kx^2$ the levels are those of a quantum [harmonic oscillator](../../mechanics/oscillations/harmonic-oscillator.md),

$$
E_v=\hbar\omega\big(v+\tfrac12\big),\qquad\omega=\sqrt{k/\mu},\qquad v=0,1,2,\dots
$$

where $\hbar=h/2\pi$ is the reduced Planck constant. Electric-dipole transitions need a dipole moment that *changes* with $r$, and obey $\Delta v=\pm1$.

**Anharmonic correction.** Including the next term,

$$
E_v=\hbar\omega\big(v+\tfrac12\big)-\hbar\omega x_e\big(v+\tfrac12\big)^2,
$$

where the pure number $x_e$, usually about $0.01$, is the **anharmonicity constant**. Spectroscopists divide energies by $hc$, with $c$ the speed of light, and quote $\tilde\omega=\omega/2\pi c$ and $\tilde\omega x_e$ in $\mathrm{cm^{-1}}$. A tilde will mark such wavenumbers.

## Derivation

**Selection rule.** Expand the dipole moment of the molecule in the stretch: $d(r)=d_0+d_1x+\dots$, where $d_1=\dd d/\dd r$ at $r_e$. The transition probability is proportional to the square of $\int\psi_{v'}\,d\,\psi_v\,\dd x$, where $\psi_v$ are the oscillator wave functions. The constant $d_0$ contributes nothing for $v'\ne v$, because different $\psi_v$ are orthogonal. For the linear term, the oscillator functions satisfy

$$
x\,\psi_v=\sqrt{\frac{\hbar}{2\mu\omega}}\,\Big(\sqrt{v+1}\;\psi_{v+1}+\sqrt v\;\psi_{v-1}\Big),
$$

so the integral differs from zero only for $v'=v\pm1$. Terms in $x^2$, together with the anharmonicity of $U$, allow weak **overtones** with $\Delta v=2,3,\dots$

**Anharmonic levels.** A realistic model is the Morse curve of the Born-Oppenheimer page, $U=D_e(1-e^{-ax})^2$, with well depth $D_e$, width parameter $a$, and $\hbar\omega=\hbar a\sqrt{2D_e/\mu}$. We find its levels with the semiclassical rule that the area enclosed by the orbit in the plane of $x$ and momentum $p$ equals $h(v+\tfrac12)$; for the Morse curve this rule happens to give the exact quantum result.

First we need the classical period $T(E)=\sqrt{2\mu}\int\dd x/\sqrt{E-U}$, taken between the turning points. The substitution $y=e^{-ax}$ turns it into

$$
T=\frac{\sqrt{2\mu}}a\int\frac{\dd y}{y\sqrt{-D_ey^2+2D_ey-(D_e-E)}}=\frac{\pi\sqrt{2\mu}}{a\sqrt{D_e-E}}=\frac{2\pi}{\omega}\,\frac1{\sqrt{1-E/D_e}} .
$$

The integral between the two roots of the quadratic is a standard one, equal to $\pi/\sqrt{D_e-E}$. The area is the integral of the period over the energy, since $\dd(\text{area})/\dd E=T$:

$$
\int_0^ET\,\dd E'=\frac{4\pi D_e}{\omega}\Big(1-\sqrt{1-E/D_e}\Big)=2\pi\hbar\big(v+\tfrac12\big).
$$

Solving for the square root and squaring gives

$$
E_v=\hbar\omega\big(v+\tfrac12\big)-\frac{(\hbar\omega)^2}{4D_e}\big(v+\tfrac12\big)^2,\qquad x_e=\frac{\hbar\omega}{4D_e}.
$$

The step from $v$ to $v+1$ is $\hbar\omega[1-2x_e(v+1)]$, which shrinks steadily.

## Rotation: the P and R branches

A rotating molecule also has the energy $B_vJ(J+1)$, where $J=0,1,2,\dots$ is the rotational quantum number and $B_v=\hbar^2/(2\mu)$ times the average of $1/r^2$ in the state $v$. Since the bond is on average longer for higher $v$, $B_1$ is slightly smaller than $B_0$. In an ordinary diatomic molecule a dipole transition changes $J$ by one unit. For $v=0\to1$ the lines with $J\to J+1$ form the **R branch**, and those with $J\to J-1$ the **P branch**:

$$
\tilde\nu_R(J)=\tilde\nu_0+2\tilde B_1+(3\tilde B_1-\tilde B_0)J+(\tilde B_1-\tilde B_0)J^2,
$$

$$
\tilde\nu_P(J)=\tilde\nu_0-(\tilde B_1+\tilde B_0)J+(\tilde B_1-\tilde B_0)J^2,\qquad J\ge1 .
$$

Here $\tilde\nu_0$ is the **band origin**, the wavenumber of the pure vibrational jump. No line lies there, because $\Delta J=0$ (the *Q branch*) is forbidden. That is the gap in the figure. The heights of the lines follow mainly the thermal populations of the levels $J$.

## Worked example: hydrogen chloride

For $^1\mathrm H^{35}\mathrm{Cl}$ the measured constants are $\tilde\omega=2990.9\unit{cm^{-1}}$, $\tilde\omega x_e=52.8\unit{cm^{-1}}$, $\tilde B_0=10.440\unit{cm^{-1}}$ and $\tilde B_1=10.133\unit{cm^{-1}}$.

**Force constant.** The reduced mass is $\mu=0.9796\unit u=1.6267\times10^{-27}\unit{kg}$, and $\omega=2\pi c\tilde\omega=5.634\times10^{14}\unit{rad/s}$. Hence $k=\mu\omega^2=516\unit{N/m}$, similar to the $575\unit{N/m}$ of $\mathrm{H_2}$.

**Fundamental and overtone.** The formula gives $\tilde\nu(0\to v)=\tilde\omega v-\tilde\omega x_e\,v(v+1)$. For $v=1$ this is $2885.3\unit{cm^{-1}}$, a wavelength of $3.47\unit{\mu m}$, and for $v=2$ it is $5665\unit{cm^{-1}}$. The observed band origins are $2886.0$ and $5668.0\unit{cm^{-1}}$. An ideal spring would put them at $2991$ and $5982\unit{cm^{-1}}$.

**Lines next to the gap.** The first R line is at $2886.0+2(10.133)=2906.2\unit{cm^{-1}}$, and the first P line at $2886.0-2(10.440)=2865.1\unit{cm^{-1}}$. The gap between them, $41.1\unit{cm^{-1}}$, is about twice the normal spacing.

**Populations.** At $300\unit K$ the thermal energy corresponds to $k_\text BT/hc=208.5\unit{cm^{-1}}$, with $k_\text B$ the Boltzmann constant. The fraction of molecules with $v=1$ is $e^{-2886/208.5}\approx10^{-6}$. Practically all absorption starts from $v=0$.

## Checks

**Isotopes.** Replacing hydrogen by deuterium leaves $U(r)$ and $k$ unchanged and multiplies $\omega$ by $\sqrt{\mu_\mathrm{HCl}/\mu_\mathrm{DCl}}=0.7172$. The prediction is $\tilde\omega=2145.1\unit{cm^{-1}}$, and the measured value is $2145.1\unit{cm^{-1}}$.

**Well depth.** The Morse relation gives $D_e=\tilde\omega^2/(4\tilde\omega x_e)=42\,340\unit{cm^{-1}}=5.25\unit{eV}$. The measured depth is about $4.62\unit{eV}$, so the estimate is $14\%$ too high. The Morse curve is good near the minimum, but it does not have the correct shape near dissociation.

**Limit of a deep well.** If $D_e\to\infty$ at fixed $\omega$, then $x_e\to0$ and the harmonic levels return.

**Dimensions.** $\sqrt{k/\mu}$ has units $\sqrt{(\mathrm{kg/s^2})/\mathrm{kg}}=\mathrm{s^{-1}}$, and $(\hbar\omega)^2/D_e$ is an energy.

## Common mistakes

- **Requiring a permanent dipole.** What matters is that the dipole *changes* during the vibration. Carbon dioxide has none at rest, but its bending and its asymmetric stretch create one and absorb infrared. Its symmetric stretch does not.
- **Expecting infrared bands from $\mathrm{N_2}$ or $\mathrm{O_2}$.** In molecules of two equal atoms the dipole is zero at every distance. Their vibrations are observed by *Raman scattering* instead.
- **Taking the band origin for $\tilde\omega$.** The fundamental lies at $\tilde\omega-2\tilde\omega x_e$, for hydrogen chloride $105\unit{cm^{-1}}$ below $\tilde\omega$. The force constant at the minimum must be computed from $\tilde\omega$.
- **Forgetting the zero-point energy.** The lowest level is $E_0\approx\tfrac12\hbar\omega$ above the bottom of the well, $0.184\unit{eV}$ here.
- **Using the quadratic formula for all $v$.** Its steps reach zero near $v=28$ for hydrogen chloride and then turn negative, which has no physical meaning. Only the levels below that point belong to the well.

## Connections

The page solves the vibrational part of the nuclear motion defined by the [Born-Oppenheimer approximation](born-oppenheimer-approximation.md), and the shrinking steps are the quantum counterpart of the [anharmonic oscillations](../../mechanics/oscillations/anharmonic-oscillations.md) of mechanics. Molecules with more atoms vibrate in [normal modes](../../mechanics/oscillations/normal-modes.md), each with its own ladder of levels. *Rotational spectra* treats pure rotation. *Raman scattering* gives access to vibrations that infrared light cannot excite, and *electronic spectra* and the *Franck-Condon principle* use the vibrational levels of two different potential curves.
