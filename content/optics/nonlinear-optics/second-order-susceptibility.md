---
id: optics/nonlinear-optics/second-order-susceptibility
title: Second-order susceptibility
summary: Quadratic dependence of polarization on the field, allowed in media without inversion symmetry.
prerequisites: [optics/optics-of-media/lorentz-oscillator-model]
tags: [optics, nonlinear-optics, susceptibility, anharmonic-oscillator, inversion-symmetry, frequency-mixing]
aliases: [suscettività del secondo ordine, suscettività non lineare del secondo ordine, suscettività quadratica]
references:
  - title: "Second-harmonic generation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Second-harmonic_generation"
    license: "CC-BY-SA-4.0"
    note: "No second harmonic in media with inversion symmetry (dipole approximation), signal from surfaces, crystals without inversion symmetry needed, exception of point group 432."
  - title: "Nonlinear optics"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Nonlinear_optics"
    license: "CC-BY-SA-4.0"
    note: "Expansion of the polarization in powers of the field; second-harmonic, sum- and difference-frequency generation, optical rectification; Pockels effect."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

In ordinary light, a piece of glass or crystal answers in proportion. Double the field, and the electrons move twice as far, always at the frequency of the light. This is why two beams cross without disturbing each other, and why red light stays red however thick the glass. But no real spring is perfect. Pull it hard enough and the force is no longer proportional to the stretch.

The intense field of a laser pulls the electrons of matter hard enough for the deviation to be seen. The first correction is proportional to the *square* of the field, and the square of an oscillation contains something new: $\cos^2\omega t = \tfrac12 + \tfrac12\cos2\omega t$, a constant and an oscillation at twice the frequency. A material with such a response can turn infrared light into green, mix two colours into a third, or change its refractive index under a voltage. There is one condition, and it concerns symmetry. The material must be able to tell one direction from its opposite.

## Definition

Let $E$ be the electric field, in $\mathrm{V/m}$, and $P$ the polarization, the dipole moment per unit volume, in $\mathrm{C/m^2}$. For now both lie along one direction. If the field is weak compared with those inside atoms, $P$ can be expanded in powers of $E$:

$$
P = \varepsilon_0\left(\chi^{(1)}E + \chi^{(2)}E^2 + \chi^{(3)}E^3 + \dots\right) .
$$

$\chi^{(1)}$ is the susceptibility of the [Lorentz model](../optics-of-media/lorentz-oscillator-model.md), a pure number. $\chi^{(2)}$ is the **second-order susceptibility**, in $\mathrm{m/V}$, usually given in $\mathrm{pm/V}$. In tables one often finds $d = \tfrac12\chi^{(2)}$.

Written like this, the relation assumes a response that is instantaneous. That is reasonable if all the frequencies involved are far below the resonances of the electrons and far above those of the ions. Otherwise $\chi^{(2)}$ depends on the frequencies, and one writes $\chi^{(2)}(\omega_3;\omega_1,\omega_2)$ for the response at $\omega_3 = \omega_1+\omega_2$ to fields at $\omega_1$ and $\omega_2$.

## Which frequencies appear

Let the field contain two waves, $E = E_1\cos\omega_1t + E_2\cos\omega_2t$. Using $\cos\alpha\cos\beta = \tfrac12[\cos(\alpha+\beta) + \cos(\alpha-\beta)]$,

$$
E^2 = \tfrac12\left(E_1^2 + E_2^2\right) + \tfrac12E_1^2\cos2\omega_1t + \tfrac12E_2^2\cos2\omega_2t + E_1E_2\cos(\omega_1+\omega_2)t + E_1E_2\cos(\omega_1-\omega_2)t .
$$

Multiplied by $\varepsilon_0\chi^{(2)}$, each term is a polarization that oscillates, and so can radiate, at its own frequency.

| Term | Process |
|---|---|
| $2\omega_1$, $2\omega_2$ | second-harmonic generation |
| $\omega_1 + \omega_2$ | sum-frequency generation |
| $\omega_1 - \omega_2$ | difference-frequency generation |
| constant | optical rectification |

If one of the two fields is static, $\omega_2 = 0$ and $E_2 = E_s$, the product term is $2\varepsilon_0\chi^{(2)}E_sE_1\cos\omega_1t$. It has the frequency of the light and adds to the linear response. The relative permittivity $n^2$ changes by $2\chi^{(2)}E_s$, and since $\Delta(n^2) \approx 2n\,\Delta n$,

$$
\Delta n = \frac{\chi^{(2)}E_s}{n} .
$$

The index changes in proportion to a voltage. This is the **Pockels effect**, used in fast light switches. Here $\chi^{(2)}$ is that for a static field, which also moves the ions, so its value can differ greatly from the optical one.

Which of these processes gives a strong beam depends on whether the waves radiated by different parts of the crystal add in phase, a question that $\chi^{(2)}$ alone does not answer.

## The role of symmetry

A medium has **inversion symmetry** if it looks the same after every point $\vec r$ is moved to $-\vec r$ about a suitable centre. Consider the quadratic term $P = \varepsilon_0\chi^{(2)}E^2$ in such a medium and invert everything. Field and polarization are vectors of the kind that changes sign: $E \to -E$, $P \to -P$. The medium has not changed, so $\chi^{(2)}$ is the same, and the law must read

$$
-P = \varepsilon_0\chi^{(2)}(-E)^2 = \varepsilon_0\chi^{(2)}E^2 = P .
$$

Therefore $P = 0$ for every field, and

$$
\chi^{(2)} = 0 .
$$

The same holds for all even orders, while the odd ones, starting with $\chi^{(3)}$, are allowed in every medium. Gases, ordinary liquids and glasses are excluded, because on average they have no preferred direction, and so are crystals such as sodium chloride, silicon and calcite. Quartz, lithium niobate and gallium arsenide lack a centre of inversion and have $\chi^{(2)} \ne 0$.

The argument assumes that the polarization at a point depends only on the field at that point. A *surface* breaks the symmetry even if the interior has it, so the surface of silicon does produce a weak second harmonic.

![Left: potential energy of a bound electron. In a symmetric medium (dashed) it is the same on both sides; in one without inversion symmetry (solid) one side is softer, and an electron with the energy of the horizontal line has the centre of its swing (dot) displaced. Right: the polarization produced by a sinusoidal field in the second case has flat troughs and sharp peaks; it is the sum of an oscillation at the frequency of the field, one at twice that frequency and a constant. The nonlinearity is strongly exaggerated.](../../../figures/optics/nonlinear-optics/anharmonic-potential-and-harmonics.svg)

## Where it comes from: a lopsided spring

Add to the Lorentz oscillator the first correction to the restoring force. With the symbols of that page,

$$
\ddot x + \Gamma\dot x + \omega_0^2x + a\,x^2 = -\frac em E(t) ,
$$

where $a$, in $\mathrm{m^{-1}\,s^{-2}}$, measures the asymmetry. The potential energy is $\tfrac12m\omega_0^2x^2 + \tfrac13max^3$. Symmetry requires it to be even in $x$, so $a = 0$ in a medium with inversion symmetry, in agreement with the general argument.

Let $E = \mathrm{Re}\,(E_0e^{-i\omega t})$ and let the correction be small, $|ax| \ll \omega_0^2$. Solve in steps: $x = x_1 + x_2$, with $x_1$ proportional to $E_0$ and $x_2$ to $E_0^2$.

**First order.** This is the Lorentz model. Writing $D(\omega) = \omega_0^2 - \omega^2 - i\Gamma\omega$,

$$
x_1 = \mathrm{Re}\left(Xe^{-i\omega t}\right), \qquad X = -\frac em\,\frac{E_0}{D(\omega)} .
$$

**Second order.** Collecting the terms in $E_0^2$, only $x_1$ enters the small quadratic term:

$$
\ddot x_2 + \Gamma\dot x_2 + \omega_0^2x_2 = -a\,x_1^2 .
$$

The motion $x_1$ acts as a force. Since $\mathrm{Re}\,z = \tfrac12(z + z^*)$,

$$
x_1^2 = \tfrac14\left(Xe^{-i\omega t} + X^*e^{i\omega t}\right)^2 = \tfrac12\,\mathrm{Re}\left(X^2e^{-2i\omega t}\right) + \tfrac12|X|^2 .
$$

The equation for $x_2$ is linear, so each part gives its own response. At the frequency $2\omega$ the oscillator responds with $1/D(2\omega)$, and at zero frequency with $1/D(0) = 1/\omega_0^2$:

$$
x_2 = -\frac a2\,\mathrm{Re}\left[\frac{X^2}{D(2\omega)}e^{-2i\omega t}\right] - \frac{a|X|^2}{2\omega_0^2} .
$$

**Polarization.** With $N$ electrons per unit volume, $P = -Nex$. The amplitude at $2\omega$ is

$$
P_{2\omega} = \frac{Nea}{2}\,\frac{X^2}{D(2\omega)} = \frac{Ne^3a}{2m^2}\,\frac{E_0^2}{D(\omega)^2D(2\omega)} .
$$

From the definition, $\varepsilon_0\chi^{(2)}E^2$ has the amplitude $P_{2\omega} = \tfrac12\varepsilon_0\chi^{(2)}E_0^2$ at $2\omega$. Comparing,

$$
\chi^{(2)}(2\omega;\omega,\omega) = \frac{Ne^3a}{\varepsilon_0m^2}\,\frac{1}{D(\omega)^2D(2\omega)} .
$$

It is large if either $\omega$ or $2\omega$ is close to the resonance, but then the material also absorbs.

**Miller's rule.** The linear susceptibility is $\chi^{(1)}(\omega) = Ne^2/[\varepsilon_0mD(\omega)]$. Eliminating the $D$'s,

$$
\chi^{(2)} = \frac{ma\varepsilon_0^2}{N^2e^3}\,\left[\chi^{(1)}(\omega)\right]^2\chi^{(1)}(2\omega) .
$$

It is found empirically that the coefficient in front varies much less from one crystal to another than $\chi^{(2)}$ itself. Hence a practical guide: among crystals without inversion symmetry, those with a high refractive index tend to be the more strongly nonlinear.

## Directions matter

$P$ and $E$ are vectors, and a crystal does not respond in the same way in all directions. The complete relation, for an instantaneous response, is

$$
P_i = \varepsilon_0\sum_{j,k}\chi^{(2)}_{ijk}E_jE_k, \qquad i,j,k \in \{x,y,z\} .
$$

There are 27 coefficients. As $E_jE_k = E_kE_j$, only the part symmetric in $j$ and $k$ matters, which leaves 18, and the symmetry of the crystal eliminates most of these. In gallium arsenide the only ones that survive have three different indices, all equal to one value $\chi$:

$$
P_x = 2\varepsilon_0\chi E_yE_z, \qquad P_y = 2\varepsilon_0\chi E_zE_x, \qquad P_z = 2\varepsilon_0\chi E_xE_y .
$$

A field along the $x$ axis of the cubic cell produces no quadratic polarization at all. One halfway between $x$ and $y$, with $E_x = E_y = E/\sqrt2$, produces $P_z = \varepsilon_0\chi E^2$, perpendicular to itself.

## Worked examples

**The size of the effect.** How large should $\chi^{(2)}$ be? The correction to the force should become as large as the linear part when the electron moves by about the distance $d_a$ between atoms: $a\,d_a^2 \approx \omega_0^2d_a$, so $a \approx \omega_0^2/d_a$. Take $d_a = 0.3\unit{nm}$, one responding electron in each volume $d_a^3$, so $N = 3.7\times10^{28}\unit{m^{-3}}$, and $\omega_0 = 1.0\times10^{16}\unit{rad/s}$. Well below resonance $D \approx \omega_0^2$, and

$$
\chi^{(2)} \approx \frac{Ne^3}{\varepsilon_0m^2\omega_0^4d_a} \approx 7\times10^{-12}\unit{m/V} = 7\unit{pm/V} .
$$

This is the right order of magnitude: real values range from below $1\unit{pm/V}$, as in quartz, to tens or hundreds of $\mathrm{pm/V}$.

**A laser against sunlight.** Take a crystal with $n = 2.2$ and $\chi^{(2)} = 50\unit{pm/V}$, typical of the largest coefficient of lithium niobate, and a pulse with $I = 1.0\times10^{13}\unit{W/m^2}$ ($1\unit{GW/cm^2}$). The field amplitude is $E_0 = \sqrt{2I/(n\varepsilon_0c)} = 5.9\times10^7\unit{V/m}$. The linear polarization has the amplitude $\varepsilon_0(n^2-1)E_0 = 2.0\times10^{-3}\unit{C/m^2}$, the one at $2\omega$ is $\tfrac12\varepsilon_0\chi^{(2)}E_0^2 = 7.6\times10^{-7}\unit{C/m^2}$, a ratio of $4\times10^{-4}$. It is small, but over millimetres of crystal its radiation can add up to a strong beam. For sunlight, $1\unit{kW/m^2}$, the ratio is smaller by $\sqrt{10^{10}} = 10^5$, about $4\times10^{-9}$. This is why the effect had to wait for the laser.

## Checks and limiting cases

- **Dimensions.** $Ne^2/(\varepsilon_0m)$ is in $\mathrm{s^{-2}}$. The remaining factor $ea/m$, divided by $D^3$, is in $\mathrm{C\,kg^{-1}\,m^{-1}\,s^{-2}\,s^6}$; multiplied by $\mathrm{s^{-2}}$ it is $\mathrm{C\,s^2/(kg\,m)} = \mathrm{m/V}$, because $1\unit{V} = 1\unit{kg\,m^2\,s^{-2}\,C^{-1}}$.
- **Symmetric spring.** For $a = 0$ only $\chi^{(1)}$ remains.
- **Reversed crystal.** Turning the crystal round changes the sign of $a$ and so of $\chi^{(2)}$, but not of $\chi^{(1)}$.

## Common mistakes and limits

- **Forgetting the factor $\tfrac12$.** Books define amplitudes and $\chi^{(2)}$ in different ways, and use $d = \chi^{(2)}/2$. Check the definition before using a value.
- **Thinking that lack of inversion symmetry guarantees an effect.** It is necessary. In a given direction, and in one class of cubic crystals in all directions, the second harmonic can still vanish.
- **Thinking that the atoms emit more light than they receive.** The energy at the new frequency is taken from the original waves.
- **Taking the model literally.** One electron on one spring gives the form and the order of magnitude. Actual values come from quantum mechanics or from measurement.
- **Extending the series too far.** It needs fields much weaker than those in atoms, and frequencies not too close to resonance.

## Connections

The page adds to the [Lorentz model](../optics-of-media/lorentz-oscillator-model.md) the first term of an [anharmonic oscillator](../../mechanics/oscillations/anharmonic-oscillations.md). *Second-harmonic generation* follows the wave radiated by $P_{2\omega}$ through the crystal, and *phase matching* explains how to make all its parts add up. *Third-order susceptibility* treats the next term, which no symmetry forbids.
