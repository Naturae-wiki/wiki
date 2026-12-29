---
id: observational-astronomy/photometry-astrometry-and-spectroscopy/spectrograph-design
title: Spectrograph design
summary: How slit, prism, grating and echelle spectrographs spread starlight into a spectrum, what sets their resolving power, and why higher resolution on a bigger telescope costs either light or a larger instrument.
prerequisites: [optics/wave-optics/diffraction-gratings, astrophysics/observational-foundations/astronomical-spectroscopy]
tags: [astronomy, instrumentation, spectroscopy, diffraction-grating, echelle]
aliases: [spettrografo, spettrografo echelle, potere risolutivo]
references:
  - title: "Spectroscopy in Astronomy"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59793/index.cnxml
    license: CC-BY-4.0
    note: Checked the action of a prism, dispersion of violet more than red, and the role of the spectrometer.
  - title: "Applications of Diffraction, Interference, and Coherence"
    author: OpenStax
    url: https://github.com/openstax/osbooks-physics/blob/56e71824e73e371c0d20eb68a77611aa438b5f89/modules/m54371/index.cnxml
    license: CC-BY-4.0
    note: Checked the grating equation d sin(theta) = m lambda for normal incidence, and that gratings work in transmission and reflection with sharper maxima than a double slit.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

A spectrograph turns the light of a star into a spectrum recorded on a detector, so that each wavelength lands on a different place. Every design does the same four things. A slit or fibre at the telescope focus selects the light of one object. A collimator turns the light from the slit into a parallel beam. A disperser, a prism or a grating, sends each wavelength off at a slightly different angle. A camera focuses the parallel beams of each wavelength into a row of images of the slit. The spectrum is literally a sequence of monochromatic slit images laid side by side, and the art of design is to make those images narrow, to separate them widely and to lose as little light as possible on the way.

## The parts of a slit spectrograph

The slit sits in the focal plane of the telescope. Its width, expressed as an angle $\phi$ on the sky, decides how much of the blurred image of a star passes; its length lets the sky beside the object be recorded and subtracted. The collimator has the same focal ratio as the telescope, so that the diverging cone from the slit just fills it, and produces a beam of diameter $d_\text{coll}$. After the disperser, the camera of focal length $f_\text{cam}$ forms the spectrum on the detector. Because the slit is reimaged at the scale $f_\text{cam}/f_\text{coll}$, a spectrograph also has to match its slit images to the detector pixels, ideally with two or more pixels across each.

A **prism** disperses through the variation of refractive index $n$ with wavelength. Its dispersion is strong in the blue and weak in the red, it is not linear in wavelength, and its resolving power for a prism of base length $b$ is $R = b\,|\dd n/\dd\lambda|$. A **grating** disperses by interference. It gives a dispersion that is nearly uniform in wavelength and can be made much larger, which is why most astronomical spectrographs use gratings, with prisms mainly kept for low resolution or for separating orders.

## Resolving power from the slit width

Let light from the slit strike a grating of groove spacing $d$ at angle $\alpha$ from the grating normal and leave at angle $\beta$ on the same side. The grating equation

$$
m\lambda = d\,(\sin\alpha+\sin\beta)
$$

holds for order $m$. Differentiating at fixed $\alpha$ gives the angular dispersion

$$
\frac{\dd\beta}{\dd\lambda} = \frac{m}{d\cos\beta} = \frac{\sin\alpha+\sin\beta}{\lambda\cos\beta}.
$$

Now follow the slit. On a telescope of diameter $D$ and focal ratio $F$, the angle $\phi$ on the sky becomes a physical width $\phi D F$ at the focus. Seen from a collimator of focal length $f_\text{coll} = F\,d_\text{coll}$, this width subtends an angle

$$
\Delta\alpha = \frac{\phi D F}{F\,d_\text{coll}} = \frac{\phi D}{d_\text{coll}} .
$$

At fixed wavelength, differentiating the grating equation gives $\cos\alpha\,\Delta\alpha = -\cos\beta\,\Delta\beta$, so the diffracted image of the slit spans $\Delta\beta = \Delta\alpha\cos\alpha/\cos\beta$. Two wavelengths are just separated when their images are displaced by this width, that is when $\Delta\lambda = \Delta\beta\,(\dd\beta/\dd\lambda)^{-1}$. Putting the pieces together,

$$
R = \frac{\lambda}{\Delta\lambda} = \frac{(\sin\alpha+\sin\beta)\,d_\text{coll}}{\phi\,D\cos\alpha}.
$$

In the common *Littrow* arrangement the light returns almost along its own path, $\alpha\approx\beta\approx\theta_\text B$, the blaze angle of the grooves, and

$$
R = \frac{2\tan\theta_\text B\,d_\text{coll}}{\phi\,D}.
$$

This short formula carries most of spectrograph design. The resolving power does not depend on the groove density or the order separately, only on the angle at which the grating is used. It grows with the beam size, falls as the slit is widened, and, for a fixed slit angle, falls as the telescope gets bigger.

## Throughput, the other half of the trade

The atmosphere blurs a star into a seeing disc, of the order of an arcsecond across. A slit narrower than the disc gives high resolution but throws away light; a wide slit keeps the light and loses resolution. For a fixed instrument the product $R\phi$ is constant, so every gain in one is paid for in the other, as the figure shows. The only ways out are a larger beam, which means a larger and costlier grating and optics, a steeper grating angle, or a smaller image on the slit, which adaptive optics or image slicers try to provide.

![The fraction of a star's light that passes the slit against the resolving power, for an 8.2 metre telescope, a 0.5 metre beam and a grating at tan theta equal to 2, with seeing of 0.8 arcseconds. Narrowing the slit from 2 to 0.4 arcseconds raises the resolving power from 25 000 to 125 000 but cuts the transmitted light from nearly all to under half.](../../../figures/observational-astronomy/photometry-astrometry-and-spectroscopy/spectrograph-slit-tradeoff.svg)

## Echelle spectrographs

The Littrow formula rewards large $\tan\theta_\text B$. An **echelle** is a coarse grating, with far fewer grooves per millimetre than an ordinary grating, used at a steep blaze angle, for example with $\tan\theta_\text B = 2$, in very high orders. Its free spectral range, the wavelength interval before the next order overlaps, is only $\lambda/m$. The orders are therefore stacked on top of one another and separated with a second, low-dispersion element, a prism or grating dispersing at right angles. The result is a two-dimensional format: dozens of short orders, each sharing only a little of its wavelength range with the next, arranged one above the other across a square detector, covering a wide wavelength range at high resolution in one exposure.

## Worked example: a high-resolution spectrograph

Suppose we want $R = 50\,000$ with a $1''$ slit on an $8.2\unit{m}$ telescope, using an echelle with $\tan\theta_\text B = 2$ in Littrow. One arcsecond is $4.848\times10^{-6}\,\mathrm{rad}$, so

$$
d_\text{coll} = \frac{R\,\phi\,D}{2\tan\theta_\text B} = \frac{50\,000\times4.848\times10^{-6}\times8.2\unit{m}}{2\times2} = 0.50\unit{m}.
$$

Because the grating is tilted, it must be $d_\text{coll}/\cos\theta_\text B = 0.50/0.447 = 1.11\unit{m}$ long. For the same $R$ and slit, a $39\unit{m}$ telescope would need a $2.4\unit{m}$ beam: the instrument grows in proportion to the telescope.

Take an echelle with $31.6$ grooves per millimetre (an illustrative value), so $d = 31.6\unit{\mu m}$. At $\lambda = 500\unit{nm}$ the Littrow grating equation gives the order

$$
m = \frac{2d\sin\theta_\text B}{\lambda} = \frac{2\times31.6\unit{\mu m}\times0.894}{0.500\unit{\mu m}} = 113,
$$

and a free spectral range of $500/113 = 4.4\unit{nm}$, which is why a cross-disperser is needed.

```python
import math
asec = math.pi / 180 / 3600
R, phi, D, tanB = 50_000, 1.0 * asec, 8.2, 2.0
dcoll = R * phi * D / (2 * tanB)
thB = math.atan(tanB)
d = 1e-3 / 31.6                                  # groove spacing in m
m = 2 * d * math.sin(thB) / 500e-9
print(f"beam {dcoll:.2f} m, grating {dcoll/math.cos(thB):.2f} m long")
print(f"order {m:.0f}, free spectral range {500/round(m):.1f} nm")
print(f"diffraction limit mN = {dcoll/math.cos(thB)*2*math.sin(thB)/500e-9:.2e}")
```

```output
beam 0.50 m, grating 1.11 m long
order 113, free spectral range 4.4 nm
diffraction limit mN = 3.98e+06
```

## Checks and limits

The resolving power formula is dimensionless, as it should be: $d_\text{coll}$ and $D$ are lengths and $\phi$ an angle in radians. As the slit narrows, it predicts unlimited resolution, which cannot be right. The limit is diffraction by the grating itself, whose resolving power is $mN$, with $N$ the number of illuminated grooves (see [diffraction gratings](../../optics/wave-optics/diffraction-gratings.md)). For the example, with $N = 1.11\unit{m}/31.6\unit{\mu m} = 35\,000$ grooves in order $113$, that limit is about $4\times10^6$, eighty times the slit-limited value. Large-telescope spectrographs are almost always limited by the slit, not by the grating. The two limits meet only when the slit width approaches the diffraction limit of the telescope, $\phi\approx\lambda/D$, which is where adaptive optics allows much more compact instruments.

## Common misconceptions

A finer grating does not by itself give higher resolution on a seeing-limited telescope. At fixed angle and beam size, more grooves per millimetre only means working in a lower order; the slit-limited $R$ is unchanged.

Higher dispersion is not the same as higher resolving power. Dispersion says how far apart two wavelengths are on the detector; resolving power also depends on how wide each slit image is.

A wide slit does not just make the spectrum brighter: it also lets in more sky and, for an extended object, more of the object, so the gain in signal-to-noise ratio depends on the source.

## Connections

The page applies [diffraction gratings](../../optics/wave-optics/diffraction-gratings.md) to the needs of [astronomical spectroscopy](../../astrophysics/observational-foundations/astronomical-spectroscopy.md). The precision with which line positions can then be measured is the subject of *measuring radial velocities*, and instruments that observe many objects or many points of an object at once are described in *multi-object and integral-field spectroscopy*.
