---
id: optics/nonlinear-optics/third-order-susceptibility
title: Third-order susceptibility
summary: Cubic dependence of polarization on the field, present in all media, leading to intensity-dependent effects.
prerequisites: [optics/nonlinear-optics/second-order-susceptibility]
tags: [optics, nonlinear-optics, susceptibility, four-wave-mixing, third-harmonic, two-photon-absorption]
aliases: [suscettività del terzo ordine, suscettività non lineare del terzo ordine, suscettività cubica]
references:
  - title: "refractiveindex.info database: fused silica (n2, compilation)"
    author: M. N. Polyanskiy and contributors (data of D. Milam)
    url: https://raw.githubusercontent.com/polyanskiy/refractiveindex.info-database/main/database/data/main/SiO2/n2/Milam.yml
    license: CC0-1.0
    note: Nonlinear index 2.74e-20 m2/W at 1053 nm, the upper end of the range quoted for silica.
  - title: "refractiveindex.info database: fused silica (n2, Z-scan)"
    author: M. N. Polyanskiy and contributors (data of R. DeSalvo et al.)
    url: https://raw.githubusercontent.com/polyanskiy/refractiveindex.info-database/main/database/data/main/SiO2/n2/DeSalvo.yml
    license: CC0-1.0
    note: Nonlinear index 2.14e-20 m2/W at 1064 nm, the lower end of the range quoted for silica.
  - title: "refractiveindex.info database: fused silica (n)"
    author: M. N. Polyanskiy and contributors (data of I. H. Malitson)
    url: https://raw.githubusercontent.com/polyanskiy/refractiveindex.info-database/main/database/data/main/SiO2/nk/Malitson.yml
    license: CC0-1.0
    note: Dispersion formula, used for the indices at 1064 and 355 nm and the third-harmonic coherence length.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Symmetry can switch off the quadratic response of a material, and in glass, water or air it does. It cannot switch off the next term. Push an electron to the right or to the left with the same strong force. In a symmetric medium the two displacements are equal and opposite, but nothing obliges them to be exactly *proportional* to the force. If the binding is a little softer or stiffer at large amplitude, the response contains the cube of the field. The cube, unlike the square, changes sign with the field, as a symmetric medium requires.

The cube of an oscillation is $\cos^3\omega t = \tfrac34\cos\omega t+\tfrac14\cos3\omega t$. The second part is light at three times the frequency. The first is more important. It has the *same* frequency as the light that produces it, and is proportional to the intensity. So it acts as a change of the refractive index caused by the light itself. Such effects are tiny at each point, but in an optical fibre they can accumulate over kilometres.

## Definition

As for the [second-order susceptibility](second-order-susceptibility.md), expand the polarization $P$, in $\mathrm{C/m^2}$, in powers of the electric field $E$, in $\mathrm{V/m}$. For a field along one direction and an instantaneous response, the cubic term is

$$
P^{(3)} = \varepsilon_0\chi^{(3)}E^3 .
$$

$\chi^{(3)}$ is the **third-order susceptibility**, in $\mathrm{m^2/V^2}$. The response is instantaneous only if all the frequencies involved, their sums and differences included, are far from the resonances of the medium. In general $\chi^{(3)}$ is a function $\chi^{(3)}(\omega_4;\omega_1,\omega_2,\omega_3)$, with $\omega_4 = \omega_1+\omega_2+\omega_3$, where a negative frequency stands for a wave that enters with the opposite sign.

**Symmetry.** Invert the medium: $E \to -E$, $P \to -P$. The law becomes $-P = \varepsilon_0\chi^{(3)}(-E)^3 = -\varepsilon_0\chi^{(3)}E^3$, which is the original one. Inversion places no restriction. In media with inversion symmetry $\chi^{(3)}$ is the first nonlinear term, and no medium is excluded.

## Which frequencies appear

**One wave.** For $E = E_1\cos\omega_1t$,

$$
P^{(3)} = \varepsilon_0\chi^{(3)}E_1^3\left(\tfrac34\cos\omega_1t+\tfrac14\cos3\omega_1t\right) .
$$

**Two waves.** For $E = E_1\cos\omega_1t+E_2\cos\omega_2t$ the cube contains $E_1^3\cos^3\omega_1t$ and $3E_1^2E_2\cos^2\omega_1t\cos\omega_2t$, plus the same with 1 and 2 exchanged. Use $\cos^2\omega_1t = \tfrac12+\tfrac12\cos2\omega_1t$ and the product formula for cosines:

$$
3\cos^2\omega_1t\cos\omega_2t = \tfrac32\cos\omega_2t+\tfrac34\cos(2\omega_1+\omega_2)t+\tfrac34\cos(2\omega_1-\omega_2)t .
$$

| Frequency | Amplitude of $P^{(3)}/(\varepsilon_0\chi^{(3)})$ | Effect |
|---|---|---|
| $3\omega_1$ | $\tfrac14E_1^3$ | third-harmonic generation |
| $\omega_1$ | $\tfrac34E_1^3$ | index changed by the wave itself |
| $\omega_1$ | $\tfrac32E_2^2E_1$ | index changed by the other wave |
| $2\omega_1\pm\omega_2$ | $\tfrac34E_1^2E_2$ | four-wave mixing |

The other rows follow by exchanging 1 and 2. Note that the effect of one wave on *another* is twice the effect on itself, for equal amplitudes, parallel fields and different frequencies. The factor counts permutations: two distinct waves can be combined in more ways than one wave with itself.

If $\omega_1$ and $\omega_2$ are close, $2\omega_1-\omega_2$ and $2\omega_2-\omega_1$ fall right beside them. In a fibre that carries many channels at equally spaced frequencies, these products land on other channels and disturb them.

**A static field.** Let the second field be constant, $E_\text{s}$. The term linear in the wave is $3\varepsilon_0\chi^{(3)}E_\text{s}^2E_1\cos\omega_1t$. The relative permittivity changes by $3\chi^{(3)}E_\text{s}^2$, and the index by $\Delta n = 3\chi^{(3)}E_\text{s}^2/(2n)$: the **electro-optic Kerr effect**, quadratic in the voltage. The $\chi^{(3)}$ involved here can differ from the optical one, because a static field also moves ions and rotates molecules.

![Left: energy diagrams of three third-order processes. Solid levels are real states, dashed ones are not states of the medium and only mark sums of photon energies. Three photons merge into one; two photons are replaced by two others, one of them emitted into a second wave already present; two photons are absorbed together. Right: amplitudes contained in the cube of a field made of two waves of equal amplitude and nearby frequencies. New lines appear on both sides of the original pair and near three times the frequency.](../../../figures/optics/nonlinear-optics/cubic-response-frequencies.svg)

## Index and absorption that depend on the light

Let a single wave $\mathrm{Re}\,[A(z)\,e^{i(kz-\omega t)}]$ travel through a medium of index $n$. Its cubic polarization at $\omega$ has the amplitude $\tfrac34\varepsilon_0\chi^{(3)}|A|^2A$. This has the same form as a linear polarization $\varepsilon_0\,\Delta\chi\,A$ with

$$
\Delta\chi = \tfrac34\chi^{(3)}|A|^2 .
$$

If $\chi^{(3)}$ is real, then $n^2$ changes by $\Delta\chi$, and since $\Delta(n^2) \approx 2n\,\Delta n$,

$$
\Delta n = \frac{3\chi^{(3)}}{8n}|A|^2 .
$$

The change is proportional to the intensity $I = \tfrac12n\varepsilon_0c|A|^2$. This is the *optical Kerr effect*.

Near a resonance $\chi^{(3)}$ is complex. A complex index change $\Delta n$ multiplies the wave by $e^{i\omega\Delta n\,z/c}$, so its imaginary part changes the intensity at the rate $-2(\omega/c)\,\mathrm{Im}\,\Delta n$ per unit length. Inserting $|A|^2 = 2I/(n\varepsilon_0c)$,

$$
\frac{\dd I}{\dd z} = -\beta I^2, \qquad \beta = \frac{3\omega\,\mathrm{Im}\,\chi^{(3)}}{2n^2\varepsilon_0c^2} .
$$

For $\beta > 0$ this describes **two-photon absorption**. It occurs when $2\hbar\omega$ matches a transition which a single photon has not enough energy to excite. The solution is $I(z) = I_0/(1+\beta I_0z)$, not an exponential. Because the rate goes as $I^2$, it is concentrated where a beam is focused, and this is what makes two-photon microscopes sharp in depth.

## Where it comes from: a spring that softens

Take the Lorentz oscillator with a symmetric correction to the restoring force:

$$
\ddot x+\Gamma\dot x+\omega_0^2x+b\,x^3 = -\frac em\,\mathrm{Re}\left(E_0e^{-i\omega t}\right) ,
$$

with $b$ in $\mathrm{m^{-2}\,s^{-2}}$, positive if the spring stiffens. The field of the neighbouring dipoles on each electron is neglected. The potential energy, $\tfrac12m\omega_0^2x^2+\tfrac14mbx^4$, is even. Assume $|b|x^2 \ll \omega_0^2$ and write $x = x_1+x_3$, with $x_1$ of first and $x_3$ of third order in $E_0$. With $D(\omega) = \omega_0^2-\omega^2-i\Gamma\omega$, the first order is

$$
x_1 = \mathrm{Re}\left(Xe^{-i\omega t}\right), \qquad X = -\frac em\,\frac{E_0}{D(\omega)} .
$$

At third order the small term contains only $x_1$: $\ddot x_3+\Gamma\dot x_3+\omega_0^2x_3 = -b\,x_1^3$. Expanding the cube of $\tfrac12(Xe^{-i\omega t}+X^*e^{i\omega t})$,

$$
x_1^3 = \tfrac14\,\mathrm{Re}\left(X^3e^{-3i\omega t}\right)+\tfrac34\,\mathrm{Re}\left(|X|^2Xe^{-i\omega t}\right) .
$$

Each part drives the linear oscillator at its own frequency. At $3\omega$ the displacement has the amplitude $-bX^3/[4D(3\omega)]$. With $N$ electrons per unit volume $P = -Nex$, so

$$
P_{3\omega} = \frac{Neb}4\,\frac{X^3}{D(3\omega)} = -\frac{Ne^4b}{4m^3}\,\frac{E_0^3}{D(\omega)^3D(3\omega)} .
$$

From the definition it is $\tfrac14\varepsilon_0\chi^{(3)}E_0^3$. Therefore

$$
\chi^{(3)}(3\omega;\omega,\omega,\omega) = -\frac{Ne^4b}{\varepsilon_0m^3}\,\frac1{D(\omega)^3D(3\omega)} .
$$

The part at $\omega$ gives in the same way $\chi^{(3)}(\omega;\omega,-\omega,\omega) = -Ne^4b/[\varepsilon_0m^3D(\omega)^3D(-\omega)]$, where $D(-\omega) = D(\omega)^*$. Far below resonance both tend to $-Ne^4b/(\varepsilon_0m^3\omega_0^8)$. The sign is negative for a stiffening spring and positive for a softening one. In transparent glasses the index usually *rises* with intensity, so there the effective spring softens.

## The direction of the field

For vectors, $P_i = \varepsilon_0\sum\chi^{(3)}_{ijkl}E_jE_kE_l$ has 81 coefficients. In an isotropic medium with an instantaneous response, only one number is left. $\vec P$ can be built only from $\vec E$ itself, and the only cubic vector is

$$
\vec P^{(3)} = \varepsilon_0\chi^{(3)}(\vec E\cdot\vec E)\,\vec E .
$$

For *circular* polarization $\vec E\cdot\vec E = E_0^2$ is constant in time. The response is then exactly at $\omega$, and an isotropic medium lit by circular light produces no third harmonic. The index changes by $\Delta n = \chi^{(3)}E_0^2/(2n)$ with $I = n\varepsilon_0cE_0^2$. At equal intensity this is $\tfrac23$ of the change for linear polarization.

## Worked examples

**The order of magnitude.** Let the correction to the force equal the linear part at a displacement of one atomic distance, $|b| \approx \omega_0^2/d_a^2$. With the values used for $\chi^{(2)}$ ($d_a = 0.3\unit{nm}$, $N = 3.7\times10^{28}\unit{m^{-3}}$, $\omega_0 = 1.0\times10^{16}\unit{rad/s}$),

$$
|\chi^{(3)}| \approx \frac{Ne^4}{\varepsilon_0m^3\omega_0^6d_a^2} = 4\times10^{-23}\unit{m^2/V^2} .
$$

For fused silica, measurements of the index change near $1\unit{\mu m}$ correspond to about $1.6$ to $2.0\times10^{-22}\unit{m^2/V^2}$, a few times more. Below we use $1.9\times10^{-22}\unit{m^2/V^2}$. The estimate is $\chi^{(1)}/E_\text{at}^2$, where $E_\text{at} = m\omega_0^2d_a/e = 1.7\times10^{11}\unit{V/m}$ is the field that would pull an electron by $d_a$.

**A strong pulse in glass.** At $I = 1.0\times10^{16}\unit{W/m^2}$ ($1\unit{TW/cm^2}$), with $n = 1.45$, the field amplitude is $2.3\times10^9\unit{V/m}$, and $\Delta n = 2.6\times10^{-4}$. It seems negligible, but over one centimetre at $1064\unit{nm}$ the phase changes by $2\pi\,\Delta n\,L/\lambda = 15\unit{rad}$.

**Its third harmonic.** The indices of silica at $1064$ and $355\unit{nm}$ are $1.4496$ and $1.4761$. The source at $3\omega$ and the wave it creates fall out of step after $\pi/|3k_1-k_3| = \lambda/(6|n_3-n_1|) = 6.7\unit{\mu m}$. The amplitude equation of *second-harmonic generation*, with $P_{3\omega}$ as source, becomes $\dd A_3/\dd z = [3i\omega\chi^{(3)}/(8n_3c)]\,A_1^3\,e^{i\Delta kz}$. After that distance it gives an efficiency of only $4\times10^{-5}$. This is why powerful light at $3\omega$ is usually made in two quadratic steps, $\omega+\omega = 2\omega$ and $2\omega+\omega = 3\omega$.

## Checks and limiting cases

- **Dimensions.** $\chi^{(3)}E^2$ is a pure number. $\beta I$ is an inverse length, so $\beta$ is in $\mathrm{m/W}$.
- **Harmonic spring.** For $b = 0$ only $\chi^{(1)}$ remains.
- **Weak light.** $\Delta n \propto I$ vanishes with the intensity, and ordinary optics is recovered.
- **Numerical test.** Integrating the oscillator with $\omega = 0.4\,\omega_0$, $\Gamma = 0.1\,\omega_0$ and a correction of about $0.7\%$ of the force gives an amplitude at $3\omega$ which agrees with the formula within $1\%$.

## Common mistakes and limits

- **Mixing definitions.** Some authors include the factors $\tfrac34$ and $\tfrac14$ in $\chi^{(3)}$, or define amplitudes without the $\tfrac12$. Check before using a value, especially one in old electrostatic units.
- **Thinking that $\chi^{(3)}$ matters only where $\chi^{(2)} = 0$.** It is always there. In a medium without inversion symmetry, two quadratic steps in succession also imitate a cubic response.
- **Forgetting phase matching.** Third harmonic and four-wave mixing need it. The index change does not: a wave is always in step with itself.
- **Assuming an instantaneous response.** Vibrating or rotating molecules answer in femtoseconds to picoseconds, and heating is far slower. Values measured with long pulses may contain all of these.
- **Trusting the series at extreme fields.** Near $10^{18}\unit{W/m^2}$ atoms are ionised and the expansion in powers loses its meaning.

## Connections

The page adds to [second-order susceptibility](second-order-susceptibility.md) the first term that every medium has. The *optical Kerr effect* develops the index change into self-focusing and self-phase modulation. Together with *optical dispersion* it makes *optical solitons* possible, and it is the switch inside many lasers that work by *mode-locking*.
