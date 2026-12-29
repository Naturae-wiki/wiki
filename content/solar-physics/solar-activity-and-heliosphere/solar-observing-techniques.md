---
id: solar-physics/solar-activity-and-heliosphere/solar-observing-techniques
title: Observing the Sun
summary: Solar telescopes, coronagraphs, spectroheliographs, magnetographs and space observatories, and the special challenges of solar observing.
prerequisites: [solar-physics/solar-atmosphere/solar-corona, solar-physics/solar-magnetism/solar-magnetography]
tags: [solar-physics, instrumentation, telescopes, coronagraph, spectroheliograph]
aliases: [osservazione del Sole, telescopi solari, coronografo]
references:
  - title: "CATEcor: An Open Science, Shaded-Truss, Externally-Occulted Coronagraph"
    author: C. E. DeForest, D. B. Seaton, A. Caspi et al.
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC11164819/
    license: CC-BY-4.0
    note: Checked occultation, sky brightness, the shadow geometry, and the example's 75 cm length, 15 mm shadow radius, 18.5 mm occulter and inner edge near 1.5 solar radii.
  - title: "Historical records in solar physics"
    author: Theodosios Chatzistergos
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC13553706/
    license: CC-BY-4.0
    note: Checked the prominence spectroscope, Hale's spectroheliograph, narrow-band filters, Lyot's coronagraph, the first space magnetograms and the start of DKIST.
  - title: "Solar irradiance measurements"
    author: G. Kopp
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC12254092/
    license: CC-BY-4.0
    note: Checked that SOHO at L1 sees the Sun without interruption, and that its data begin in early 1996.
  - title: "Flare-productive active regions"
    author: S. Toriumi, H. Wang
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC6530820/
    license: CC-BY-4.0
    note: Checked the 4 m aperture and site of DKIST.
  - title: "Astronomy 2e, The Structure and Composition of the Sun"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59877/index.cnxml
    license: CC-BY-4.0
    note: Checked the angular diameter, the diameter, the distance and the solar constant (rounded there to 1370 watts per square metre).
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Most of astronomy is a hunt for photons. The Sun seems to turn the problem round: there is so much light that a telescope can be damaged by it. Yet solar observers also run short of photons, because they want to divide the light very finely, into small patches, narrow slices of wavelength, short exposures and separate polarizations. Solar instruments answer four difficulties: heat, turbulent daytime air, the need to isolate one layer of the atmosphere, and the glare of a disc beside which the corona is about a million times fainter.

## Heat and the design of solar telescopes

Sunlight brings $S = 1.36\unit{kW/m^2}$ to the top of the atmosphere. A mirror of diameter $D$ collects at most $S\pi D^2/4$, which for $D = 4\unit{m}$ is $17\unit{kW}$. The mirror concentrates it. With focal length $f$, the Sun's image has diameter $f\theta$, where $\theta = 9.3\times10^{-3}$ rad is the angular diameter of the Sun, so the irradiance in the image is

$$
E = S\,\frac{D^2}{(f\theta)^2} = \frac{S}{(N\theta)^2},\qquad N = \frac fD .
$$

Only the focal ratio $N$ matters. At an illustrative $N = 2$ the result is $4\unit{MW/m^2}$, about 2900 times direct sunlight. Large solar telescopes therefore place a cooled, reflecting **heat stop** at the first focus, with a small hole that passes only the part of the disc being studied.

The heat also harms the image in a gentler way: warm surfaces raise turbulent plumes, and air of uneven temperature bends light unevenly. Many telescopes therefore have an evacuated light path, or are open to the wind, which carries the warm air away.

## Seeing by day, and adaptive optics

Sunlight heats the ground, and the ground stirs the air above it, so turbulence near the ground is stronger by day than by night. Its effect is measured by the *Fried parameter* $r_0$, the width of a patch over which the arriving wavefront is nearly flat. A long exposure through a large telescope is blurred to an angle of about $\lambda/r_0$, not the $\lambda/D$ allowed by [diffraction](../../optics/wave-optics/resolving-power.md).

Take $r_0 = 10\unit{cm}$, good daytime seeing, and $\lambda = 500\unit{nm}$. The blur is $5\times10^{-6}$ rad, or $1.0$ arcsecond. Multiplied by the distance $1.496\times10^{8}\unit{km}$ this is $750\unit{km}$ on the Sun, most of the width of a granule. A perfect $4\unit{m}$ telescope would reach $19\unit{km}$. High sites and tall towers reduce the turbulence. What remains is corrected by **adaptive optics**: a sensor measures the shape of the wavefront and a deformable mirror cancels the errors, hundreds of times a second or more. At night the sensor watches a star, natural or made with a laser. Adaptive optics for the Sun has no point source on the disc, so it compares small images of the same granulation or sunspot formed through different parts of the aperture, and derives the local tilt of the wavefront from their relative shifts.

## Selecting a wavelength selects a layer

The centre of a strong absorption line is formed higher than its wings or the continuum, because the gas is more opaque there. An image in a narrow band is thus an image of a chosen range of heights. White light shows the photosphere; the core of H-alpha or of the violet line of ionized calcium shows the *chromosphere*.

From the late 1860s a prism and a slit behind the telescope gave such views at the limb, but against the disc the glare was too strong. The solution was the **spectroheliograph**, which George Ellery Hale built in the early 1890s. An entrance slit admits one thin strip of the solar image, a prism or [grating](../../optics/wave-optics/diffraction-gratings.md) spreads it into a spectrum, and a second slit passes one wavelength to the photographic plate. Moving the Sun's image across the first slit, and the plate in step behind the second, builds the picture strip by strip in a few minutes.

The width of the band follows from the grating equation. For light arriving along the normal of a grating with line spacing $d$, order $m$ leaves at $d\sin\beta = m\lambda$. Differentiating gives $d\cos\beta\,\dd\beta = m\,\dd\lambda$, and a camera of focal length $f$ turns $\dd\beta$ into a distance $f\,\dd\beta$. An exit slit of width $s$ therefore passes

$$
\Delta\lambda = \frac{s\,d\cos\beta}{m f}.
$$

With example values of 600 lines per millimetre, $f = 3\unit{m}$, $s = 0.05\unit{mm}$ and $m = 1$, at $393.4\unit{nm}$ the band is $0.027\unit{nm}$ wide.

![Light paths, not to scale. (a) In a spectroheliograph two slits isolate one strip of the Sun and one wavelength. (b) In a Lyot coronagraph a disc blocks the image of the Sun, and a stop further on removes light diffracted at the edge of the objective. (c) An external occulter keeps the objective in full shadow, so direct sunlight never reaches the first lens.](../../../figures/solar-physics/solar-activity-and-heliosphere/solar-instruments-schematic.svg)

Narrow-band filters, which came into use in the 1930s and 1940s, record the whole disc at once and can follow a flare. A slit spectrograph gives the full line profile, but only along one strip at a time. **Magnetographs** add an analyser of polarization to either design and turn the Zeeman effect into a map of the field, as explained in [measuring the solar magnetic field](../solar-magnetism/solar-magnetography.md).

## Coronagraphs

During a total eclipse the Moon hides the disc before its light enters the air, so the sky darkens and the corona appears. In the 1930s Bernard Lyot showed how to do without the Moon. In his coronagraph an objective lens forms an image of the Sun on an opaque disc of the same size or slightly larger, and the light of the corona passes around it. That is not enough, since light diffracted at the rim of the objective is still brighter than the corona. A field lens behind the disc forms an image of the objective, where the diffracted light collects in a bright ring, and a slightly smaller aperture, the **Lyot stop**, cuts off the ring. The objective must also be extremely clean, for each speck of dust on it scatters sunlight. The scattering of the sky remains, which normally limits observations from the ground to the inner corona.

In space there is no bright sky, and scattering in the first lens becomes the main enemy. An **external occulter** is then often placed well in front, so that the lens is in shadow. Its edge must be carefully shaped, because it too diffracts some sunlight towards the lens. The angular radius of the Sun is $R = 4.65\times10^{-3}$ rad. A disc at distance $L$ that shades a circle of radius $r_d$ must have radius $r_d+RL$. The first coronal ray to reach a lens of radius $r_a$ grazes the occulter and meets the lens at the near edge, at an angle from the Sun's centre

$$
\varepsilon = R+\frac{r_d-r_a}{L}.
$$

For $L = 0.75\unit{m}$, $r_d = 15\unit{mm}$ and $r_a = 13.3\unit{mm}$, the occulter has a radius of $18.5\unit{mm}$ and $\varepsilon = 6.9\times10^{-3}$ rad, that is $1.49$ solar radii. In a $10\unit{m}$ instrument with the same shadow margin the view would begin at $1.04$ radii. As $L\to\infty$, $\varepsilon\to R$: the Moon, so very distant, is an excellent occulter. Close to this inner edge most of the lens is still covered, so the image there is dim and blurred.

## Worked example: too few photons from the Sun

Suppose we wish to measure polarization in a line at $\lambda = 630\unit{nm}$, with spectral resolution $\lambda/\Delta\lambda = 300\,000$, so $\Delta\lambda = 2.1\unit{pm}$. A resolution element at the diffraction limit covers a solid angle of about $(\lambda/D)^2$, and the telescope has area $\pi D^2/4$. If $I_\lambda$ is the intensity of the Sun, the power collected is

$$
P = I_\lambda\,\Delta\lambda\,\frac{\pi D^2}4\left(\frac\lambda D\right)^2 = \frac\pi4\,I_\lambda\,\Delta\lambda\,\lambda^2 .
$$

The diameter has cancelled. A larger telescope divides its extra light among smaller elements. A black body at $5770\unit K$ has $I_\lambda = 2.34\times10^{13}\unit{W\,m^{-3}\,sr^{-1}}$ here, so $P = 1.53\times10^{-11}\unit W$. One photon carries $hc/\lambda = 3.15\times10^{-19}\unit J$, which makes $4.9\times10^{7}$ photons per second. If 5 percent of them are detected (an assumed value), $2.4\times10^{6}$ are counted each second.

Counting $n$ photons gives a relative error $1/\sqrt n$. For a precision of $10^{-3}$ we need $10^{6}$ counts, or $0.4\unit s$. For $10^{-4}$ we need $10^{8}$, or $41\unit s$. Meanwhile the Sun changes. A $4\unit m$ telescope resolves $\lambda/D$ as $24\unit{km}$, and a disturbance moving at the photospheric sound speed, about $8\unit{km/s}$, crosses that in $3\unit s$. Precision and sharpness are in conflict. Accepting elements $k$ times wider gives $k^2$ times more photons.

## Why observe from space, and why not only from there

The million-degree [corona](../solar-atmosphere/solar-corona.md) emits mostly extreme ultraviolet light and X-rays, which the atmosphere absorbs, so this emission has to be imaged from above it. Space also removes the seeing, the bright sky and, on a suitable orbit, the night. The SOHO observatory, at the Lagrangian point L1 between Earth and Sun, sees the Sun without interruption, and its magnetograph began regular magnetograms from space in 1996.

The ground keeps two advantages: large apertures, and instruments that can be repaired and replaced. The Daniel K. Inouye Solar Telescope on Maui, in operation since 2020, has a $4\unit m$ aperture. Networks of stations spread in longitude provide nearly continuous coverage, which [helioseismology](../solar-interior/helioseismology.md) requires.

## Common mistakes

- **"The Sun is bright, so aperture does not matter."** It sets the diffraction limit, and at fixed resolution on the Sun it does increase the photon count, as $D^2$. Only for elements that shrink as $\lambda/D$ does it cancel.
- **Looking at the Sun through an instrument without a proper solar filter over its front opening** can injure the eye permanently within moments, as the irradiance computed above explains.

## Connections

Pages on flares, *coronal mass ejections* and *space weather* use the images and magnetograms described here. Radio observation is treated with *solar radio bursts*.
