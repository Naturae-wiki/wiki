---
id: observational-astronomy/photometry-astrometry-and-spectroscopy/aperture-and-psf-photometry
title: Aperture and PSF photometry
summary: How the flux of a star is measured on a reduced image, either by summing the pixels in a circular aperture and subtracting the sky from a surrounding annulus, or by fitting a model of the point-spread function, and how to choose the aperture.
prerequisites: [observational-astronomy/photometry-astrometry-and-spectroscopy/photometric-systems, observational-astronomy/telescopes-and-detectors/ccd-noise-and-signal-to-noise]
tags: [astronomy, photometry, data-reduction, statistics]
aliases: [fotometria d'apertura, fotometria PSF]
references:
  - title: "Fundamentals of Differential and All-Sky Aperture Photometry Analysis for an Open Cluster"
    author: Kaur, Joshi
    url: https://arxiv.org/abs/2209.03015
    license: CC-BY-4.0
    note: Checked the aperture and sky annulus method, the instrumental magnitude formula, the use of PSF photometry for crowded fields and differential photometry against comparison stars.
  - title: "A Practical Framework for Weight Map Construction in CCD Photometry"
    author: Liu, Fang
    url: https://arxiv.org/abs/2507.18679
    license: CC-BY-4.0
    note: Checked that the sky background is modelled on a grid and subtracted from calibrated images before measuring sources.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

On a reduced CCD image a star is not a point but a small hill of counts, spread by the atmosphere and the optics into the shape of the point-spread function (PSF), and it sits on a floor of sky background. Photometry means turning that hill into one number, the star's flux, with an honest uncertainty. There are two ways to do it. Aperture photometry draws a circle around the star, adds up what is inside and subtracts the sky estimated from a ring around it. PSF photometry assumes every star in the image has the same shape, apart from position and height, and fits that shape to the data. The first is simple and needs no model; the second extracts slightly more signal from faint stars and, more importantly, can separate stars whose hills overlap.

## Aperture photometry

Let the star be centred in a circle of radius $r$ containing $n_\text{ap}$ pixels whose summed counts are $C_\text{ap}$, in electrons. Around it lies an annulus of $n_\text{ann}$ pixels, far enough out to contain negligible starlight, whose counts sum to $C_\text{ann}$. The sky per pixel is estimated as $C_\text{ann}/n_\text{ann}$, or more robustly as the median of the annulus pixels, which ignores faint neighbouring stars. The star's counts are

$$
N_\ast = C_\text{ap} - n_\text{ap}\,\frac{C_\text{ann}}{n_\text{ann}} ,
$$

and for an exposure of length $t$ the instrumental magnitude is $m_\text{inst} = -2.5\log_{10}(N_\ast/t)$, plus an arbitrary constant fixed later by calibration against standard stars, in the [photometric system](photometric-systems.md) in use. When the target and comparison stars share the same image, as in differential photometry, the constant and the atmospheric extinction cancel in the magnitude difference.

## How large an aperture

A larger aperture captures more starlight but also more sky, and every sky pixel adds noise. For a star whose PSF is a circular Gaussian of standard deviation $\sigma$, the intensity is $I(\rho) = \frac{N}{2\pi\sigma^2} e^{-\rho^2/2\sigma^2}$, where $N$ is the total counts and $\rho$ the distance from the centre. The fraction of the light within radius $r$ follows by integrating over rings of area $2\pi\rho\,\dd\rho$:

$$
f(r) = \int_0^r \frac{1}{2\pi\sigma^2} e^{-\rho^2/2\sigma^2}\, 2\pi\rho\,\dd\rho = 1 - e^{-r^2/2\sigma^2} .
$$

This is the *growth curve*. The full width at half maximum follows from $e^{-\rho^2/2\sigma^2} = 1/2$, giving $\mathrm{FWHM} = 2\sqrt{2\ln 2}\,\sigma = 2.355\,\sigma$.

For a faint star the noise is dominated by the sky and read noise, a variance $b$ per pixel, so from the [CCD signal-to-noise equation](../telescopes-and-detectors/ccd-noise-and-signal-to-noise.md)

$$
\frac{S}{N} \approx \frac{N f(r)}{\sqrt{\pi r^2 b}} \propto \frac{1 - e^{-r^2/2\sigma^2}}{r} .
$$

Setting the derivative with respect to $r$ to zero gives the condition $e^{x}= 1 + 2x$ with $x = r^2/2\sigma^2$, whose non-zero root is $x = 1.256$, so $r = 1.585\,\sigma = 0.67\,\mathrm{FWHM}$. The optimum aperture is surprisingly small: it encloses only $72$ per cent of the light. For bright stars, where the star's own Poisson noise dominates, the optimum moves outward, because extra sky pixels then cost little.

![Growth curve and signal-to-noise for a star with a Gaussian point-spread function, against aperture radius in units of the FWHM. The solid blue curve is the fraction of the flux enclosed; the dashed red curve is the sky-limited signal-to-noise ratio, relative to its maximum at 0.67 FWHM, where the aperture holds 72 per cent of the light. The dotted green line marks the signal-to-noise of a PSF fit, 1.11 times that of the best aperture.](../../../figures/observational-astronomy/photometry-astrometry-and-spectroscopy/aperture-growth-curve.svg)

## Aperture corrections

A small aperture loses light, and the lost fraction depends on the seeing, which changes from frame to frame. The remedy is an *aperture correction*. On each image a few bright, isolated stars are measured both in the small aperture and in a large one that encloses essentially all the light; the mean magnitude difference, $\Delta m = -2.5\log_{10} f(r)$, is then applied to every faint star measured in the small aperture. For a Gaussian at the optimal radius, $f = 0.715$ and $\Delta m = 0.36$ magnitudes. The correction assumes all stars on the frame share the same PSF, which is the assumption PSF photometry makes explicit.

## PSF photometry

If the shape of the PSF, $P(x, y)$, normalised so that it sums to one, is known from bright stars in the frame, each star is described by three numbers: its position $(x_0, y_0)$ and its total counts $N$. They are found by minimising

$$
\chi^2 = \sum_i \frac{\left[D_i - s - N P(x_i - x_0, y_i - y_0)\right]^2}{\sigma_i^2} ,
$$

where $D_i$ is the value of pixel $i$, $s$ the local sky and $\sigma_i^2$ its variance. For fixed position and sky the fit is linear in $N$, and with equal variances $b$ the solution is a weighted sum, $\hat N = \sum_i P_i (D_i - s)/\sum_i P_i^2$, with variance $b/\sum_i P_i^2$. Pixels near the centre, where the PSF is high, receive the most weight; that is why the fit beats any aperture, which weights all included pixels equally. For the Gaussian, $\sum_i P_i^2 \approx \int P^2\,\dd A = 1/(4\pi\sigma^2)$, so the PSF signal-to-noise is $N/\sqrt{4\pi\sigma^2 b}$. The best aperture gives $N \times 0.715/\sqrt{\pi (1.585\sigma)^2 b}$, and the ratio of the two is $1.11$: in the sky-limited regime a PSF fit gains about 11 per cent in signal-to-noise, equivalent to about 23 per cent more exposure time.

The larger gain is in crowded fields such as globular clusters, where aperture photometry fails because neighbours fall inside the aperture. A PSF fit can model several overlapping stars simultaneously, subtract them, and reveal fainter ones underneath. The price is that the PSF must be known, and in practice it varies across the field and with time, so it is built empirically from many stars and allowed to change with position.

## A worked example

Take an illustrative faint star giving $N = 2000$ electrons on an image with $\mathrm{FWHM} = 3$ pixels, a sky of $100$ electrons per pixel and read noise $5$ electrons, so $b = 125$ electrons squared per pixel. Then $\sigma = 3/2.355 = 1.27$ pixels and the optimal radius is $1.585 \times 1.27 = 2.02$ pixels.

```python
import math
N, fwhm, b = 2000, 3.0, 100 + 5**2
s = fwhm / 2.3548
for r in (2.02, 3.82, 6.37):                       # pixels
    f = 1 - math.exp(-r**2 / (2 * s**2))
    snr = N * f / math.sqrt(N * f + math.pi * r**2 * b)
    print(f"r = {r:.2f} px  f = {f:.3f}  S/N = {snr:.1f}")
print(f"PSF fit S/N = {N / math.sqrt(N + 4 * math.pi * s**2 * b):.1f}")
```

```output
r = 2.02 px  f = 0.715  S/N = 26.0
r = 3.82 px  f = 0.989  S/N = 22.5
r = 6.37 px  f = 1.000  S/N = 14.9
PSF fit S/N = 29.7
```

The small aperture gives $S/N = 26$ but needs an aperture correction of $0.36$ magnitudes; an aperture of $3\sigma$ catches 99 per cent of the light at $S/N = 22.5$, and one of $5\sigma$ gives only $15$. The PSF fit, with the star's own Poisson noise added in the same rough way, does best at about $30$.

## Checks and pitfalls

Two limits test the formulas. As $r \to \infty$, $f \to 1$ and the aperture sum is the total flux, but the sky-limited signal-to-noise falls as $1/r$. As $r \to 0$, $f \approx r^2/2\sigma^2$ and the signal-to-noise falls as $r$, so the optimum must lie in between. Common mistakes include placing the sky annulus so close that it contains starlight, which oversubtracts the sky and makes stars too faint; using the mean rather than the median in a crowded annulus, which overestimates the sky; forgetting the aperture correction when comparing frames of different seeing; and treating a PSF fit as automatically better, when an inaccurate PSF model introduces errors that a generous aperture would avoid.

## Where this fits

The method needs a [reduced image](../data-and-surveys/ccd-image-reduction.md) and the noise model of the prerequisite page, and produces instrumental magnitudes. *Photometric calibration and standard stars* turns those into standard magnitudes, while *Source detection and catalogue construction* and *Time-domain astronomy and transient surveys* apply the same measurements to millions of sources and to repeated images.
