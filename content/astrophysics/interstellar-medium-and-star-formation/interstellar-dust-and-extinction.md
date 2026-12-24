---
id: astrophysics/interstellar-medium-and-star-formation/interstellar-dust-and-extinction
title: Interstellar dust and extinction
summary: Small solid grains that absorb, scatter and re-emit starlight, reddening and dimming distant objects.
prerequisites: [astrophysics/interstellar-medium-and-star-formation/interstellar-medium-phases]
tags: [astrophysics, interstellar-dust, extinction, reddening, color-excess, infrared-emission]
aliases: [polvere interstellare, estinzione interstellare, arrossamento interstellare]
references:
  - title: Extinction (astronomy)
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Extinction_(astronomy)
    license: CC-BY-SA-4.0
    note: Checked the history (Struve 1847, Trumpler 1930), R = 3.1, extinction per kiloparsec, over 30 magnitudes to the Galactic Centre, the 217.5 nm bump and the H-alpha/H-beta ratio 2.85.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Dark lanes cut across the Milky Way as if stars were missing there. They are not missing. Clouds full of tiny solid particles stand in front of them, like smoke in front of a lamp. Interstellar **dust** is only about 1 percent of the mass of the gas between the stars, yet it decides how much of the Galaxy we can see. Light crossing it is dimmed, and blue light more than red, as sunlight is by the haze at sunset. The combined loss by absorption and scattering is called **extinction**, and the change of colour **reddening**. The energy absorbed is not lost: the grains warm up and give it back in the far infrared.

## Extinction and optical depth

Let $I$ be the intensity of a beam at wavelength $\lambda$. In a length $\dd s$ it meets $n_\text d\,\dd s$ grains per unit area, where $n_\text d$ is their number density, and each removes light from an effective area $C_\text{ext}(\lambda)$, the **extinction cross-section**. So $\dd I = -n_\text dC_\text{ext}I\,\dd s$, and over the whole path

$$
I = I_0\,e^{-\tau_\lambda},\qquad \tau_\lambda = \int n_\text dC_\text{ext}\,\dd s,
$$

where $\tau_\lambda$ is the **optical depth**, a pure number. We neglect light scattered *into* the beam, which is right for a star, a point source.

Astronomers count in [magnitudes](../observational-foundations/magnitudes.md). The extinction $A_\lambda$ is the increase of apparent magnitude:

$$
A_\lambda = -2.5\log_{10}\frac{I}{I_0} = 2.5\,\tau_\lambda\log_{10}e = 1.086\,\tau_\lambda .
$$

An optical depth of 1 is thus about one magnitude. The distance modulus gains a term,

$$
m_\lambda-M_\lambda = 5\log_{10}\frac{d}{10\unit{pc}}+A_\lambda ,
$$

with $m_\lambda$ and $M_\lambda$ the apparent and absolute magnitudes and $d$ the distance.

## Reddening and how to measure it

The trouble with $A$ is that a dimmed star looks just like a more distant one. Colour gives it away. Since extinction differs between the blue band $B$ (near $440\unit{nm}$) and the visual band $V$ (near $550\unit{nm}$), the colour index of the star changes. The **colour excess** is

$$
E(B-V) = (B-V)_\text{observed}-(B-V)_\text{intrinsic} = A_B-A_V .
$$

The distance has cancelled. The intrinsic colour is known from the star's *spectral type*, which rests on lines and is hardly touched by dust. To go from the excess to the dimming itself one uses the ratio

$$
R_V = \frac{A_V}{E(B-V)},
$$

which depends on the kind of grains and not on how many there are. In the diffuse gas of the Milky Way its typical value is $3.1$. In some dense clouds it is larger, up to about 5.

![Left: extinction at each wavelength divided by that in the V band. Dust in diffuse gas (solid) dims the ultraviolet strongly, with a bump at 217.5 nm, and the infrared little. Dust with larger grains (dashed) gives a flatter curve. Right: computed spectrum of a star of 10 000 K, on a logarithmic scale, without dust and behind dust that removes 1 and 2 magnitudes in V. The blue side sinks more than the red side, so the star looks cooler](../../../figures/astrophysics/interstellar-medium-and-star-formation/extinction-curve-and-reddening.svg)

**Example 1: a distance corrected.** A blue star has $V = 10.6$ and $B = 11.6$. Its spectral type tells that the intrinsic values are $B-V = -0.20$ and $M_V = -3.0$. Then $E(B-V) = 1.0+0.20 = 1.20$ and $A_V = 3.1\times1.20 = 3.72$ magnitudes. Its distance is

$$
d = 10^{\,1+(10.6+3.0-3.72)/5}\unit{pc} = 950\unit{pc}.
$$

Without the correction we would have found $5250\unit{pc}$, too large by the factor $10^{3.72/5} = 5.5$.

**Example 2: reddened nebula.** In ionized hydrogen the lines H$\alpha$ ($656.3\unit{nm}$) and H$\beta$ ($486.1\unit{nm}$) have an intrinsic flux ratio near $2.85$ over a wide range of conditions. Suppose a nebula shows $4.0$. For the curve with $R_V = 3.1$, $A_{\mathrm H\alpha} = 0.818A_V$ and $A_{\mathrm H\beta} = 1.164A_V$, so

$$
2.5\log_{10}\frac{4.0}{2.85} = A_{\mathrm H\beta}-A_{\mathrm H\alpha} = 0.346\,A_V
\quad\Longrightarrow\quad A_V = 1.06 .
$$

The true H$\alpha$ flux is $10^{0.4\times0.818\times1.06} = 2.2$ times the one observed.

## What the extinction curve says about the grains

Write $C_\text{ext} = Q_\text{ext}\,\pi a^2$ for a grain of radius $a$. The **efficiency** $Q_\text{ext}$ depends mainly on the ratio of size to wavelength.

- **Large grains, $a\gg\lambda$.** $Q_\text{ext}\to2$: the grain blocks the light that hits it and diffracts an equal amount out of the beam. There is no dependence on colour. Large grains dim but do not redden.
- **Small grains, $a\ll\lambda$.** The grain is an oscillating dipole, whose strength is proportional to its volume. Absorption then gives $Q_\text{abs}\propto a/\lambda$, for a material whose optical constants vary little, and scattering $Q_\text{sca}\propto(a/\lambda)^4$, as for molecules in the sky.

In the visible, the observed curve rises roughly as $1/\lambda$. By itself this could come from tiny grains that only absorb. But dust also *scatters* visible light, about as much as it absorbs, as the bluish nebulae around some stars show, and tiny grains scatter very little. So the grains that matter there must lie between the two extremes, with $2\pi a\sim\lambda$, that is, $a\sim0.1\unit{\mu m}$. The continued rise in the ultraviolet needs still smaller grains, in large numbers. The bump at $217.5\unit{nm}$ is usually attributed to carbon-rich particles, though the exact carrier is debated. Features near $10$ and $18\unit{\mu m}$ reveal silicates. Dust is therefore a mixture of silicate and carbon grains with a broad range of sizes.

Growth of grains in dense clouds removes the smallest ones and flattens the curve, which is why $R_V$ is larger there. In the limit of only large grains $A_B = A_V$ and $R_V\to\infty$.

## How much dust there is

Measurements of hydrogen towards many stars show that dust and gas go together. In the diffuse gas near us, the number of hydrogen nuclei per unit area along the line of sight is about

$$
N_\mathrm H \approx 1.9\times10^{25}\unit{m^{-2}}\times A_V .
$$

**Consequence 1: extinction per kiloparsec.** At a mean density of $1\unit{cm^{-3}} = 10^6\unit{m^{-3}}$, a path of $1\unit{kpc} = 3.09\times10^{19}\unit m$ has $N_\mathrm H = 3.1\times10^{25}\unit{m^{-2}}$ and $A_V\approx1.6$. Averages quoted near the Galactic plane are $0.7$ to $1.8$ magnitudes per kiloparsec, the right size. Real dust is clumpy, so single directions differ greatly.

**Consequence 2: the mass of dust.** Assume spherical grains with $a = 0.1\unit{\mu m}$, density $\rho_\text g = 3000\unit{kg/m^3}$ and $Q_\text{ext} = 1.5$. Along a path with $N_\text d$ grains per unit area, $\tau = N_\text dQ_\text{ext}\pi a^2$, and the dust mass per unit area is

$$
\Sigma_\text d = N_\text d\,\frac43\pi a^3\rho_\text g = \frac{4a\rho_\text g}{3Q_\text{ext}}\,\tau .
$$

For $A_V = 1$, $\tau = 0.92$ and $\Sigma_\text d = 2.5\times10^{-4}\unit{kg/m^2}$. The gas in the same column, with $1.4$ hydrogen masses per nucleus to include helium, has $0.044\unit{kg/m^2}$. The ratio is $0.6$ percent, close to the 1 percent found by more complete models. It works because one gram of fine powder covers an enormous area. There is only about one such grain per $10^{12}$ hydrogen atoms.

**Seeing through.** The Galactic Centre lies behind more than 30 magnitudes of visual extinction: fewer than one photon in $10^{12}$ arrives. In the $K$ band at $2.2\unit{\mu m}$ the curve of the figure gives $0.114\times30 = 3.4$ magnitudes, so about 4 percent get through. This is why the stars around the central black hole were studied in the infrared.

## The energy comes back in the infrared

A grain settles at the temperature $T_\text d$ at which it emits as much as it absorbs. In starlight of energy density $u$, with mean absorption efficiency $\bar Q_\text{abs}$, it absorbs $\pi a^2\,c\,u\,\bar Q_\text{abs}$. It emits $4\pi a^2\bar Q_\text{em}\sigma T_\text d^4$, where $\sigma$ is the Stefan–Boltzmann constant. A perfect absorber in the average starlight near the Sun, $u\approx9\times10^{-14}\unit{J/m^3}$, would reach only $(cu/4\sigma)^{1/4} = 3.3\unit K$. But a grain much smaller than the emitted wavelength is a poor emitter. For silicates of $0.1\unit{\mu m}$ a common approximation is $\bar Q_\text{em}\approx1.3\times10^{-6}(T_\text d/1\unit K)^2$. With $\bar Q_\text{abs}\approx0.2$,

$$
T_\text d = \left(\frac{c\,u\,\bar Q_\text{abs}}{4\sigma\times1.3\times10^{-6}\unit{K^{-2}}}\right)^{1/6} \approx 16\unit K .
$$

The sixth root makes the result insensitive to the inputs. Wien's law puts the peak of a blackbody at $16\unit K$ near $180\unit{\mu m}$, in the far infrared. Galaxies return a substantial part of their starlight at such wavelengths.

## Checks and common mistakes

- **Dimensions.** $n_\text dC_\text{ext}$ is $\mathrm{m^{-3}\,m^2} = \mathrm{m^{-1}}$, so $\tau$ is a number. In $\Sigma_\text d$, $a\rho_\text g$ is $\mathrm{kg/m^2}$.
- **Limit $A_\lambda\to0$ as $\lambda\to\infty$.** Radio waves cross the whole Galaxy practically untouched by dust.
- **Reddening is not redshift.** Dust removes blue light but leaves every spectral line at its wavelength. A redshift moves the lines.
- **Mixing up $A_V$ and $E(B-V)$.** They differ by a factor of about 3.
- **Using $R_V = 3.1$ everywhere.** In a cloud with $R_V = 5$ this underestimates $A_V$ by 38 percent.
- **Treating a nebula like a star.** When dust is mixed with the source, or scatters light into the beam, the simple exponential does not hold.

Friedrich Georg Wilhelm Struve suspected in 1847 that starlight is lost on the way. Robert Trumpler proved it in 1930, by showing that distant star clusters look fainter than their apparent sizes would imply.

## Connections

Dust is one component of the [interstellar medium](interstellar-medium-phases.md), where it also heats the gas. The term $A$ enters all *astronomical distances* based on brightness. In *molecular clouds* dust shields the interior from ultraviolet light and provides the surfaces on which $\mathrm{H_2}$ forms; in *planet formation* it is the raw material.
