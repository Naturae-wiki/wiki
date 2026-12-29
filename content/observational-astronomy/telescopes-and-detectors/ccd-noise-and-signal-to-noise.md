---
id: observational-astronomy/telescopes-and-detectors/ccd-noise-and-signal-to-noise
title: Detector noise and the CCD signal-to-noise equation
summary: How photon noise from the source and sky, dark current and read noise combine in an astronomical CCD image, the resulting signal-to-noise equation, its read-noise and background-limited regimes, and how to solve it for an exposure time.
prerequisites: [observational-astronomy/telescopes-and-detectors/ccd-detectors, experimental-methods/instrumentation/noise-in-measurements]
tags: [astronomy, instrumentation, detectors, statistics]
aliases: [rapporto segnale-rumore, equazione del CCD, rumore di lettura]
references:
  - title: "Astronomy 2e, 6.3 Visible-Light Detectors and Instruments"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59821/index.cnxml
    license: CC-BY-4.0
    note: Checked that CCDs count photo-electrons per pixel and the quoted quantum efficiencies, 60 to 70 per cent typical and above 90 per cent for the best devices.
  - title: "A Practical Framework for Weight Map Construction in CCD Photometry"
    author: Liu and Fang
    url: https://arxiv.org/abs/2507.18679
    license: CC-BY-4.0
    note: Checked that independent noise variances add, that source, sky and dark electrons are Poisson, read noise Gaussian per pixel, and that counts are in electrons via the gain.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

An astronomical image is a set of electron counts, and every count is uncertain. Some of the uncertainty is in the light itself, because photons arrive at random; some is added by the detector, which leaks thermal electrons and cannot read out a charge packet without a little electronic noise. Whether a faint galaxy is detected, or how precisely a star's brightness is measured, depends on how these contributions add up against the signal. The CCD signal-to-noise equation does that bookkeeping, and turned around it tells an observer how long to expose.

## The four sources of noise

A [charge-coupled device](ccd-detectors.md) converts photons into electrons with a quantum efficiency below one, stores them pixel by pixel and reads them out. Four contributions reach a measurement made by adding up the electrons in a small aperture of $n_\text{pix}$ pixels around a star during an exposure of length $t$.

The star itself supplies $N_\ast = R_\ast t$ electrons, where $R_\ast$ is its detected rate in electrons per second, summed over the aperture. The sky, through airglow, scattered moonlight and unresolved sources, supplies $R_S$ electrons per second in every pixel. Thermal generation in the silicon supplies a dark current of $R_D$ electrons per second per pixel even in total darkness; cooling reduces it steeply. Finally, the output amplifier adds a random error to each pixel when it is read out, the read noise, with standard deviation $\sigma_R$ electrons, independent of the exposure time.

The first three are counting processes: electrons arrive independently and at a steady mean rate, so their numbers follow Poisson statistics, for which the variance equals the mean (see [noise in measurements](../../experimental-methods/instrumentation/noise-in-measurements.md), where this is shot noise). Read noise is not a count; it is an electronic fluctuation, well described by a Gaussian of fixed variance $\sigma_R^2$ per pixel per readout.

## Building the equation

Because the four sources are independent, their variances add. In the aperture the star contributes variance $R_\ast t$; the sky, dark current and read noise contribute $R_S t$, $R_D t$ and $\sigma_R^2$ in each of the $n_\text{pix}$ pixels. The total noise is the square root of the summed variance, and the signal-to-noise ratio is

$$
\frac{S}{N} = \frac{R_\ast t}{\sqrt{R_\ast t + n_\text{pix}\left(R_S t + R_D t + \sigma_R^2\right)}} .
$$

Every term under the root is a number of electrons squared, counted as electrons because Poisson variances are numbers; the ratio is dimensionless. Two practical points sit behind the formula. Counts must be in electrons, not in the analogue-to-digital units that a camera records: dividing by the gain in electrons per unit first would make the Poisson variance wrong. And the sky level in the aperture is not known exactly but estimated from a surrounding annulus of $n_B$ pixels, which inflates the background terms by a factor of about $1 + n_\text{pix}/n_B$; a large annulus keeps that factor close to one.

Since a small fractional error in flux corresponds to a magnitude error $\sigma_m = 2.5\log_{10}(e)\,(N/S) \approx 1.086/(S/N)$, a signal-to-noise ratio of $100$ means roughly a $0.01$ magnitude measurement.

## Three regimes

The behaviour with exposure time follows from which term dominates the denominator.

For a bright source, $R_\ast t$ dominates and $S/N \approx \sqrt{R_\ast t}$. This is the source-limited or photon-limited case, the best any detector can do: doubling the precision requires four times the exposure, or a telescope with four times the collecting area.

For a faint source on a bright sky with long exposures, the sky term dominates and $S/N \approx R_\ast \sqrt{t} / \sqrt{n_\text{pix} R_S}$. The dependence on $\sqrt t$ is the same, but now a smaller aperture, better seeing, which concentrates the star into fewer pixels, or a darker site all help directly.

For very short exposures or extremely faint sky, as in high-resolution spectroscopy where light is spread thinly over many pixels, the constant read-noise term dominates and $S/N \approx R_\ast t / (\sqrt{n_\text{pix}}\,\sigma_R)$, growing linearly with $t$. Here one long exposure beats many short ones of the same total time, because each readout adds its noise again. The boundary between read-noise and sky-limited operation, per pixel, comes when $R_S t \approx \sigma_R^2$.

![Signal-to-noise ratio against exposure time on logarithmic axes for the illustrative example: a star giving 100 electrons per second (solid blue) and a fainter star giving 5 electrons per second (dashed red), with sky 20 electrons per second per pixel, read noise 5 electrons and a 20-pixel aperture. The dotted lines show the faint star's read-noise-limited slope of one and sky-limited slope of one half.](../../../figures/observational-astronomy/telescopes-and-detectors/ccd-snr-versus-time.svg)

## Solving for the exposure time

Setting $S/N$ to a target value $\Sigma$ and squaring gives a quadratic in $t$:

$$
R_\ast^2\, t^2 - \Sigma^2\left[R_\ast + n_\text{pix}(R_S + R_D)\right] t - \Sigma^2 n_\text{pix}\sigma_R^2 = 0 ,
$$

whose positive root is the required exposure,

$$
t = \frac{\Sigma^2 B + \sqrt{\Sigma^4 B^2 + 4 R_\ast^2 \Sigma^2 n_\text{pix}\sigma_R^2}}{2R_\ast^2},\qquad B = R_\ast + n_\text{pix}(R_S + R_D).
$$

Exposure time calculators at observatories evaluate essentially this expression, with $R_\ast$ and $R_S$ predicted from magnitudes, filter, aperture and quantum efficiency.

## A worked example

Take, for illustration, a star that yields $R_\ast = 100$ electrons per second in an aperture of $n_\text{pix} = 20$ pixels, a sky of $R_S = 20$ electrons per second per pixel, a cooled CCD with $R_D = 0.01$ electrons per second per pixel and read noise $\sigma_R = 5$ electrons. What exposure gives $S/N = 100$?

Here $B = 100 + 20 \times 20.01 = 500.2\ \mathrm{e/s}$. The coefficients of the quadratic are $R_\ast^2 = 10^4$, $\Sigma^2 B = 5.002\times10^6$ and $\Sigma^2 n_\text{pix}\sigma_R^2 = 5\times10^6$. The positive root is

$$
t = \frac{5.002\times10^{6} + \sqrt{(5.002\times10^{6})^2 + 4\times10^{4}\times5\times10^{6}}}{2\times10^{4}} \approx 501\ \mathrm{s}.
$$

At that time the aperture holds about $50\,100$ star electrons, $200\,500$ sky electrons, $100$ dark electrons and a read-noise variance of $500$. The sky dominates: without it the star alone would need only $\Sigma^2/R_\ast = 100\ \mathrm{s}$. The same equation shows that a star twenty times fainter, at $5$ electrons per second, reaches only $S/N \approx 15$ in an hour.

```python
import numpy as np
Rs, Rsky, Rd, sig, npix, target = 100.0, 20.0, 0.01, 5.0, 20, 100.0
B = Rs + npix * (Rsky + Rd)
t = (target**2 * B + np.sqrt(target**4 * B**2 + 4 * Rs**2 * target**2 * npix * sig**2)) / (2 * Rs**2)
snr = lambda R, t: R * t / np.sqrt(R * t + npix * (Rsky + Rd) * t + npix * sig**2)
print(f"t = {t:.0f} s, check S/N = {snr(Rs, t):.1f}")
print(f"faint star after 3600 s: S/N = {snr(5.0, 3600):.1f}")
```

```output
t = 501 s, check S/N = 100.0
faint star after 3600 s: S/N = 14.9
```

## Checks and limiting cases

If the sky, dark current and read noise all vanish, the equation reduces to $S/N = \sqrt{R_\ast t} = \sqrt{N_\ast}$, the pure Poisson result. If $t \to 0$, the read-noise term survives alone and $S/N \to 0$ linearly in $t$, as the figure shows. With $\sigma_R = 0$ the quadratic loses its constant term and $t = \Sigma^2 B / R_\ast^2$, which is the background-limited exposure, $500\ \mathrm{s}$ in the example; read noise added only about one second, confirming that this observation is sky-limited.

## Misconceptions

It is tempting to think a longer exposure always improves an image in proportion to its length. Only in the read-noise regime does $S/N$ grow as $t$; once photon noise dominates it grows as $\sqrt t$, and saturation of the brightest pixels eventually sets an upper limit. A second mistake is to apply Poisson statistics to raw counts in analogue-to-digital units, which misstates the noise by the square root of the gain. A third is to think that cooling the detector solves everything: it suppresses dark current but leaves both the sky and the read noise unchanged. Finally, quoting $S/N$ per pixel and per aperture interchangeably leads to errors of a factor $\sqrt{n_\text{pix}}$.

## Connections

The equation uses the counting statistics and read-out physics described on the CCD page and the general treatment of shot and electronic noise. The rate $R_\ast$ depends on collecting area, the subject of *light-gathering power, plate scale and angular resolution*, while $n_\text{pix}$ depends on image size, set by *atmospheric turbulence and seeing*. Turning a signal-to-noise ratio into a magnitude with an uncertainty is the job of [photometric systems](../photometry-astrometry-and-spectroscopy/photometric-systems.md) and differential photometry.
