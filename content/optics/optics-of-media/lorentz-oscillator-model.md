---
id: optics/optics-of-media/lorentz-oscillator-model
title: Lorentz oscillator model
summary: A classical model of bound electrons driven by light that explains the refractive index and absorption.
prerequisites: [optics/optics-of-media/optical-dispersion]
tags: [optics, refractive-index, absorption, dielectric-function, resonance, oscillator-strength]
aliases: [modello di Lorentz, modello dell'oscillatore di Lorentz, elettrone elasticamente legato]
references:
  - title: Lorentz oscillator model
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Lorentz_oscillator_model
    license: CC-BY-SA-4.0
    note: Checked the damped, driven oscillator as the basis of the model, the phase delay of the response, the sum over several mechanisms, and the attribution to Hendrik Lorentz (1878).
  - title: Oscillator strength
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Oscillator_strength
    license: CC-BY-SA-4.0
    note: Checked the oscillator strength as a pure number comparing the quantum transition rate with that of a classical electron oscillator, and the Thomas-Reiche-Kuhn sum rule.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Why does glass slow light down, and why does it slow violet light more than red? Why is a gas transparent at almost every wavelength, but opaque at a few sharp ones? A single picture answers all these questions. An electron in an atom sits in equilibrium. If something displaces it, it is pulled back, and if released it oscillates at its own frequency, as if attached to the nucleus by a spring. The electric field of light pushes it back and forth. The moving electron radiates a wave of its own, at the frequency of the light but late with respect to it. The sum of the original wave and of all the late waves from the atoms is a wave with delayed crests, and that is a refractive index. If the frequency of the light matches that of the spring, the electron swings widely and takes energy from the wave: that is absorption.

Hendrik Lorentz proposed this model in 1878, before the discovery of the electron. Atoms are not made of springs. Yet quantum mechanics gives formulas of the same form, with a new meaning for the constants, so the model remains the standard language for the optics of materials. It provides the reason for the equations that were only stated in [optical dispersion](optical-dispersion.md).

## The model and its result

An electron of mass $m$ and charge $-e$ has displacement $x$ from equilibrium. Three forces act on it: the restoring force $-m\omega_0^2x$, where $\omega_0$ is its natural angular frequency; a damping force $-m\Gamma\dot x$, where $\Gamma$, in $\mathrm{s^{-1}}$, describes the loss of energy by radiation and collisions; and the electric force $-eE(t)$. The magnetic force is smaller by a factor of about $\dot x/c$ and is neglected. The wavelength is much greater than the atom, so $E$ is uniform across it.

With $N$ such electrons per unit volume, the model gives for the relative permittivity at the angular frequency $\omega$

$$
\varepsilon(\omega) = 1 + \frac{\omega_p^2}{\omega_0^2 - \omega^2 - i\Gamma\omega}, \qquad \omega_p^2 = \frac{Ne^2}{\varepsilon_0m} ,
$$

where $\varepsilon_0$ is the vacuum permittivity and $\omega_p$, in $\mathrm{rad/s}$, is the **plasma frequency**. In a non-magnetic material the refractive index is its square root. It is a complex number, $\sqrt\varepsilon = n + i\kappa$. The real part $n$ is the ordinary index, and $\kappa$, the **extinction index**, describes absorption.

![Top: the field (solid) and the dipole it induces in an atom (dashed), at 0.4, 1 and 2.2 times the resonance frequency. The dipole follows the field, then lags by a quarter of a cycle, then moves in opposition; each curve is drawn to its own height. Bottom: refractive index (solid) and extinction index (dashed) of a model material similar to silica glass, with a resonance of the ions in the infrared and one of the electrons in the ultraviolet. In the visible band between them the material is transparent and the index rises slowly. The damping rates are illustrative.](../../../figures/optics/optics-of-media/oscillator-response-and-index.svg)

## Derivation

**The electron.** Newton's law is the equation of a [driven oscillator](../../mechanics/oscillations/driven-oscillator.md):

$$
\ddot x + \Gamma\dot x + \omega_0^2x = -\frac em E(t) .
$$

Let the field be the real part of $E_0e^{-i\omega t}$, and look for the steady motion as the real part of $x_0e^{-i\omega t}$. Each time derivative is a multiplication by $-i\omega$, so

$$
(-\omega^2 - i\Gamma\omega + \omega_0^2)\,x_0 = -\frac em E_0 \quad\Rightarrow\quad x_0 = -\frac{e}{m}\,\frac{E_0}{\omega_0^2 - \omega^2 - i\Gamma\omega} .
$$

**The dipoles.** A displaced electron leaves an equal positive charge behind, so the atom acquires a dipole moment $p = -ex$, in $\mathrm{C\,m}$. The two minus signs cancel. The dipole moment per unit volume, the *polarization* of the material, is $P = Np$:

$$
P_0 = \frac{Ne^2}{m}\,\frac{E_0}{\omega_0^2-\omega^2-i\Gamma\omega} = \varepsilon_0\chi E_0, \qquad \chi(\omega) = \frac{\omega_p^2}{\omega_0^2-\omega^2-i\Gamma\omega} .
$$

The pure number $\chi$ is the **susceptibility**. In matter, Maxwell's equations contain $\varepsilon_0E + P = \varepsilon_0(1+\chi)E$ in place of $\varepsilon_0E$, so $\varepsilon = 1 + \chi$, as stated.

**The wave.** With $\varepsilon_0$ replaced by $\varepsilon_0\varepsilon$, a plane wave $E_0e^{i(kz-\omega t)}$ must have $k^2 = \varepsilon\omega^2/c^2$, so $k = (n+i\kappa)\,\omega/c$. The field is

$$
E = E_0\,e^{-\kappa\omega z/c}\,e^{i\omega(nz/c - t)} .
$$

The phase travels at $c/n$. The intensity, proportional to $|E|^2$, falls as $e^{-\alpha z}$ with the **absorption coefficient** $\alpha = 2\kappa\omega/c$, in $\mathrm{m^{-1}}$. Squaring $n + i\kappa$ and writing $\varepsilon = \varepsilon' + i\varepsilon''$ gives

$$
n^2 - \kappa^2 = \varepsilon', \qquad 2n\kappa = \varepsilon'' .
$$

**Real and imaginary parts.** Multiply the numerator and the denominator of $\chi$ by the complex conjugate of the denominator:

$$
\varepsilon' = 1 + \frac{\omega_p^2(\omega_0^2-\omega^2)}{(\omega_0^2-\omega^2)^2+\Gamma^2\omega^2}, \qquad \varepsilon'' = \frac{\omega_p^2\,\Gamma\omega}{(\omega_0^2-\omega^2)^2+\Gamma^2\omega^2} .
$$

Absorption requires damping: $\varepsilon''$ is proportional to $\Gamma$.

## Near a resonance

Take a dilute gas, with $|\chi| \ll 1$. Then $\sqrt{1+\chi} \approx 1 + \chi/2$, so $n - 1 \approx \chi'/2$ and $\kappa \approx \chi''/2$. If $\omega$ is close to $\omega_0$, set $\delta = \omega_0 - \omega$ and approximate $\omega_0^2-\omega^2 = (\omega_0+\omega)\delta \approx 2\omega_0\delta$. This gives

$$
n - 1 \approx \frac{\omega_p^2}{4\omega_0}\,\frac{\delta}{\delta^2+(\Gamma/2)^2}, \qquad \alpha \approx \frac{\omega_p^2}{2c}\,\frac{\Gamma/2}{\delta^2+(\Gamma/2)^2} .
$$

The absorption is a **Lorentzian** line, with full width $\Gamma$ at half its maximum $\alpha_\text{max} = \omega_p^2/(c\Gamma)$. The index has its extremes where the absorption is one half, at $\delta = \pm\Gamma/2$, and there $n - 1 = \pm\omega_p^2/(4\omega_0\Gamma)$. Between them $n$ *falls* as the frequency grows. This is anomalous dispersion, and we now see why it always coincides with absorption. The two curves are parts of a single complex function, and the [Kramers-Kronig relations](../../analysis/complex-analysis/kramers-kronig-relations.md) allow each to be computed from the other.

## Many resonances, and Sellmeier's equation

A real material has several resonances. If a fraction of the response belongs to each,

$$
\varepsilon(\omega) = 1 + \sum_j\frac{f_j\,\omega_p^2}{\omega_j^2-\omega^2-i\Gamma_j\omega} ,
$$

where the pure number $f_j$ is the **oscillator strength**. In quantum mechanics $\hbar\omega_j$ is the difference between two energy levels and $f_j$ measures the probability of the transition. With $N$ now the density of atoms, the $f_j$ of all the transitions add up to the number of electrons per atom (the Thomas-Reiche-Kuhn sum rule).

Far from every resonance $\Gamma_j$ can be dropped. Divide by $\omega_j^2$ and use $\omega_j/\omega = \lambda/\lambda_j$:

$$
n^2 = 1 + \sum_j\frac{f_j\omega_p^2/\omega_j^2}{1 - \lambda_j^2/\lambda^2} = 1 + \sum_j\frac{B_j\lambda^2}{\lambda^2-\lambda_j^2}, \qquad B_j = \frac{f_j\omega_p^2}{\omega_j^2} .
$$

This is Sellmeier's equation, with $C_j = \lambda_j^2$.

## Worked examples

**Silica glass.** The index of fused silica is $1.4701$ at $400\unit{nm}$ and $1.4553$ at $700\unit{nm}$. For a single resonance $1/(n^2-1) = (1 - \lambda_0^2/\lambda^2)/B$, and the two values give $\lambda_0 = 93\unit{nm}$ and $B = 1.10$. The formula then predicts $1.4596$ at $550\unit{nm}$, against $1.4599$ from the complete Sellmeier fit to measurements. The resonance is in the ultraviolet, at $\omega_0 = 2.02\times10^{16}\unit{rad/s}$, a photon energy of $13\unit{eV}$. From $B = \omega_p^2/\omega_0^2$, $\omega_p = 2.11\times10^{16}\unit{rad/s}$, and $N = \varepsilon_0m\omega_p^2/e^2 = 1.4\times10^{29}\unit{m^{-3}}$. Silica, with density $2200\unit{kg/m^3}$, contains $2.2\times10^{28}$ units $\mathrm{SiO_2}$ per cubic metre. So the response is that of about six electrons per unit, out of its 30. This is an effective number, since one resonance stands for many, but a reasonable one: the inner electrons are bound too tightly to respond much.

**A metal vapour.** Take $N = 10^{18}\unit{m^{-3}}$ atoms with $f = 1$ at $\lambda_0 = 589\unit{nm}$ and a collisional damping $\Gamma = 10^9\unit{s^{-1}}$. Here $\omega_0 = 3.20\times10^{15}\unit{rad/s}$ and $\omega_p^2 = 3.18\times10^{21}\unit{s^{-2}}$. At the centre of the line, $\alpha_\text{max} = 1.06\times10^4\unit{m^{-1}}$: the light is absorbed within $0.1\unit{mm}$. The index differs from 1 by at most $2.5\times10^{-4}$. Only $1\unit{nm}$ away from the line $\delta = 5400\,\Gamma$, $\alpha$ has fallen to $9\times10^{-5}\unit{m^{-1}}$, and the vapour is transparent for kilometres. In a real vapour the thermal motion of the atoms (Doppler effect) usually broadens the line well beyond this $\Gamma$, so the peak is lower and wider.

**How far does the electron move?** In sunlight the field is about $10^3\unit{V/m}$. For the electron of silica, well below resonance, $x_0 \approx eE_0/(m\omega_0^2) = 4\times10^{-19}\unit{m}$, a tiny fraction of the size of an atom. For such small displacements any smooth restoring force is linear, which justifies the spring.

## Checks and limiting cases

- **Dimensions.** $Ne^2/(\varepsilon_0m)$ is in $\mathrm{s^{-2}}$, so $\chi$ is a pure number.
- **Low frequency.** For $\omega \to 0$, $\varepsilon \to 1 + \omega_p^2/\omega_0^2$: the static response of springs, real and greater than 1.
- **High frequency.** For $\omega \gg \omega_0$, $\varepsilon \approx 1 - \omega_p^2/\omega^2$. The spring no longer matters, the electrons behave as free, and $n$ is slightly *less* than 1, as is observed with X-rays.
- **No spring.** With $\omega_0 = 0$ the model describes free electrons in a metal.
- **Energy.** The force of the field on the electrons does work, per unit volume and time, $\tfrac12\varepsilon_0\omega\varepsilon''E_0^2$ on average. Divided by the intensity $\tfrac12n\varepsilon_0cE_0^2$, it gives $\omega\varepsilon''/(nc) = 2\kappa\omega/c = \alpha$. The energy lost by the wave is what the electrons dissipate.

## Common mistakes and limits

- **Mixing sign conventions.** With $e^{+i\omega t}$ the sign of $i$ changes everywhere, and the index is written $n - i\kappa$. The physics is the same.
- **Thinking that light is repeatedly absorbed and re-emitted in glass.** Far below resonance the electrons follow the field without storing the light. The waves radiated by a whole layer of atoms add up to one that is a quarter of a cycle late. Its interference with the original wave gives the delay; there are no stops along the way.
- **Placing the maximum of $n$ at resonance.** At $\omega_0$ the index of a dilute gas is 1. The maximum is at a slightly lower frequency.
- **Neglecting the neighbours.** In dense matter the field acting on an atom includes that of the surrounding dipoles. In the simplest treatment it is $E + P/(3\varepsilon_0)$. The formula for $\varepsilon$ keeps its form, but $\omega_0^2$ is replaced by $\omega_0^2 - \omega_p^2/3$, so fitted resonances are not those of isolated atoms.
- **Expecting everything from a classical model.** It does not predict $\omega_j$, $f_j$ and $\Gamma_j$, and it has no stimulated emission. In solids, energy bands give broad absorption edges rather than isolated lines. In very strong fields the spring is no longer linear.

## Connections

The model explains the curves of [optical dispersion](optical-dispersion.md) by the physics of [resonance](../../mechanics/oscillations/resonance.md). Setting $\omega_0 = 0$ leads to the *optics of metals*. Springs of different stiffness along different directions lead to *crystal optics*, and springs that are not perfectly linear to the *second-order susceptibility*.
