---
id: experimental-methods/modern-physics-laboratory/spectroscopy-experiments
title: Spectroscopy experiments
summary: "Measurement of atomic emission and absorption spectra with prisms, gratings and spectrometers."
prerequisites: []
tags: [modern-physics-laboratory, spectroscopy, diffraction-grating, hydrogen-spectrum, rydberg-constant, spectrometer]
aliases: [esperimenti di spettroscopia, misura della costante di Rydberg]
references:
  - title: "Balmer series"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Balmer_series"
    license: "CC-BY-SA-4.0"
    note: "Balmer's empirical formula of 1885; air wavelengths of the red, blue-green and violet hydrogen lines (656.28, 486.14, 434.05 nm)."
  - title: "Fraunhofer lines"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Fraunhofer_lines"
    license: "CC-BY-SA-4.0"
    note: "Fraunhofer's 1814 map of solar dark lines, their match with emission lines by Kirchhoff and Bunsen about 45 years later, absorption by cooler gas, sodium doublet wavelengths."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Pass sunlight through a prism and you get a continuous band of colours. Do the same with the pink glow of a hydrogen discharge tube and the band collapses into a few sharp, isolated lines: one red, one blue-green, one or two violet. The colours are always the same, whatever the tube, and no other element has the same set. A line spectrum is a fingerprint of the atom, and more: each line is the difference between two of the atom's energy levels. Measure the wavelengths and you have measured the level scheme.

The experiment is a chain of three steps. An instrument turns wavelength into angle, a calibration turns angle back into wavelength, and a simple formula turns wavelength into energy.

## What the lines tell us

An isolated atom can have only certain energies $E_1<E_2<\dots$ When it passes from an upper level $E_a$ to a lower one $E_b$, it can emit a photon that carries the difference:

$$
h\nu = \frac{hc}{\lambda} = E_a - E_b .
$$

Here $h$ is Planck's constant, $c$ the speed of light, $\nu$ the frequency and $\lambda$ the wavelength in vacuum. With energies in electronvolts, $\lambda = 1239.8\unit{eV\,nm}/(E_a-E_b)$: visible lines correspond to differences of about $1.7$ to $3\unit{eV}$.

- **Emission.** Atoms in a discharge or flame are excited by collisions and emit bright lines on a dark ground.
- **Absorption.** Cool gas in front of a source of continuous light absorbs photons of the same energies and re-emits them in all directions, or loses the energy in collisions. The transmitted beam shows dark lines. Only transitions that start from an occupied level appear, so an absorption spectrum has usually fewer lines than an emission spectrum.

Joseph Fraunhofer catalogued dark lines in the solar spectrum in the 1810s. Around 1860 Gustav Kirchhoff and Robert Bunsen showed that they coincide with the bright lines of known elements.

**Hydrogen** is the simplest case. Its visible lines obey a formula found by Johann Balmer in 1885, written today as

$$
\frac1\lambda = R_\text{H}\left(\frac{1}{2^2}-\frac{1}{n^2}\right),\qquad n = 3, 4, 5, \dots
$$

with the Rydberg constant for hydrogen $R_\text{H} = 1.09678\times10^7\unit{m^{-1}}$. It corresponds to energy levels $E_n = -hcR_\text{H}/n^2 = -13.6\unit{eV}/n^2$, and to transitions that end on $n=2$.

## The grating spectrometer

Light from the lamp enters through a narrow **slit** placed at the focus of the **collimator** lens, which turns it into a parallel beam. The beam falls on a transmission **grating**, a plate with parallel slits a distance $d$ apart. A **telescope** on a rotating arm collects the light leaving at angle $\theta$ and forms an image of the slit. Each spectral line is such an image, one for each wavelength.

At normal incidence, light from neighbouring slits differs in path by $d\sin\theta$. All slits reinforce each other when this is a whole number $m$ of wavelengths (the **order**):

$$
d\sin\theta = m\lambda .
$$

**Reading both sides.** The zero of the angular scale is never exactly known, and the grating is never exactly perpendicular to the beam. Suppose the beam arrives at a small angle $i$ from the normal. The path difference is then $d(\sin\theta'-\sin i)$, where $\theta'$ is the angle of the diffracted beam from the normal. For the same order on the two sides,

$$
\sin\theta'_+ = \frac{m\lambda}{d}+\sin i,\qquad \sin\theta'_- = \frac{m\lambda}{d}-\sin i ,
$$

with both angles counted positive outwards. Measured from the direct beam, the deviations are $D_+ = \theta'_+-i$ and $D_- = \theta'_-+i$. Their average is $\bar D = (\theta'_++\theta'_-)/2$. Adding the two equations and using $\sin a+\sin b = 2\sin\frac{a+b}2\cos\frac{a-b}2$,

$$
\sin\bar D\,\cos\frac{\theta'_+-\theta'_-}{2} = \frac{m\lambda}{d} .
$$

The cosine differs from 1 only by a term of second order in $i$. For $i=1^\circ$ and the red hydrogen line on a grating of $600$ lines per millimetre, one side alone gives a wavelength wrong by $2.2$ to $2.5\unit{nm}$, too large on one side and too small on the other. The average is wrong by only $0.12\unit{nm}$. And since $2\bar D$ is the angle *between* the two telescope positions, the zero of the scale drops out completely.

**Resolution.** If $N$ slits are illuminated, two wavelengths $\Delta\lambda$ apart can be separated when

$$
\frac{\lambda}{\Delta\lambda}\lesssim mN ,
$$

provided that the entrance slit is narrow enough. A wide slit gives brighter but broader lines.

## The prism spectrometer

A prism bends light because the refractive index of glass depends on wavelength, more strongly for violet than for red. It sends all the light into a single spectrum, brighter than one order of a grating. But there is no simple exact law connecting angle and wavelength, so a prism must be **calibrated**. One measures the angles of known lines, for example those of mercury at $435.8$, $546.1$, $577.0$ and $579.1\unit{nm}$, draws a smooth curve through them, and reads unknown wavelengths from it. Calibration with known lines is good practice for a grating too, since the engraved value of $d$ is often only approximate.

## Worked example: the Rydberg constant

A grating with $600$ lines per millimetre ($d = 1666.7\unit{nm}$) shows three hydrogen lines in first order. The half-angles between left and right positions are read to one arcminute (illustrative data). The wavelength in air is $\lambda_\text{air} = d\sin\bar D$, with uncertainty $d\cos\bar D\,u(\bar D)$, the angle being in radians. The vacuum wavelength is $1.00028$ times longer.

| line | $n$ | $\bar D$ | $\lambda_\text{air}$ (nm) | $\frac14-\frac1{n^2}$ | $R_\text{H}$ ($10^7\unit{m^{-1}}$) |
|---|---|---|---|---|---|
| red, H$\alpha$ | 3 | $23^\circ12'$ | $656.6\pm0.4$ | $0.1389$ | $1.0963\pm0.0007$ |
| blue-green, H$\beta$ | 4 | $16^\circ57'$ | $485.9\pm0.5$ | $0.1875$ | $1.0973\pm0.0010$ |
| violet, H$\gamma$ | 5 | $15^\circ06'$ | $434.2\pm0.5$ | $0.2100$ | $1.0965\pm0.0012$ |

Each line gives its own value, $R_\text{H} = 1/[\lambda(\frac14-\frac1{n^2})]$. That the three agree is the real test of Balmer's formula. Their weighted mean is

$$
R_\text{H} = (1.0966\pm0.0005)\times10^7\unit{m^{-1}} ,
$$

which agrees with the accepted $1.09678\times10^7\unit{m^{-1}}$. The energy needed to ionize hydrogen from its ground state follows: $hcR_\text{H} = 13.60\unit{eV}$.

![Left: the spectrometer seen from above. Lens L1 makes a parallel beam from the light of the slit; the grating G sends one wavelength to both sides at the same angle, and the telescope is read in the two positions. Right: the inverse vacuum wavelengths of the three lines of the example against the Balmer term. They lie on a line through the origin whose slope is the Rydberg constant; the error bars are smaller than the points](../../../figures/experimental-methods/modern-physics-laboratory/grating-spectrometer-balmer.svg)

**The error budget.** One arcminute is $2.9\times10^{-4}\unit{rad}$ and contributes about $0.1\%$ to each wavelength. An error of $0.1\%$ in $d$ would shift all three results together, and the scatter would not reveal it. The correction from air to vacuum, $0.03\%$, is just below what this experiment can see.

## Worked example: resolving two close lines

**Sodium doublet.** The yellow lines at $589.00$ and $589.59\unit{nm}$ need $\lambda/\Delta\lambda\approx1000$. In first order about $1000$ slits must be illuminated, less than $2\unit{mm}$ of our grating.

**Deuterium.** The heavier nucleus of deuterium moves less, which shifts the red line by $0.18\unit{nm}$ to shorter wavelength. Here $\lambda/\Delta\lambda\approx3700$, so a beam at least $6\unit{mm}$ wide is needed in first order, with a slit narrow enough to profit from it.

No line is infinitely sharp, however good the instrument. The thermal motion of the atoms spreads the wavelengths by the Doppler effect. For hydrogen at $300\unit{K}$ the full width of the red line at half maximum is $0.008\unit{nm}$, far below the resolution here but important in better instruments.

## Checks

- **Dimensions.** $d\sin\theta/m$ is a length. In Balmer's formula both sides are inverse lengths.
- **Series limit.** As $n\to\infty$, $\lambda\to4/R_\text{H} = 364.7\unit{nm}$, in the near ultraviolet. The lines crowd together toward this limit.
- **Highest order.** Since $\sin\theta\le1$, orders above $d/\lambda$ do not exist. With $d=1667\unit{nm}$ the red line appears in first and second order only.

## Common mistakes and limits

- **Mixing up orders.** In higher orders different wavelengths overlap: second-order violet at $434\unit{nm}$ falls where first-order light of $868\unit{nm}$ would. Start from the direct beam and count.
- **Expecting Balmer lines in absorption from cold hydrogen.** They start from $n=2$, $10.2\unit{eV}$ above the ground state, a level practically empty at room temperature. They appear in stars whose atmospheres are hot enough to populate it.
- **Using the small-angle approximation.** At $23^\circ$, $\sin\theta$ and $\theta$ differ by almost $3\%$.
- **Counting unknown lines as hydrogen.** Molecular hydrogen in the tube adds many faint lines, and impurities add their own.
- **Looking directly at an ultraviolet lamp.** Mercury lamps emit ultraviolet light that harms the eyes; they must be shielded.
- **Expecting Balmer's formula for other atoms.** It holds for one-electron systems (with a rescaled constant). Even in hydrogen each line has a [fine structure](../../atomic-molecular-optical-physics/one-electron-atoms/fine-structure.md), invisible with this spectrometer.

## Connections

The grating and its resolution are introduced among the [optics experiments](../classical-laboratory/optics-experiments.md), and the bending of light by the prism is the law of [refraction](../../optics/geometrical-optics/reflection-and-refraction.md). The *Franck-Hertz experiment* finds the same quantized levels by electron collisions instead of light. High-resolution versions of this measurement reveal the [Zeeman effect](../../atomic-molecular-optical-physics/one-electron-atoms/zeeman-effect.md) and the [Lamb shift](../../atomic-molecular-optical-physics/one-electron-atoms/lamb-shift.md).
