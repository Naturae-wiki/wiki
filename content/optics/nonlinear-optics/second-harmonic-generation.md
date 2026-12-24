---
id: optics/nonlinear-optics/second-harmonic-generation
title: Second-harmonic generation
summary: Conversion of light of frequency w into light of frequency 2w in a nonlinear medium.
prerequisites: [optics/nonlinear-optics/second-order-susceptibility]
tags: [optics, nonlinear-optics, second-harmonic, frequency-doubling, coherence-length, lasers]
aliases: [generazione di seconda armonica, duplicazione di frequenza]
references:
  - title: "Second-harmonic generation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Second-harmonic_generation"
    license: "CC-BY-SA-4.0"
    note: "Franken 1961, ruby laser in quartz; two photons into one; 1064 nm doubling in green lasers; no effect with inversion symmetry; oscillation without phase matching; surfaces, microscopy."
  - title: "Optical frequency combs in quadratically nonlinear resonators"
    author: "I. Ricciardi, S. Mosca, M. Parisi, F. Leo, T. Hansson, M. Erkintalo, P. Maddaloni, P. De Natale, S. Wabnitz, M. De Rosa"
    url: "https://arxiv.org/abs/2004.04714"
    license: "CC-BY-4.0"
    note: "Phase-matching condition 2k1 - k2 = 0, and conversion back to the fundamental when the process is not phase matched."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Many green laser pointers contain no green laser. Inside is an infrared one, whose light of $1064\unit{nm}$ passes through a small transparent crystal and comes out, in part, at $532\unit{nm}$: exactly half the wavelength, twice the frequency. The effect was first seen in 1961 by Peter Franken and his collaborators, who sent the red light of a ruby laser through quartz and found a trace of ultraviolet.

The [second-order susceptibility](second-order-susceptibility.md) explains why each small piece of the crystal radiates at $2\omega$. This page asks how the radiation of all the pieces adds up. The picture to keep in mind is a crowd passing a rhythm along a street. The original wave, called the **fundamental**, travels through the crystal and sets each layer oscillating at $2\omega$ as it passes. The wave that each layer emits travels on at its own speed. If the two speeds are equal, every layer adds its contribution in step and the new wave grows steadily. If not, contributions from distant layers arrive out of step, and the wave grows, shrinks and grows again, without ever becoming strong.

## The equations of the two waves

Take plane waves travelling along $z$ in a transparent crystal, with refractive indices $n_1$ at $\omega$ and $n_2$ at $2\omega$. The electric fields are the real parts of

$$
A_1(z)\,e^{i(k_1z-\omega t)}, \qquad A_2(z)\,e^{i(k_2z-2\omega t)}, \qquad k_1 = \frac{n_1\omega}{c}, \quad k_2 = \frac{2n_2\omega}{c} ,
$$

with amplitudes $A_1$, $A_2$ in $\mathrm{V/m}$. The intensities are $I_j = \tfrac12n_j\varepsilon_0c|A_j|^2$. Let $d = \tfrac12\chi^{(2)}$, in $\mathrm{m/V}$, be the effective nonlinear coefficient for the directions of the two fields. The absorption is neglected, and so are reflections at the ends.

The quadratic polarization is $P = 2\varepsilon_0d\,E^2$, with $E$ the sum of the two fields. Its part at $2\omega$ is $\tfrac12\varepsilon_0\chi^{(2)}A_1^2e^{2i(k_1z-\omega t)}$, so its amplitude is $P_2 = \varepsilon_0dA_1^2e^{2ik_1z}$. This polarization acts as a source in the wave equation, which follows from Maxwell's equations:

$$
\frac{\partial^2E}{\partial z^2} - \frac{n^2}{c^2}\frac{\partial^2E}{\partial t^2} = \frac{1}{\varepsilon_0c^2}\,\frac{\partial^2P}{\partial t^2} .
$$

Insert the wave at $2\omega$. On the left,

$$
\frac{\partial^2}{\partial z^2}\left(A_2e^{ik_2z}\right) = \left(A_2'' + 2ik_2A_2' - k_2^2A_2\right)e^{ik_2z} ,
$$

where a prime means $\dd/\dd z$. The term in $k_2^2$ cancels with the time derivative, $+(2\omega)^2n_2^2/c^2$. The amplitude changes little within a wavelength, so $A_2''$ is negligible beside $2ik_2A_2'$. On the right, two time derivatives give $-(2\omega)^2$. Therefore

$$
2ik_2A_2'\,e^{ik_2z} = -\frac{4\omega^2}{c^2}\,d\,A_1^2\,e^{2ik_1z} ,
$$

and dividing by $2ik_2 = 4in_2\omega/c$,

$$
\frac{\dd A_2}{\dd z} = \frac{i\omega d}{n_2c}\,A_1^2\,e^{i\Delta k\,z}, \qquad \Delta k = 2k_1 - k_2 = \frac{2\omega}{c}(n_1 - n_2) .
$$

The **wave-vector mismatch** $\Delta k$, in $\mathrm{m^{-1}}$, measures how fast the source and the wave get out of step.

The new wave also acts back. The product of the two fields in $E^2$ contains the difference frequency $2\omega - \omega = \omega$, with the polarization amplitude $2\varepsilon_0dA_2A_1^*e^{i(k_2-k_1)z}$. The same steps give

$$
\frac{\dd A_1}{\dd z} = \frac{i\omega d}{n_1c}\,A_2A_1^*\,e^{-i\Delta k\,z} .
$$

**Energy.** From these equations

$$
\frac{\dd}{\dd z}\left(n_1|A_1|^2 + n_2|A_2|^2\right) = \frac{2\omega d}{c}\,\mathrm{Re}\left[i\left(A_2A_1^{*2}e^{-i\Delta kz} + A_2^*A_1^2e^{i\Delta kz}\right)\right] = 0 ,
$$

because the round bracket is a number plus its conjugate, which is real. So $I_1 + I_2$ is constant: what the second harmonic gains, the fundamental loses. In terms of photons, *two* of energy $\hbar\omega$ disappear for each new one of energy $2\hbar\omega$. The crystal keeps nothing.

## Weak conversion

As long as little light is converted, $A_1$ is constant. With $A_2(0) = 0$, integrating over a crystal of length $L$,

$$
A_2(L) = \frac{i\omega d}{n_2c}A_1^2\,\frac{e^{i\Delta kL}-1}{i\Delta k} = \frac{i\omega d}{n_2c}A_1^2\,L\,e^{i\Delta kL/2}\,\frac{\sin(\Delta kL/2)}{\Delta kL/2} .
$$

Converting amplitudes to intensities, with $|A_1|^4 = 4I_1^2/(n_1\varepsilon_0c)^2$,

$$
\frac{I_2}{I_1} = \eta_0\left[\frac{\sin(\Delta kL/2)}{\Delta kL/2}\right]^2, \qquad \eta_0 = \frac{2\omega^2d^2L^2I_1}{n_1^2n_2\varepsilon_0c^3} .
$$

- The efficiency is proportional to $I_1$, so $I_2 \propto I_1^2$. Focusing the beam, or concentrating the energy in short pulses, helps.
- If $\Delta k = 0$ it grows as $L^2$: all layers add their *amplitudes* in step.
- If $\Delta k \ne 0$ the intensity varies as $\sin^2(\Delta kL/2)$. It is largest after the **coherence length**

$$
L_c = \frac{\pi}{|\Delta k|} = \frac{\lambda}{4|n_2-n_1|} ,
$$

with $\lambda$ the vacuum wavelength of the fundamental, and returns to zero after $2L_c$. Beyond $L_c$, the light at $2\omega$ is turned back into light at $\omega$.

![Left: intensity of the second harmonic against distance, for weak conversion, in units of the coherence length. With phase matching (solid) it grows as the square of the distance; without it (dashed) it rises and falls and never exceeds a small value. Right: with phase matching and strong conversion, the fraction of the power at the double frequency (solid) tends to one while the fundamental (dashed) is used up. The unit is the distance at which the weak-conversion formula would give 100 per cent.](../../../figures/optics/nonlinear-optics/second-harmonic-growth.svg)

## Strong conversion

When conversion is large, $A_1$ decreases. Let $\Delta k = 0$, so $n_1 = n_2 = n$, and choose $A_1$ real at $z = 0$, where $A_2 = 0$. The equations are then satisfied by $A_1 = u(z)$ and $A_2 = iv(z)$ with $u$, $v$ real:

$$
v' = \kappa u^2, \qquad u' = -\kappa uv, \qquad \kappa = \frac{\omega d}{nc} .
$$

The sum $u^2 + v^2 = u_0^2$ is constant, so $v' = \kappa(u_0^2 - v^2)$. Separating the variables,

$$
\int_0^v\frac{\dd v}{u_0^2-v^2} = \frac{1}{u_0}\,\mathrm{artanh}\,\frac{v}{u_0} = \kappa z \quad\Rightarrow\quad v = u_0\tanh(\kappa u_0z) .
$$

The efficiency is

$$
\frac{I_2(L)}{I_1(0)} = \tanh^2\frac{L}{L_\text{NL}}, \qquad L_\text{NL} = \frac{1}{\kappa u_0} = \frac{nc}{\omega d\,u_0} .
$$

$L_\text{NL}$ is the conversion length. For $L \ll L_\text{NL}$ this is $(L/L_\text{NL})^2 = \eta_0$, the previous result. In principle, all the light of a perfectly matched plane wave can be converted.

## Worked examples

**Infrared to green.** Let $\lambda = 1064\unit{nm}$, $\omega = 1.77\times10^{15}\unit{rad/s}$, and let a crystal have $d = 3.0\unit{pm/V}$, $n = 1.80$ and $L = 10\unit{mm}$, values representative of common doubling crystals. With perfect phase matching:

| $I_1$ | $\eta_0$ | $\tanh^2\sqrt{\eta_0}$ |
|---|---|---|
| $10^{10}\unit{W/m^2}$ | $0.041$ | $0.039$ |
| $10^{11}\unit{W/m^2}$ | $0.41$ | $0.32$ |
| $10^{12}\unit{W/m^2}$ | $4.1$ | $0.93$ |

The weak-conversion formula fails in the third row, where it gives more light than there is. The highest intensity, $100\unit{MW/cm^2}$, is easy for a pulsed laser. A continuous one of $10\unit{W}$, focused to a waist radius of $30\unit{\mu m}$, reaches $7\times10^9\unit{W/m^2}$. That gives a few per cent at most, which is why such crystals are often placed *inside* a laser cavity, where the light is stronger.

**Without phase matching.** All transparent materials have dispersion, and normally $n_2 > n_1$. For $n_2 - n_1 = 0.02$ the coherence length is $1064\unit{nm}/(4\times0.02) = 13\unit{\mu m}$. Even at $10^{12}\unit{W/m^2}$ the best efficiency is $\eta_0(L_c)\,(2/\pi)^2 = 3\times10^{-6}$, whatever the thickness of the crystal, instead of $93\%$.

**How exact must the matching be?** The factor $[\sin x/x]^2$ falls to one half at $x = 1.39$. For $L = 10\unit{mm}$ this means $\Delta k = 278\unit{m^{-1}}$, or $|n_2-n_1| = 2.4\times10^{-5}$. The indices must agree to the fifth decimal place, which in practice requires control of the angle and temperature of the crystal.

## Checks and limiting cases

- **Dimensions.** $\kappa u_0$ is $\mathrm{s^{-1}\cdot(m/V)\cdot(V/m)/(m\,s^{-1})} = \mathrm{m^{-1}}$. $\eta_0$ is its square times $L^2$, a pure number.
- **No nonlinearity.** For $d = 0$ the amplitudes are constant.
- **Short crystal.** For $L \ll L_c$ the factor $\sin x/x$ is 1. A crystal thinner than a few micrometres does not need phase matching, but the light it gives is weak.
- **Numerical test.** Integrating the two equations for the third row gives $0.931$, and $I_1 + I_2$ constant.

## Common mistakes and limits

- **Confusing it with fluorescence.** The atoms are not excited to a level and do not wait. The new wave has a definite phase relation with the original one and forms a beam.
- **Thinking that a thicker crystal always gives more.** Without phase matching, $2L_c$ gives nothing.
- **Reading $2\omega$ as two photons that stick together.** The photon picture correctly gives the energy balance, but the growth with $L^2$ is an effect of interference between waves.
- **Confusing the coherence length $L_c$** with that of the light source, which measures how long a wave stays in phase with itself.
- **Forgetting the real beam.** Formulas are for plane waves. A focused beam spreads beyond its Rayleigh range, and in a birefringent crystal the two beams may drift apart. Short pulses at $\omega$ and $2\omega$ also separate, because their group velocities differ.

## Connections

The page sums over a whole crystal the source found in [second-order susceptibility](second-order-susceptibility.md). *Phase matching* shows how $\Delta k = 0$ is achieved in spite of dispersion, for example with the two indices of a birefringent crystal. The same pair of equations, with three waves, describes sum and difference frequencies. Since the effect requires the absence of inversion symmetry, it also serves as a probe of surfaces and of ordered biological tissue under the microscope.
