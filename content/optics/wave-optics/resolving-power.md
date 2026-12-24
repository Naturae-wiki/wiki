---
id: optics/wave-optics/resolving-power
title: Resolving power
summary: The ability of an optical instrument to separate close sources, limited by diffraction (Rayleigh criterion).
prerequisites: [optics/wave-optics/fraunhofer-diffraction, optics/wave-optics/diffraction-gratings]
tags: [optics, diffraction, rayleigh-criterion, resolution, telescopes, spectroscopy]
aliases: [potere risolutivo, potere separatore, criterio di Rayleigh]
references:
  - title: "Angular resolution"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Angular_resolution"
    license: "CC-BY-SA-4.0"
    note: "Rayleigh criterion, factor 1.21967, dip between the maxima, Dawes' limit 4.56/D in inches and arcseconds, 1.2 m for 0.1 arcsecond at 580 nm, numerical apertures 0.95 and 1.45."
  - title: "Airy disk"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Airy_disk"
    license: "CC-BY-SA-4.0"
    note: "Rayleigh criterion as the maximum of one Airy pattern on the first minimum of the other, and the 83.8% of the light inside the first dark ring."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Two headlights far down a straight road look like one lamp. As the car approaches, there is a moment when the lamp becomes two. Magnifying the first view would not have helped, if the eye itself merges the two lights: a bigger picture of a blur is a bigger blur. **Resolving power** is the ability of an instrument to deliver two close sources as two, whether the sources differ in *direction* (stars in a telescope), in *position* (details under a microscope) or in *wavelength* (lines in a spectrometer).

Lens defects and vibrations blur images, but even a perfect instrument has a limit. It collects light through an opening of finite size, and the wave spreads by diffraction. The image of a point is a small patch, never a point, and the images of two neighbouring points overlap. The picture to keep in mind is two hills of sand: far apart, there is a valley between them; pushed together, the valley fills up and one hill remains. A resolution criterion fixes how deep the valley must be.

## The Rayleigh criterion

Two point sources of equal brightness, which emit independently of each other, give two diffraction patterns whose *intensities* add. Rayleigh proposed to call them **just resolved** when the central maximum of one pattern falls on the first zero of the other.

For a circular opening of diameter $D$ and light of wavelength $\lambda$, the pattern is the Airy pattern, and its first zero lies at $\sin\theta = 1.22\,\lambda/D$, as derived in [Fraunhofer diffraction](fraunhofer-diffraction.md). The angles are small, so the smallest resolved angle (in radians) is

$$
\theta_\text{min} = 1.22\,\frac{\lambda}{D} .
$$

The number is $3.8317/\pi = 1.2197$, where $3.8317$ is the first zero of the Bessel function $J_1$. For a slit of width $a$ the first zero is at $\sin\theta = \lambda/a$ and the factor is 1. The resolving power is sometimes defined as the reciprocal, $1/\theta_\text{min}$: a *high* power means a *small* angle.

**How deep is the valley?** Halfway between two slit patterns at the Rayleigh separation, each has $\beta = \pi/2$ and contributes $(\sin\beta/\beta)^2 = 4/\pi^2 = 0.405$. The sum is $8/\pi^2 = 0.81$, while at each peak it is $1 + 0 = 1$. For two Airy patterns the midpoint is at $u = 3.8317/2 = 1.916$, where $(2J_1(u)/u)^2 = 0.368$, so the sum is $0.735$. The valley is about $26\%$ deep, which is easy to see.

The criterion is a convention, not a law of nature. The valley disappears completely only when the separation falls to $0.947\,\lambda/D$, the *Sparrow limit*. Dawes' rule for observers of double stars, $116/D$ arcseconds with $D$ in millimetres, lies between the two. Below these limits two sources may still be told from one, by careful measurement of the *shape* of the patch, if the light is plentiful and the pattern of a single point is known precisely.

![Intensity in the image of two equal, independent point sources through a circular opening, along the line joining them. Dashed and dotted: each source alone. Solid: their sum. At a separation of 2 λ/D the two are clearly separate; at 1.22 λ/D, the Rayleigh criterion, the sum dips to 0.735; at 0.9 λ/D there is a single maximum](../../../figures/optics/wave-optics/rayleigh-criterion-airy.svg)

## Telescopes and microscopes

**Telescope.** Stars are so far away that only the angle between them matters. The opening is the main lens or mirror, so $\theta_\text{min} = 1.22\,\lambda/D$ directly. The eyepiece magnifies the image but cannot bring back detail that the objective did not transmit.

**Microscope.** The object is close and the question is the smallest *distance* $s$ between two resolved points. A short argument uses the fact that light paths can be reversed. Let the objective accept rays from the object up to a half-angle $\alpha$, in a medium of refractive index $n$. The point on the axis is focused to the centre of its own pattern, with all paths equal. For a second point, displaced sideways by $s$, the optical path to one edge of the lens is longer by $ns\sin\alpha$ and to the opposite edge shorter by the same amount. The path difference from one edge to the other is therefore $2ns\sin\alpha$. In the far-field pattern of a circular opening, the first zero occurs in the direction in which the path difference across the diameter, $D\sin\theta$, is $1.22\,\lambda$. Setting the two equal,

$$
s_\text{min} = \frac{1.22\,\lambda}{2n\sin\alpha} = 0.61\,\frac{\lambda}{\mathrm{NA}},\qquad \mathrm{NA} = n\sin\alpha .
$$

$\mathrm{NA}$ is the **numerical aperture**, and $\lambda$ is the wavelength in vacuum. The argument takes the two points to be independent emitters, as in fluorescence. In air $\mathrm{NA}$ cannot reach 1; oil between the object and the lens raises it to about $1.45$.

## Resolving power of a grating

In a spectrometer, two wavelengths $\lambda$ and $\lambda + \Delta\lambda$ are to be separated. The **chromatic resolving power** is the pure number

$$
\mathcal R = \frac{\lambda}{\Delta\lambda_\text{min}} ,
$$

where $\Delta\lambda_\text{min}$ is the smallest difference resolved by the Rayleigh criterion.

For a [diffraction grating](diffraction-gratings.md) with $N$ slits of period $d$, consider the order $m$. The maximum for $\lambda + \Delta\lambda$ lies at

$$
d\sin\theta = m(\lambda + \Delta\lambda).
$$

The first zero beside the maximum for $\lambda$ lies where the path difference between neighbouring slits has grown by $\lambda/N$, because then the $N$ contributions are spread evenly over a full cycle and cancel:

$$
d\sin\theta = m\lambda + \frac{\lambda}{N}.
$$

The criterion says that these two directions coincide. Hence $m\,\Delta\lambda_\text{min} = \lambda/N$, and

$$
\mathcal R = mN .
$$

The period has dropped out. It returns if we ask how large $\mathcal R$ can be for a grating of width $W = Nd$. At normal incidence $m = d\sin\theta_m/\lambda$, so

$$
\mathcal R = \frac{W\sin\theta_m}{\lambda} \le \frac W\lambda .
$$

The resolving power is the path difference between the two ends of the grating, counted in wavelengths. If light also arrives at a steep angle, the path difference can approach $2W$, and the limit is $2W/\lambda$. The same reading holds in general: to distinguish two wavelengths, an instrument must compare parts of the wave that are $\mathcal R$ wavelengths apart, so that the two colours drift out of step by a cycle.

## Worked examples

**A space telescope.** For $D = 2.4\unit{m}$ and $\lambda = 550\unit{nm}$, the size of the Hubble telescope's mirror,

$$
\theta_\text{min} = 1.22\times\frac{550\times10^{-9}}{2.4} = 2.8\times10^{-7}\unit{rad} = 0.058''.
$$

At the distance of the Moon, $3.84\times10^8\unit{m}$, this corresponds to $107\unit{m}$. The spacecraft left there by astronauts, a few metres across, are far too small for this telescope to resolve.

**The headlights.** With a pupil of $3.0\unit{mm}$ and $550\unit{nm}$, $\theta_\text{min} = 2.2\times10^{-4}\unit{rad}$, or $0.77$ arcminutes. Lamps $1.4\unit{m}$ apart would subtend this angle at $1.4/(2.24\times10^{-4})\unit{m} = 6.3\unit{km}$. This is the limit of diffraction alone; aberrations of the eye and the spacing of the receptor cells also matter, and real eyes usually do somewhat worse.

**A microscope.** At $550\unit{nm}$ a dry objective with $\mathrm{NA} = 0.95$ resolves $0.61\times550/0.95 = 353\unit{nm}$, and an oil-immersion objective with $1.45$ resolves $231\unit{nm}$. A virus $100\unit{nm}$ in size is seen as a blur of this width.

**The sodium doublet.** Separating $589.0$ from $589.6\unit{nm}$ needs $\mathcal R = 589.3/0.6 = 982$: a grating with $982$ illuminated slits in first order, or $491$ in second. The grating with $N = 12\,000$ of the worked example on that page has $\mathcal R = 12\,000$ in first order and could separate lines $0.049\unit{nm}$ apart.

## Checks

- **Dimensions.** $\lambda/D$ is a ratio of lengths, an angle in radians; $\mathcal R$ is a pure number.
- **Limit of geometrical optics.** As $\lambda \to 0$, $\theta_\text{min} \to 0$ and $\mathcal R \to \infty$: only wave effects set these limits.
- **Two slits.** With $N = 2$ and $m = 1$, $\mathcal R = 2$: a double slit tells violet from red and hardly more.
- **A link between angle and spectrum.** The grating's formula gives $\mathcal R = 0$ for $m = 0$: the undeviated order separates no colours.

## Common mistakes

- **Expecting magnification to add detail.** It enlarges the pattern, zeros and all. Beyond the point where the eye or the camera sees the diffraction patch comfortably, it is empty magnification.
- **Crediting a grating's period with its resolving power.** The period gives the dispersion. The number of *illuminated* slits, times the order, gives $\mathcal R$; a wide grating lit by a thin beam wastes most of it.
- **Forgetting radians.** $\theta_\text{min}$ comes out in radians; one radian is $206\,265$ arcseconds.
- **Adding amplitudes.** Independent sources add as intensities. For mutually coherent points the valley depends on their relative phase, and the numbers above do not apply.
- **Forgetting everything else.** Turbulence in the air usually blurs the image of a large telescope on the ground far more than diffraction does. The criterion also assumes equal sources: a faint companion next to a bright star is lost in its rings at separations well above $\theta_\text{min}$.

## Connections

The page puts to work the zeros found in [Fraunhofer diffraction](fraunhofer-diffraction.md) and the line width of [diffraction gratings](diffraction-gratings.md). *Optical instruments* uses it to choose apertures and useful magnifications. *Image formation* and *transfer functions* replace the single number $\theta_\text{min}$ by a full account of how each spatial frequency of the object is transmitted.
