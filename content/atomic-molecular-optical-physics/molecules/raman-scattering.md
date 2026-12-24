---
id: atomic-molecular-optical-physics/molecules/raman-scattering
title: Raman scattering
summary: Inelastic scattering of light by molecules, shifting its frequency by vibrational or rotational energies.
prerequisites: [atomic-molecular-optical-physics/molecules/vibrational-spectra]
tags: [molecules, spectroscopy, raman-effect, polarizability, inelastic-scattering]
aliases: [diffusione Raman, effetto Raman]
references:
  - title: Raman scattering
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Raman_scattering
    license: CC-BY-SA-4.0
    note: "Checked the 1928 discoveries in India and Moscow, Stokes and anti-Stokes lines, the polarizability rule, the fourth power of the frequency, thermometry, and mutual exclusion."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Send a beam of green laser light through a clear liquid or gas and look at it from the side. Nearly all of the scattered light has the colour of the laser. A tiny part does not: it is shifted by fixed amounts that are characteristic of the substance and do not depend on the colour of the beam. In these events the light has exchanged energy with the vibration or the rotation of a molecule. The effect was observed in 1928 by C. V. Raman and K. S. Krishnan in India, and in the same year by Grigory Landsberg and Leonid Mandelstam in Moscow. It reveals the vibrations of molecules such as nitrogen and oxygen, which ordinary infrared absorption cannot see.

## The idea in words

An electric field displaces the electrons of a molecule and induces in it a small dipole. The dipole oscillates with the light and radiates, to the sides as well as forwards: this is ordinary, or **Rayleigh**, scattering. How easily the electrons are displaced is measured by the *polarizability*. If the molecule vibrates, its polarizability changes a little in the rhythm of the vibration. The induced dipole is then modulated, like the amplitude of a radio signal, and a modulated oscillation contains two extra frequencies, one below and one above the original.

In terms of photons, a photon of the beam is replaced by another with less energy, the difference being left in the molecule. This is **Stokes** scattering. If the molecule already had vibrational energy, it may give it to the photon, which leaves with more. This is **anti-Stokes** scattering.

![Left: Rayleigh, Stokes and anti-Stokes scattering between two vibrational levels; the dashed horizontal lines are not energy levels. Right: calculated rotational Raman spectrum of nitrogen at 300 K, with Stokes lines solid, at a negative change of wavenumber and so a positive Raman shift, and anti-Stokes lines dashed; the strengths alternate between even and odd J](../../../figures/atomic-molecular-optical-physics/molecules/n2-raman-spectrum.svg)

## Precise statement

Let the incident light have frequency $\nu_0$ and the molecule two levels with energies $E_a$ and $E_b$. If the molecule passes from $a$ to $b$, the scattered light has the frequency

$$
\nu=\nu_0-\frac{E_b-E_a}{h},
$$

where $h$ is the Planck constant. The difference $\nu_0-\nu$ is the **Raman shift**, usually quoted as a wavenumber in $\mathrm{cm^{-1}}$. It is positive for Stokes lines and negative for anti-Stokes lines.

For a field $\vec E$ that is not too strong, the induced dipole moment is $\vec p=\alpha\vec E$. The **polarizability** $\alpha$ has the units $\mathrm{C\,m^2/V}$. In general it depends on the direction of the field relative to the molecule, so it is a tensor, and it depends on the internuclear distance. The selection rules are:

- **Vibration.** The polarizability must *change* during the vibration, and $\Delta v=\pm1$ in the harmonic approximation.
- **Rotation.** The polarizability must be *anisotropic*, different along and across the axis. For a linear molecule $\Delta J=0,\pm2$.

## Derivation

**Classical sidebands.** Let the field at the molecule be $E_0\cos2\pi\nu_0t$, where $t$ is time, and let the bond stretch oscillate as $x=x_0\cos2\pi\nu_vt$, with $\nu_v$ the vibration frequency. For small $x$, $\alpha=\alpha_0+\alpha_1x$ with $\alpha_1=\dd\alpha/\dd x$ at equilibrium. The product of the two cosines gives

$$
p=\alpha_0E_0\cos2\pi\nu_0t+\tfrac12\alpha_1x_0E_0\big[\cos2\pi(\nu_0-\nu_v)t+\cos2\pi(\nu_0+\nu_v)t\big].
$$

The three terms are the Rayleigh, Stokes and anti-Stokes components. If $\alpha_1=0$ the sidebands vanish, which is the first rule.

**Quantum amplitudes.** Classically the two sidebands have equal amplitudes. In quantum mechanics the transition amplitude is proportional to $\int\psi_{v'}\,\alpha\,\psi_v\,\dd x$, where $\psi_v$ are the vibrational wave functions. The constant $\alpha_0$ connects a state only with itself. For the term $\alpha_1x$, the relation between oscillator functions used in the page on vibrational spectra shows that $v'=v+1$ has a squared amplitude proportional to $v+1$ and $v'=v-1$ one proportional to $v$. In particular, a molecule in $v=0$ cannot produce anti-Stokes light.

**Intensity ratio.** A dipole oscillating at frequency $\nu$ radiates a power proportional to $\nu^4$. In a gas at absolute temperature $T$ the population of level $v$ is proportional to $e^{-vh\nu_v/k_\text BT}$, with $k_\text B$ the Boltzmann constant. Let $N_v$ be the number of molecules in level $v$. The Stokes line collects $\sum_vN_v(v+1)$ and the anti-Stokes line $\sum_vN_vv=\sum_vN_{v+1}(v+1)$. Since $N_{v+1}=N_ve^{-h\nu_v/k_\text BT}$ for every $v$,

$$
\frac{I_\text{aS}}{I_\text S}=\left(\frac{\nu_0+\nu_v}{\nu_0-\nu_v}\right)^4e^{-h\nu_v/k_\text BT}.
$$

A detector that counts photons measures the third power instead of the fourth.

**Rotational rule.** Let $\alpha_\parallel$ and $\alpha_\perp$ be the polarizabilities along and across the axis, and $\theta$ the angle between the axis and the field. The dipole component along the field is $(\alpha_\perp+(\alpha_\parallel-\alpha_\perp)\cos^2\theta)E$. The rotational wave functions are the spherical harmonics $Y_{JM}$, where $J$ is the rotational quantum number and $M$ gives the component of the angular momentum along the field, and multiplication by $\cos\theta$ changes $J$ by $\pm1$. Multiplication by $\cos^2\theta$ does so twice and changes $J$ by $0$ or $\pm2$. Classically, a molecule that has turned by half a revolution presents the same polarizability again, so the modulation has twice the rotation frequency.

**Rotational lines.** With levels $BJ(J+1)$, where $B$ is the rotational constant as an energy, the Stokes transition $J\to J+2$ has the shift

$$
B(J+2)(J+3)-BJ(J+1)=B(4J+6),\qquad J=0,1,2,\dots
$$

The first line is $6B$ from the centre, and the following ones are spaced by $4B$.

## Worked example: nitrogen in a green laser beam

For $^{14}\mathrm N_2$ the vibrational quantum from $v=0$ to $v=1$ is $2329.9\unit{cm^{-1}}$ and the rotational constant $1.990\unit{cm^{-1}}$. Take a laser with a vacuum wavelength of $532.0\unit{nm}$, that is $18\,797.0\unit{cm^{-1}}$.

**Vibrational lines.** The Stokes line is at $18\,797.0-2329.9=16\,467.1\unit{cm^{-1}}$, or $607.3\unit{nm}$, which is orange. The anti-Stokes line is at $21\,126.9\unit{cm^{-1}}$, or $473.3\unit{nm}$, which is blue.

**Intensity ratio.** At $300\unit K$, $k_\text BT/hc=208.5\unit{cm^{-1}}$ and the exponential is $e^{-11.17}=1.40\times10^{-5}$. The frequency factor is $(21\,126.9/16\,467.1)^4=2.71$, and the ratio is $3.8\times10^{-5}$. In a flame at $2000\unit K$ the exponential becomes $0.187$ and the ratio $0.51$. Comparing the two lines is a way to measure the temperature of a flame without touching it.

**Rotational lines.** They lie at $6B=11.94$, then $19.90$, $27.85\unit{cm^{-1}}$ and so on, with the spacing $4B=7.96\unit{cm^{-1}}$. At $300\unit K$ the strongest is $J=6\to8$, with a shift of $59.7\unit{cm^{-1}}$, at $533.7\unit{nm}$: less than $2\unit{nm}$ from the laser line.

**Alternating strengths.** The two nuclei of $^{14}\mathrm N_2$ are identical and have spin $1$. The symmetry of the total wave function under their exchange gives twice as many nuclear spin states to even $J$ as to odd $J$. Hence the lines in the figure alternate. In $^{16}\mathrm O_2$, whose nuclei have no spin, half of the levels are missing altogether.

**Bond length.** From $B=\hbar^2/(2\mu r^2)$, with reduced mass $\mu=7.0015\unit u$, we obtain $r=0.1100\unit{nm}$. The microwave method used for carbon monoxide is not available here, because nitrogen has no dipole.

## Raman and infrared compared

The two methods complement each other. Infrared absorption needs a dipole moment that changes in the vibration, Raman scattering a polarizability that changes. In a molecule of two equal atoms the dipole is always zero, but stretching the bond changes the size of the electron cloud and so its polarizability.

For molecules with a centre of symmetry there is a strict statement, the **rule of mutual exclusion**: no vibration can be active in both. Inversion through the centre reverses the dipole moment and leaves the polarizability unchanged. A linear change of the dipole thus requires a vibration that is odd under inversion, and a linear change of the polarizability one that is even. In carbon dioxide the symmetric stretch appears in the Raman spectrum, and the bending and the asymmetric stretch in the infrared.

## Checks

- **Classical limit.** For $h\nu_v\ll k_\text BT$ and $\nu_v\ll\nu_0$ the intensity ratio tends to $1$, the equal sidebands of the classical calculation.
- **Independence from the laser.** The shift contains only molecular energies. With a laser at $488\unit{nm}$ the nitrogen Stokes line moves to $550.6\unit{nm}$, but it is still $2329.9\unit{cm^{-1}}$ from the laser.
- **Dimensions.** $\alpha E$ is $(\mathrm{C\,m^2/V})(\mathrm{V/m})=\mathrm{C\,m}$, a dipole moment.

## Common mistakes

- **Confusing Raman scattering with fluorescence.** In fluorescence light is absorbed into a real level and emitted later. In Raman scattering the laser need not match any transition, and the dashed lines in the figure are only a way of counting energy. If the laser is changed, Raman lines move with it and fluorescence does not.
- **Requiring that the polarizability be large.** What counts is its *change* with the vibration, or its *anisotropy* for the rotation. Methane, whose polarizability is isotropic, has no pure rotational Raman spectrum in the rigid approximation.
- **Quoting the wavelength shift.** It depends on the laser. The shift in wavenumber or frequency does not.
- **Expecting strong signals.** Raman lines are usually much weaker than Rayleigh scattering, so a laser and a good filter for its own light are needed. The strength grows sharply when the laser comes close to an electronic transition (*resonance Raman scattering*), where a constant $\alpha$ is no longer a good description.

## Connections

The page uses the levels and the oscillator relation of [vibrational spectra](vibrational-spectra.md), and the potential curve of the [Born-Oppenheimer approximation](born-oppenheimer-approximation.md). *Rotational spectra* describes the dipole transitions, with $\Delta J=\pm1$, that Raman scattering complements. The nuclear spin weights rest on the [spin of nuclei](../../nuclear-physics/nuclear-properties/nuclear-spin.md). In crystals the same process excites the quantized vibrations of the lattice.
