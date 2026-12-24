---
id: statistical-mechanics/stochastic-and-nonequilibrium-processes/fluctuation-dissipation-theorem
title: Fluctuation-dissipation theorem
summary: A relation between equilibrium fluctuations of a system and its dissipative response to perturbations.
prerequisites: [statistical-mechanics/stochastic-and-nonequilibrium-processes/linear-response]
tags: [statistical-mechanics, fluctuation-dissipation-theorem, linear-response, thermal-noise, power-spectrum]
aliases: [teorema di fluttuazione-dissipazione, teorema fluttuazione-dissipazione]
references:
  - title: Violation of the fluctuation-dissipation theorem and effective temperatures in spin ice
    author: Valentin Raban, Ludovic Berthier, Peter C. W. Holdsworth
    url: https://arxiv.org/abs/2202.06815
    license: CC-BY-4.0
    note: Section III was used to check the classical form in the frequency domain (its spectrum has an extra factor 1/pi) and the effective temperature out of equilibrium.
  - title: Notes on a non-thermal fluctuation-dissipation relation in quantum Brownian motion
    author: Xinyi Chen-Lin
    url: https://arxiv.org/abs/2309.00151
    license: CC-BY-4.0
    note: Checked the quantum relation between the symmetrized correlation and the imaginary part of the response, with the hyperbolic cotangent.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A resistor heats up when a current passes through it, and the same resistor, connected to nothing, shows a small fluctuating voltage. A bead dragged through water feels friction, and the same bead, left alone, jitters. The fluctuation-dissipation theorem says that these pairs of facts are one fact. The strength of the spontaneous noise at each frequency is fixed by the temperature and by the ability of the system to absorb energy at that frequency.

## The idea in words

Friction is a channel through which an ordered motion passes its energy to the countless other degrees of freedom of the surroundings. The channel is open in both directions. The surroundings, which are in thermal agitation, also push back on the motion at random. If the channel only drained energy, the system would come to complete rest, and it would not be in equilibrium with a warm environment.

Equilibrium requires balance at every frequency separately. Where the system absorbs strongly, it must also be shaken strongly. Where it absorbs nothing, there is no thermal noise either. We can therefore learn how a system dissipates by listening to its noise, without touching it.

## Precise statement

Use the notation of the [linear response](linear-response.md) page. The energy is $H-F(t)A$, where $F$ is a force and $A$ its conjugate quantity, $\chi(t)$ is the response function of $A$ to $F$, and

$$
\chi(\omega) = \int_0^\infty\chi(t)\,e^{\mathrm i\omega t}\,\dd t = \chi'(\omega)+\mathrm i\chi''(\omega)
$$

is the susceptibility at the angular frequency $\omega$. Its imaginary part $\chi''$ gives the mean absorbed power $\bar P = \tfrac12\omega\chi''F_0^2$ for a force $F_0\cos\omega t$.

The fluctuations are described by the equilibrium correlation function $C(t) = \langle\delta A(t)\,\delta A(0)\rangle$, with $\delta A = A-\langle A\rangle$, and by its Fourier transform, the **power spectrum**

$$
S(\omega) = \int_{-\infty}^\infty C(t)\,e^{\mathrm i\omega t}\,\dd t,\qquad \langle\delta A^2\rangle = \int_{-\infty}^\infty S(\omega)\,\frac{\dd\omega}{2\pi}
$$

The second relation is the inverse transform at $t = 0$. It shows that $S$ tells how the total variance is shared among the frequencies. If $A$ is in metres, $S$ is in $\mathrm{m^2/Hz}$.

**Theorem (classical).** In equilibrium at temperature $T$,

$$
S(\omega) = \frac{2k_\text{B}T}{\omega}\,\chi''(\omega)
$$

where $k_\text{B}$ is the Boltzmann constant. The left side is measured without any force, and the right side by applying one.

**Theorem (quantum).** When $\hbar\omega$, with $\hbar$ the reduced Planck constant, is not small compared with $k_\text{B}T$, the spectrum of the symmetrized correlation $\tfrac12\langle\delta A(t)\,\delta A(0)+\delta A(0)\,\delta A(t)\rangle$ is

$$
S_\text{sym}(\omega) = \hbar\coth\!\left(\frac{\hbar\omega}{2k_\text{B}T}\right)\chi''(\omega)
$$

## Derivation of the classical form

The linear response page derived, for $t>0$, the relation in time

$$
\chi(t) = -\frac{1}{k_\text{B}T}\,\frac{\dd C(t)}{\dd t}
$$

Take the imaginary part of $\chi(\omega)$, insert this and integrate by parts:

$$
\chi''(\omega) = -\frac{1}{k_\text{B}T}\int_0^\infty\frac{\dd C}{\dd t}\,\sin\omega t\,\dd t = \frac{\omega}{k_\text{B}T}\int_0^\infty C(t)\cos\omega t\,\dd t
$$

The boundary term $C(t)\sin\omega t$ vanishes at $t = 0$ because of the sine and at infinity because correlations die out. In a stationary state $C(-t) = C(t)$ for a classical quantity, so the full transform is $S(\omega) = 2\int_0^\infty C(t)\cos\omega t\,\dd t$. The last integral is therefore $S/2$, and $\chi'' = \omega S/(2k_\text{B}T)$, which is the theorem.

## Derivation of the quantum form

Let the system have energy levels $E_n$, occupied with probability $P_n = e^{-E_n/k_\text{B}T}/Z$, where $Z$ is the partition function. The operator $A$ has matrix elements $A_{mn}$, and we take $\langle A\rangle = 0$. Expanding $C(t) = \langle A(t)A(0)\rangle$ in energy states and transforming gives

$$
S(\omega) = 2\pi\sum_{m,n}P_n\,|A_{mn}|^2\,\delta\!\left(\omega-\frac{E_m-E_n}{\hbar}\right)
$$

At $\omega>0$ the sum contains transitions upwards in energy by $\hbar\omega$, and at $-\omega$ the same transitions downwards. Exchanging the names $m$ and $n$ in the second case replaces $P_n$ by $P_m = P_ne^{-\hbar\omega/k_\text{B}T}$, so

$$
S(-\omega) = e^{-\hbar\omega/k_\text{B}T}\,S(\omega)
$$

This is **detailed balance**: a cold system can absorb a quantum more easily than it can emit one.

Now apply the force $F_0\cos\omega t$. Fermi's golden rule, the standard quantum formula for transition rates under a weak oscillating perturbation, gives upward transitions at the total rate $F_0^2S(\omega)/4\hbar^2$ and downward ones at the rate $F_0^2S(-\omega)/4\hbar^2$. Each carries the energy $\hbar\omega$, so the absorbed power is

$$
\bar P = \hbar\omega\,\frac{F_0^2}{4\hbar^2}\left[S(\omega)-S(-\omega)\right]
$$

Comparing with $\bar P = \tfrac12\omega\chi''F_0^2$, we find $S(\omega)-S(-\omega) = 2\hbar\chi''(\omega)$. Together with detailed balance this fixes both spectra. The symmetrized one is their half-sum:

$$
S_\text{sym} = \frac{S(\omega)+S(-\omega)}{2} = \hbar\chi''\,\frac{1+e^{-\hbar\omega/k_\text{B}T}}{1-e^{-\hbar\omega/k_\text{B}T}} = \hbar\chi''\coth\frac{\hbar\omega}{2k_\text{B}T}
$$

## Example 1: listening to a trapped bead

Take the overdamped bead of the linear response page, with friction coefficient $\gamma = 8.39\times10^{-9}\unit{kg/s}$ and trap stiffness $k = 1.0\times10^{-5}\unit{N/m}$ at $T = 298\unit K$. There $\chi''(\omega) = \omega\gamma/(k^2+\omega^2\gamma^2)$, so

$$
S(\omega) = \frac{2k_\text{B}T\gamma}{k^2+\omega^2\gamma^2}
$$

Instruments usually display the **one-sided spectrum** per unit of ordinary frequency $f = \omega/2\pi$, defined only for $f>0$ and equal to $G(f) = 2S(2\pi f)$, so that $\langle\delta A^2\rangle = \int_0^\infty G\,\dd f$. At low frequency $G = 4k_\text{B}T\gamma/k^2 = 1.38\unit{nm^2/Hz}$, a jitter of $1.17\unit{nm}$ in each $\sqrt{\mathrm{Hz}}$ of bandwidth. The spectrum bends down at $f_\text{c} = k/2\pi\gamma = 190\unit{Hz}$. Reading $f_\text{c}$ from the noise and knowing $\gamma$ gives the stiffness of the trap. This is a common way to calibrate optical tweezers, and no force has to be applied.

![Left: position noise of the trapped bead against frequency on logarithmic scales; the line is computed from the dissipative part of the susceptibility, the circles from the spectrum of simulated motion without any force, and the dotted line marks 190 Hz. Right: the quantum factor, half of ħω times the hyperbolic cotangent, in units of the thermal energy kT, where k is the Boltzmann constant; it leaves the classical value 1 (dashed) and approaches the zero-point value (dotted)](../../../figures/statistical-mechanics/stochastic-and-nonequilibrium-processes/bead-noise-and-quantum-factor.svg)

## Example 2: the noise of a resistor

Let a voltage $V(t)$ act on a resistor $R$. The conjugate quantity is the charge $q$ that has passed, since the work done is $V\,\dd q$. The mean current is $\dd q/\dd t = V/R$. For $V\propto e^{-\mathrm i\omega t}$ this reads $-\mathrm i\omega q = V/R$, hence $\chi = \mathrm i/(\omega R)$ and $\chi'' = 1/(\omega R)$. The theorem gives $S_q = 2k_\text{B}T/(\omega^2R)$. The current is the time derivative of $q$, so its spectrum is $\omega^2S_q = 2k_\text{B}T/R$. The open-circuit voltage is $R$ times as large as the short-circuit current, and in one-sided form

$$
G_V = 4k_\text{B}TR
$$

This is **Johnson-Nyquist noise**, measured by Johnson and explained by Nyquist in 1928. For $R = 1.0\unit{M\Omega}$ at $298\unit K$ in a bandwidth of $10\unit{kHz}$, the rms voltage is $\sqrt{4k_\text{B}TR\,\Delta f} = 12.8\unit{\mu V}$. Cooling the resistor to $77\unit K$ reduces it to $6.5\unit{\mu V}$, if $R$ does not change. The material does not matter, which makes such noise a thermometer. Callen and Welton gave the general quantum theorem in 1951.

## Checks

**Dimensions.** For a displacement, $\chi''$ is in $\mathrm{m/N}$, and $k_\text{B}T\chi''/\omega$ is in $\mathrm{(N\,m)(m/N)\,s} = \mathrm{m^2\,s} = \mathrm{m^2/Hz}$.

**Equipartition.** Integrating the spectrum of the bead over all frequencies gives $\int S\,\dd\omega/2\pi = k_\text{B}T/k$, the value required by $\tfrac12k\langle x^2\rangle = \tfrac12k_\text{B}T$.

**Random force.** For a bead without trap or inertia, the random force is $\gamma\dot x$. Its spectrum is $\gamma^2\omega^2S(\omega) = 2\gamma k_\text{B}T$, the transform of the $2\gamma k_\text{B}T\,\delta(t)$ in the [Langevin equation](langevin-equation.md).

**Classical limit.** For $\hbar\omega\ll k_\text{B}T$, $\coth y\simeq1/y$ and $S_\text{sym}\to2k_\text{B}T\chi''/\omega$. The crossover frequency $k_\text{B}T/h$ (with $h = 2\pi\hbar$) is $6.2\unit{THz}$ at $298\unit K$, so ordinary electronics is classical. At $10\unit{mK}$ it is $0.21\unit{GHz}$, and a microwave circuit at $5\unit{GHz}$ is deep in the quantum regime.

**Zero temperature.** There $S_\text{sym} = \hbar\chi''$ for $\omega>0$. Zero-point fluctuations remain, but $S(-\omega) = 0$: no energy can be extracted from them.

## Common mistakes and limits

- **Losing factors of 2 and $\pi$.** One-sided and two-sided spectra differ by $2$. Some authors include $1/2\pi$ or $1/\pi$ in the definition of $S$. State the convention before comparing numbers, and check it with the total variance.
- **Relating noise to $\chi'$.** The in-phase response stores energy and returns it. Only the dissipative part $\chi''$ appears. An ideal capacitor alone makes no noise.
- **Using it out of equilibrium.** The derivations assume a thermal distribution. In glasses that are still ageing the ratio of noise to dissipation differs from $2k_\text{B}T/\omega$, and it is sometimes used to define an *effective temperature*. In *active matter* and in living cells a violation reveals energy consumption.
- **Assuming that all noise is thermal.** Shot noise in a driven current and the $1/f$ noise of real resistors carrying a current are additional.

## Connections

This page rewrites the time-domain result of [linear response](linear-response.md) in terms of frequency and extends it to quantum systems. The [Kramers-Kronig relations](../../analysis/complex-analysis/kramers-kronig-relations.md) then give $\chi'$ as well, so the noise spectrum and the temperature determine the whole linear response, up to a constant if part of the response is instantaneous. The limit $\omega\to0$ leads to the *Green-Kubo relations* for transport coefficients. For strong driving the theorem is replaced by the *fluctuation theorems*.
