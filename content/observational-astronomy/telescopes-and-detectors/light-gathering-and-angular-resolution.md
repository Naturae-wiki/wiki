---
id: observational-astronomy/telescopes-and-detectors/light-gathering-and-angular-resolution
title: Light-gathering power, plate scale and angular resolution
summary: How a telescope's aperture sets how much light it collects and how fine a detail it can resolve, how its focal length sets the scale of the image on the detector, and how focal ratio governs the brightness of extended objects.
prerequisites: [observational-astronomy/telescopes-and-detectors/telescope-optical-designs, optics/wave-optics/resolving-power]
tags: [astronomy, telescopes, optics, instrumentation]
aliases: [potere di raccolta della luce, scala di lavoro, potere risolutivo del telescopio]
references:
  - title: "Astronomy 2e, 6.1 Telescopes"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59803/index.cnxml
    license: CC-BY-4.0
    note: Checked that light-gathering ability scales with aperture area, the 16 to 1 ratio of a 4 m and a 1 m telescope, and the definition of focal length.
  - title: "Astronomy 2e, 6.2 Telescopes Today"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59805/index.cnxml
    license: CC-BY-4.0
    note: Checked the 5 m Palomar and 8 m Gemini North apertures, the 36 segments of the 10 m Keck mirrors, and ground-based seeing of several tenths of an arcsecond at best.
  - title: "Physics, 17.3 Applications of Diffraction, Interference, and Coherence"
    author: OpenStax
    url: https://github.com/openstax/osbooks-physics/blob/56e71824e73e371c0d20eb68a77611aa438b5f89/modules/m54371/index.cnxml
    license: CC-BY-4.0
    note: Checked the first minimum of a circular aperture at 1.22 wavelength over diameter and the statement of the Rayleigh criterion.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

A telescope does three separate jobs, and two numbers control them. Its aperture, the diameter $D$ of the main lens or mirror, decides how much light is caught and how sharp the image could be if the atmosphere allowed it. Its focal length $f$ decides how large that image is on the detector, how many arcseconds fall on each millimetre. The ratio of the two, the focal ratio $N = f/D$, then decides how bright an extended object such as a nebula appears per unit area of the detector. Keeping these three effects apart avoids most confusion about what makes a telescope "powerful".

## Collecting area

A telescope pointed at a star intercepts the photons that fall on its aperture, and for a filled circular aperture the area is $A = \pi D^2/4$. The rate of collected photons is the flux density times the area, so two telescopes compare as

$$
\frac{\Phi_2}{\Phi_1} = \left(\frac{D_2}{D_1}\right)^2 .
$$

Real telescopes lose some area to the secondary mirror and its supports, and segmented mirrors such as the 36 hexagons of each Keck telescope have gaps; the effective area is the clear area. Because the magnitude scale is logarithmic, a gain in collected light by a factor $(D_2/D_1)^2$ shifts the faintest detectable magnitude, for the same signal and other things equal, by

$$
\Delta m = 2.5\log_{10}\left(\frac{D_2}{D_1}\right)^2 = 5\log_{10}\frac{D_2}{D_1}.
$$

The qualifier matters. This gain holds when photon noise from the source dominates. When the sky background dominates, the signal-to-noise ratio of a point source grows only in proportion to $D$, because the sky collected in the image grows as $D^2$ as well; and if seeing sets the image size, the image does not shrink with larger $D$ to compensate.

## Plate scale

A thin lens or mirror of focal length $f$ brings parallel rays arriving at angle $\theta$ to the axis to a focus a distance $s$ from the axis in the focal plane. The ray through the centre of a thin lens is undeviated, so the geometry is a triangle with apex angle $\theta$ and adjacent side $f$: $s = f\tan\theta \approx f\theta$ for small angles in radians. The plate scale is the inverse,

$$
\frac{\dd\theta}{\dd s} = \frac{1}{f}\ \ \text{radians per unit length} = \frac{206\,265''}{f},
$$

since one radian is $206\,265$ arcseconds. A focal length in millimetres gives arcseconds per millimetre. The scale depends only on $f$, not on $D$. For a reflecting telescope with a secondary mirror, $f$ means the effective focal length of the whole system, which a Cassegrain secondary lengthens well beyond that of the primary alone.

![An objective of aperture D brings parallel light from a star on the axis (solid rays) and from a star at angle theta (dashed rays) to two foci in the focal plane, a distance f from the objective. The undeviated ray through the centre shows that the two images are separated by s equal to f times theta.](../../../figures/observational-astronomy/telescopes-and-detectors/plate-scale-geometry.svg)

## Focal ratio and surface brightness

For a point source all the collected light goes into one image, whatever $f$ is. For an extended source of uniform surface brightness, a patch subtending solid angle $\Omega$ sends power proportional to $D^2\Omega$ into the telescope, and its image covers an area $f^2\Omega$ in the focal plane. The irradiance on the detector is therefore proportional to

$$
\frac{D^2\Omega}{f^2\Omega} = \frac{1}{N^2}.
$$

Two telescopes of different size working at the same focal ratio give the same image brightness per square millimetre of a nebula; the bigger one simply produces a larger image with more detail. This is why "fast" systems of small $N$, such as Schmidt cameras, suit wide-field surveys of faint extended light, and why photographers speak of $f$-numbers.

## Angular resolution

Even a perfect telescope images a point as a diffraction pattern. As the page on [resolving power](../../optics/wave-optics/resolving-power.md) shows, for a circular aperture the first dark ring lies at

$$
\theta_\text{min} = 1.22\,\frac{\lambda}{D},
$$

and two equal point sources are just resolved, by Rayleigh's criterion, at that separation. Aperture thus improves sharpness linearly and light grasp quadratically. On the ground, turbulence usually blurs images to a seeing disc of the order of an arcsecond, much larger than the diffraction limit of a large telescope, unless adaptive optics corrects it; the comparison is treated under *atmospheric turbulence and seeing*. In the focal plane the diffraction disc has a linear radius $f\theta_\text{min} = 1.22\,\lambda N$, again set by the focal ratio alone. To record the detail the optics deliver, detector pixels must sample the image finely enough, roughly two pixels across the resolution element.

## A worked example: an 8 m telescope with a CCD

Consider an 8 m telescope, the aperture of Gemini North, used at a focal ratio chosen for illustration as $N = 16$, so $f = 128\ \mathrm{m} = 1.28\times10^5\ \mathrm{mm}$.

Light grasp: compared with the 5 m Palomar telescope the area ratio is $(8/5)^2 = 2.56$, and compared with a 1 m telescope it is $64$; going from 1 m to 4 m gives the factor of $16$, or $5\log_{10}4 = 3.0$ magnitudes, in the source-limited case.

Plate scale: $206\,265''/1.28\times10^5\ \mathrm{mm} = 1.61''\ \mathrm{mm^{-1}}$. A CCD with $15\ \mathrm{\mu m}$ pixels then samples $1.61 \times 0.015 = 0.024''$ per pixel.

Diffraction: at $\lambda = 550\ \mathrm{nm}$, $\theta_\text{min} = 1.22 \times 550\times10^{-9}/8 = 8.39\times10^{-8}\ \mathrm{rad} = 0.0173''$, which in the focal plane is $1.22 \times 0.55\ \mathrm{\mu m}\times 16 = 10.7\ \mathrm{\mu m}$, less than one pixel. This configuration therefore undersamples the visible diffraction limit; at $2.2\ \mathrm{\mu m}$ in the infrared the limit grows to $0.069''$, almost three pixels, and is adequately sampled. In seeing of order an arcsecond, a star image would spread over some forty pixels in each direction at this scale, which is why seeing-limited cameras use much shorter effective focal lengths.

## Checks

The plate scale formula has units of angle per length, as required, and doubling $f$ halves the arcseconds per millimetre while doubling the image. The diffraction limit tends to zero as $D/\lambda \to \infty$, the geometrical-optics limit, and grows for long wavelengths, which is why radio dishes tens of metres across resolve less finely than small optical telescopes. The focal-plane size of the diffraction disc, $1.22\,\lambda N$, is independent of $D$ at fixed $N$, consistent with the surface brightness result: scaling a telescope up at constant $N$ scales every image dimension by the same factor.

## Common misconceptions

Magnification is not a property of a telescope. With an eyepiece it equals the ratio of focal lengths and can be made arbitrarily large, but beyond the diffraction or seeing limit it only enlarges blur. A larger aperture does not make a nebula look brighter per unit area at the same focal ratio; it gathers more light in total and spreads it over a larger image. A short focal ratio does not improve resolution, which depends on $D$ alone. And the light-gathering advantage in magnitudes is a best case, achieved only when the source's own photon noise dominates.

## Connections

This page builds on the layouts in [telescope optical designs](telescope-optical-designs.md), which determine the effective focal length, and on the diffraction treatment of resolving power. Collected photon rates feed the [CCD signal-to-noise equation](ccd-noise-and-signal-to-noise.md), plate scale and sampling feed the design of imagers and the [spectrograph](../photometry-astrometry-and-spectroscopy/spectrograph-design.md), and the gap between seeing and diffraction motivates *adaptive optics*.
