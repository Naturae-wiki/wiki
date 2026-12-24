---
id: electromagnetism/electromagnetic-waves/waves-in-conductors
title: Waves in conductors
summary: Attenuation and skin depth of electromagnetic waves in conducting media.
prerequisites: [electromagnetism/electromagnetic-waves/plane-waves, electromagnetism/electric-current/ohms-law]
tags: [electromagnetism, electromagnetic-waves, skin-depth, skin-effect, conductors, attenuation]
aliases: [onde elettromagnetiche nei conduttori, profondità di penetrazione, effetto pelle]
references:
  - title: "RF Cavity Design"
    author: "E. Jensen"
    url: https://arxiv.org/abs/1601.05230
    license: CC-BY-4.0
    note: "Checked the surface resistance, its link with skin depth and conductivity, and its value for copper (about 8 milliohm at 1 GHz)."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A sheet of kitchen foil stops a radio signal almost completely, while a window pane that weighs hundreds of times more lets it through. A submarine cannot use ordinary radio, although the sea is full of water and water is transparent. The difference is made by charges that are free to move. The electric field of the wave drives a current. The current radiates in its turn, which sends most of the wave back from a good conductor, and it heats the material, which takes energy from the part that enters.

So in a conductor the wave does not go on for ever. Its amplitude falls exponentially, and the distance over which it falls to $1/e \approx 37\%$ is the **skin depth**. In metals it is remarkably short: less than a tenth of a millimetre for copper at $1\unit{MHz}$.

## The wave equation with a current

Consider a uniform, isotropic, linear medium at rest with permittivity $\varepsilon$, permeability $\mu$ and conductivity $\sigma$ (in $\mathrm{S/m}$), where the free current follows [Ohm's law](../electric-current/ohms-law.md), $\vec J = \sigma\vec E$. Treat the three constants as independent of frequency over the range of interest.

**Free charge does not stay inside.** From $\nabla\cdot\vec J = -\partial\rho/\partial t$ and $\nabla\cdot\vec E = \rho/\varepsilon$ we get $\partial\rho/\partial t = -(\sigma/\varepsilon)\rho$: any charge density in the interior dies away exponentially, whatever the wave does. (In good metals the time $\varepsilon/\sigma$ comes out shorter than the time between collisions of the electrons, so Ohm's law fails and the detail is different, but the charge still leaves quickly.) We may set $\rho = 0$ and $\nabla\cdot\vec E = 0$.

**The equation.** With the current, the Ampere-Maxwell law in the medium reads $\nabla\times\vec B = \mu\sigma\vec E + \mu\varepsilon\,\partial\vec E/\partial t$. Take the curl of Faraday's law, as for [waves in vacuum](plane-waves.md):

$$
\nabla\times(\nabla\times\vec E) = -\nabla^2\vec E = -\frac{\partial}{\partial t}(\nabla\times\vec B)\quad\Rightarrow\quad \nabla^2\vec E = \mu\varepsilon\frac{\partial^2\vec E}{\partial t^2} + \mu\sigma\frac{\partial\vec E}{\partial t}
$$

The new term, with a first derivative in time, is a friction term. If it dominates, the equation has the form of the [heat equation](../../differential-equations/partial-differential-equations/heat-equation.md): the field diffuses rather than travels.

## Complex wavenumber and skin depth

Look for a plane wave $\vec E = \text{Re}\,[\,\mathcal E_0\,e^{i(\tilde kz - \omega t)}\,]\,\uI$. Substitution gives

$$
\tilde k^2 = \mu\varepsilon\omega^2 + i\mu\sigma\omega
$$

For real $\omega$ the wavenumber must be complex. Write $\tilde k = k + i/\delta$, with $k$ and $\delta$ real and positive. Then

$$
\vec E = \text{Re}\left[\mathcal E_0\,e^{-z/\delta}\,e^{i(kz - \omega t)}\right]\uI
$$

a wave of wavelength $2\pi/k$ whose amplitude decays over the length $\delta$, the skin depth. Equate real and imaginary parts of $\tilde k^2$:

$$
k^2 - \frac{1}{\delta^2} = \mu\varepsilon\omega^2,\qquad \frac{2k}{\delta} = \mu\sigma\omega
$$

The modulus gives a third relation, $k^2 + 1/\delta^2 = |\tilde k^2| = \mu\varepsilon\omega^2\sqrt{1 + (\sigma/\varepsilon\omega)^2}$. Half the sum and half the difference with the first are

$$
k,\ \frac1\delta = \omega\sqrt{\frac{\mu\varepsilon}{2}}\left[\sqrt{1 + \left(\frac{\sigma}{\varepsilon\omega}\right)^2} \pm 1\right]^{1/2}
$$

with $+$ for $k$ and $-$ for $1/\delta$. Everything depends on the pure number $\sigma/\varepsilon\omega$, the ratio of the conduction current $\sigma E$ to the displacement current $\varepsilon\omega E$.

**Good conductor, $\sigma \gg \varepsilon\omega$.** The square root is about $\sigma/\varepsilon\omega$, the 1 can be neglected, and

$$
k \approx \frac1\delta,\qquad \delta \approx \sqrt{\frac{2}{\mu\sigma\omega}}
$$

The wave decays to $1/e$ within $\lambda/2\pi$ of its own wavelength, so hardly one oscillation can be seen. The depth falls as $1/\sqrt\omega$.

**Poor conductor, $\sigma \ll \varepsilon\omega$.** With $\sqrt{1 + x^2} \approx 1 + x^2/2$,

$$
k \approx \omega\sqrt{\mu\varepsilon},\qquad \delta \approx \frac2\sigma\sqrt{\frac\varepsilon\mu}
$$

The wave travels as in an insulator and fades slowly, over a depth that does not depend on frequency as long as $\sigma$ and $\varepsilon$ do not.

## The magnetic field and the energy

Faraday's law gives $\tilde k\,\mathcal E_0 = \omega\mathcal B_0$, with $\vec B$ along $y$. In a good conductor $\tilde k = (1 + i)/\delta = \sqrt2\,e^{i\pi/4}/\delta$, so

$$
\mathcal B_0 = \frac{\sqrt2}{\omega\delta}\,e^{i\pi/4}\,\mathcal E_0
$$

The magnetic field lags $45^\circ$ behind the electric one, an eighth of a period. It is also much larger than $E/c$, by the factor $\sqrt2\,c/(\omega\delta)$: almost all the field energy is magnetic.

Averaged over a cycle, the heat produced per unit volume is $\tfrac12\sigma E_0^2e^{-2z/\delta}$, with $E_0$ the amplitude just inside the surface. Per unit area of surface this adds up to

$$
P = \int_0^\infty\tfrac12\sigma E_0^2\,e^{-2z/\delta}\,\dd z = \tfrac14\sigma\delta E_0^2
$$

The total current per unit width is $\int\sigma\mathcal E_0e^{i\tilde kz}\,\dd z = i\sigma\mathcal E_0/\tilde k$, of size $K_0 = \sigma\delta E_0/\sqrt2$. In terms of it

$$
P = \tfrac12R_sK_0^2,\qquad R_s = \frac{1}{\sigma\delta}
$$

The **surface resistance** $R_s$, in ohms, is the resistance of a square of the material of thickness $\delta$. The surface dissipates as if the current flowed uniformly in a layer of that depth.

![Left: electric field (solid) and magnetic field (dotted, scaled to the same amplitude) inside a good conductor at one instant, against depth in skin depths. Both stay within the exponential envelope (dashed) and die out before completing one oscillation. Right: penetration depth of copper (solid) and of sea water (dashed) against frequency, on logarithmic scales, with constants taken independent of frequency. Both fall as the inverse square root, until in sea water, near 1 GHz, the displacement current takes over and the depth levels off](../../../figures/electromagnetism/electromagnetic-waves/skin-depth-and-decay.svg)

## Worked example: copper

With $\sigma = 1/(1.68\times10^{-8}\unit{\Omega\,m}) = 5.95\times10^7\unit{S/m}$ and $\mu = \mu_0$, the formula for a good conductor gives

| Frequency | $\delta$ | $R_s$ |
|---|---|---|
| $50\unit{Hz}$ | $9.2\unit{mm}$ | $1.8\unit{\mu\Omega}$ |
| $1\unit{MHz}$ | $65\unit{\mu m}$ | $0.26\unit{m\Omega}$ |
| $10\unit{GHz}$ | $0.65\unit{\mu m}$ | $26\unit{m\Omega}$ |

Even at $10\unit{GHz}$, taking $\varepsilon = \varepsilon_0$, $\sigma/\varepsilon\omega$ is $1.1\times10^8$: a good conductor indeed. The wavelength inside is $2\pi\delta = 4.1\unit{\mu m}$ instead of $3.0\unit{cm}$.

**A wire at high frequency.** The same happens to the current of a wire that carries alternating current: it crowds into the skin. A copper wire of radius $a = 1.0\unit{mm}$ has a resistance of $5.3\unit{m\Omega}$ per metre for steady current. At $1\unit{MHz}$, where $\delta \ll a$, the current uses only a ring of area about $2\pi a\delta$, and the resistance is about $\rho/(2\pi a\delta) = 41\unit{m\Omega}$ per metre, nearly eight times more. (The exact solution for a round wire gives 42.) At this frequency a hollow wire does as well as a solid one, provided its wall is several skin depths thick.

## Worked example: radio under the sea

Take sea water with $\sigma = 4\unit{S/m}$ and $\varepsilon = 80\,\varepsilon_0$, typical round values. The two currents are equal, $\sigma = \varepsilon\omega$, at $f = 0.90\unit{GHz}$.

- At $1\unit{MHz}$, $\sigma/\varepsilon\omega = 900$, and $\delta = 25\unit{cm}$.
- At $20\unit{kHz}$, $\delta = 1.8\unit{m}$. At a depth of $10\unit{m}$ the amplitude has fallen by $e^{-5.6} = 0.0036$.

This is why radio messages to submerged submarines need very low frequencies, and even then reach only shallow depths.

## Checks

- **Dimensions.** $\mu\sigma\omega$ has units $\mathrm{(V\,s/(A\,m))(A/(V\,m))(1/s)} = \mathrm{m^{-2}}$, so $\delta$ is a length.
- **Insulator.** For $\sigma \to 0$, $1/\delta \to 0$ and $k \to \omega\sqrt{\mu\varepsilon}$, the plane wave without loss.
- **Perfect conductor.** For $\sigma \to \infty$, $\delta \to 0$ and $R_s \to 0$: the field stays outside, without loss, and the current becomes a surface current.
- **Energy balance.** The mean energy flux (*Poynting's theorem*) entering the surface is $\frac{1}{2\mu}\text{Re}(\mathcal E_0\mathcal B_0^*) = \frac{E_0^2}{2\mu\omega\delta}$. With $1/(\mu\omega) = \sigma\delta^2/2$ it equals $\tfrac14\sigma\delta E_0^2$, exactly the heat $P$.

## Common mistakes and limits

- **Confusing amplitude and power.** Over a depth $\delta$ the field falls to $1/e = 0.37$ of its value, the power to $1/e^2 = 0.14$.
- **Thinking that a metal absorbs all it stops.** A good conductor *reflects* nearly everything; only the small part that enters is absorbed within the skin.
- **Forgetting $\mu$.** In iron $\mu$ can be hundreds of times $\mu_0$, and the skin depth is correspondingly smaller. It also depends on the field, so the formula is only a guide.
- **Using the static $\sigma$ at any frequency.** It holds while the period is long compared with the time between collisions, for copper below roughly $10^{12}\unit{Hz}$. In the visible the electrons respond quite differently.
- **Using Ohm's law when $\delta$ is shorter than the mean free path.** In very pure metals at low temperature the electron crosses the skin without colliding; the field it feels changes along its way and the local law $\vec J = \sigma\vec E$ fails (the *anomalous* skin effect).
- **Expecting shielding from static magnetic fields.** For $\omega \to 0$, $\delta \to \infty$: a non-magnetic conductor does not stop them.

## Connections

The page combines [plane waves](plane-waves.md) with [Ohm's law](../electric-current/ohms-law.md). A complex wavenumber is the same as a complex refractive index, the language used for absorption under *dispersion*. The reflection at the metal surface follows from the *Fresnel equations* with that index. Metal walls with small $R_s$ guide microwaves with little loss in *waveguides*.
