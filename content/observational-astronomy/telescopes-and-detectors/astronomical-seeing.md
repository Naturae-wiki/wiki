---
id: observational-astronomy/telescopes-and-detectors/astronomical-seeing
title: Atmospheric turbulence and seeing
summary: How turbulence in the air blurs star images, what the Fried parameter measures, how big a seeing disc is at different wavelengths, and why observatories are built on high, dry, steady sites.
prerequisites: [observational-astronomy/telescopes-and-detectors/light-gathering-and-angular-resolution, fluid-dynamics/instabilities-and-turbulence/kolmogorov-cascade]
tags: [observational-astronomy, telescopes, turbulence, atmosphere]
aliases: [seeing astronomico, turbolenza atmosferica, parametro di Fried]
references:
  - title: "Telescopes Today (Astronomy 2e, section 6.3)"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59805/index.cnxml
    license: CC-BY-4.0
    note: Checked the picture of turbulent cells as weak lenses, best ground images of several tenths of an arcsecond, the preference for high dry sites and the 0.1 arcsecond reach of adaptive optics.
  - title: "Climate Change and Astronomy: A Look at Long-Term Trends on Maunakea"
    author: van Kooten, Izett
    url: https://arxiv.org/abs/2208.11794
    license: CC-BY-4.0
    note: Checked the r0 formula with 0.423 and the integral of Cn2, the coherence time 0.31 r0 over wind speed, seeing as PSF FWHM, DIMM and MASS profiling, ground and free-atmosphere layers.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

A star is so far away that a perfect telescope in a vacuum would show it as an Airy pattern, a few hundredths of an arcsecond across for a large mirror. From the ground it looks dozens of times bigger and it shimmers. The cause is the air above the telescope. Pockets of slightly warmer and cooler air, stirred by wind, have slightly different refractive indices, and each pocket bends the light passing through it by a tiny amount. The flat wavefront that left the star arrives wrinkled. Astronomers call the resulting blur **seeing**, and they summarise it with one length, the *Fried parameter* $r_0$: the size of a patch of the wavefront that is still roughly flat. A telescope smaller than $r_0$ sees a sharp but dancing image; a telescope much larger than $r_0$ sees a steady but bloated one.

## From temperature fluctuations to a wrinkled wavefront

The refractive index of air differs from one by an amount proportional to its density, so at fixed pressure small temperature fluctuations $\delta T$ make small index fluctuations $\delta n$. In the inertial range of a [Kolmogorov cascade](../../fluid-dynamics/instabilities-and-turbulence/kolmogorov-cascade.md), a passive quantity such as temperature mixed by the turbulence has a structure function that grows as the two-thirds power of separation. The same holds for the index:

$$
D_n(r) = \left\langle [n(\vec x+\vec r)-n(\vec x)]^2\right\rangle = C_n^2\, r^{2/3},
$$

where $C_n^2$, in $\mathrm{m^{-2/3}}$, measures the strength of the optical turbulence at a given height. This law holds between a small inner scale, where viscosity smooths the fluctuations, and a much larger outer scale, where the turbulence is fed.

A ray crossing a layer of thickness $\Delta h$ picks up a phase $\varphi = k\int n\,\dd h$, with $k = 2\pi/\lambda$. Two rays a distance $r$ apart cross largely independent eddies of size $r$. In crossing one such eddy their phases differ by about $k\,\delta n\,r$, with $\delta n^2\sim C_n^2 r^{2/3}$, and the contributions of successive eddies add like a random walk. A layer holds about $\Delta h/r$ eddies along the path, so the variance of the phase difference is of order $k^2 C_n^2 r^{2/3}\,r^2\,\Delta h/r = k^2 C_n^2\,\Delta h\,r^{5/3}$. The exact calculation, summed over all layers along a path at zenith angle $z$, gives

$$
D_\varphi(r) = 6.88\left(\frac{r}{r_0}\right)^{5/3},\qquad
r_0 = \left[0.423\,k^2\sec z\int C_n^2(h)\,\dd h\right]^{-3/5}.
$$

This defines $r_0$: it is the separation at which the root-mean-square phase difference is about $\sqrt{6.88}\approx 2.6\,\mathrm{rad}$, so that light from points closer than $r_0$ still adds coherently. Two scalings follow at once from the exponent $-3/5$. Since $k^2\propto\lambda^{-2}$, the Fried parameter grows as $r_0\propto\lambda^{6/5}$: the same air looks smoother at longer wavelengths. And since the path length grows as $\sec z$, the Fried parameter shrinks as $(\sec z)^{-3/5}$ towards the horizon.

## The seeing disc

A telescope of diameter $D\gg r_0$ effectively contains $(D/r_0)^2$ independent sub-apertures, each forming its own diffraction-limited image, tilted slightly differently. In a very short exposure these appear as a cloud of *speckles*. Over a long exposure the speckles wander and merge into a smooth blob whose full width at half maximum is

$$
\varepsilon \approx 0.98\,\frac{\lambda}{r_0}.
$$

This is the same form as the diffraction limit $1.22\lambda/D$ from [light-gathering and angular resolution](light-gathering-and-angular-resolution.md), with the aperture replaced by $r_0$. The air acts as if it cut the mirror into pieces of size $r_0$. Combining with $r_0\propto\lambda^{6/5}$ gives

$$
\varepsilon\propto\lambda^{-1/5},
$$

so seeing improves only slowly towards the infrared, while the diffraction limit grows in proportion to $\lambda$. The two meet where $D\approx r_0$. The figure shows both for typical values.

![Image size against wavelength on logarithmic axes: the red curves are the seeing disc for Fried parameters of 10 and 20 cm at 500 nm, falling slowly with wavelength, and the blue lines are the diffraction limits of 1 m and 8 m telescopes, rising in proportion to wavelength; wherever a red curve lies above a blue line, the atmosphere and not the mirror sets the resolution.](../../../figures/observational-astronomy/telescopes-and-detectors/seeing-versus-wavelength.svg)

Turbulence also changes in time. Wind carries the frozen pattern of wrinkles across the aperture, so the wavefront changes noticeably in a *coherence time* $\tau_0\approx0.31\,r_0/\bar v$, where $\bar v$ is a suitably weighted wind speed. And stars separated on the sky by more than the *isoplanatic angle*, set by $r_0$ divided by the height of the dominant layer, see different wrinkles. Both numbers matter for correcting the blur.

## How seeing is measured

The simplest measure is the width of a star image in an exposure of a few seconds or longer, quoted in arcseconds at a reference wavelength of $500\,\mathrm{nm}$ and at zenith. Site surveys use dedicated instruments: a differential image motion monitor looks at one star through two small holes in a mask and measures how much the two images jiggle relative to each other, which depends only on $r_0$ and not on telescope shake. Balloon-borne thermal probes and scintillation instruments measure $C_n^2(h)$ layer by layer. These show that much of the turbulence often sits in a ground layer within a few hundred metres of the surface, with more high in the troposphere where the jet streams blow; and that the dome and telescope themselves add turbulence if the mirror is warmer than the air.

## A worked example

Take, as an illustrative good night, $r_0 = 10\,\mathrm{cm}$ at $\lambda = 500\,\mathrm{nm}$ at zenith, and an $8\,\mathrm{m}$ telescope.

The seeing disc is $\varepsilon = 0.98\times(5.0\times10^{-7}\,\mathrm{m})/(0.10\,\mathrm{m}) = 4.9\times10^{-6}\,\mathrm{rad}$. Multiplying by $206\,265$ arcseconds per radian gives $1.0''$. The diffraction limit of the mirror is $1.22\times(5.0\times10^{-7})/8 = 7.6\times10^{-8}\,\mathrm{rad} = 0.016''$, about 64 times smaller. The aperture holds $(8/0.10)^2 = 6400$ coherent patches.

In the near infrared, at $\lambda = 2.2\,\mathrm{\mu m}$, the Fried parameter becomes $0.10\times(2.2/0.5)^{1.2}\,\mathrm{m} = 0.59\,\mathrm{m}$, and the seeing disc $0.98\times2.2\times10^{-6}/0.59 = 3.6\times10^{-6}\,\mathrm{rad} = 0.75''$. The image has shrunk by only a quarter, although the wavelength grew by a factor of 4.4.

With a wind speed of $10\,\mathrm{m/s}$ the coherence time at $500\,\mathrm{nm}$ is $0.31\times0.10/10\approx3\,\mathrm{ms}$. A system that corrects the wavefront must therefore respond within a few milliseconds, which is why the correcting mirrors of adaptive optics update hundreds to thousands of times per second.

## Checks and limiting cases

For $D\ll r_0$ the whole aperture sits inside one coherent patch. The image is then diffraction-limited in shape, and turbulence only tilts the wavefront, so the star wanders as a whole: this is the image motion seen in a small telescope. For $D\gg r_0$ the width no longer depends on $D$ at all. Increasing the mirror then gathers more light but does not sharpen the image, which is the main reason ground-based telescopes rarely reach their diffraction limit without correction. Dimensionally, $C_n^2\,\dd h$ has units of $\mathrm{m^{1/3}}$, $k^2$ of $\mathrm{m^{-2}}$, so the bracket in the formula for $r_0$ is in $\mathrm{m^{-5/3}}$ and its $-3/5$ power is a length, as it must be. Doubling $\int C_n^2\,\dd h$ multiplies $r_0$ by $2^{-3/5}\approx0.66$ and enlarges the seeing disc by a factor of about 1.5.

## Misconceptions

Twinkling and seeing are related but not the same. Twinkling, or *scintillation*, is a fluctuation in brightness, caused mainly by high layers that focus and defocus light as it propagates down; seeing is a blurring of the image, dominated by the integrated phase errors. A large telescope averages out much of the twinkling but still suffers the full seeing. Clear skies do not guarantee good seeing: a transparent night after a cold front can be very turbulent. Planets twinkle less than stars because their discs are wider than the isoplanatic angle, not because they are nearer. And seeing is not a property of the telescope; it is a property of the air along the line of sight, plus whatever turbulence the dome adds.

## Where observatories go, and what comes next

Because most of the optical turbulence lies low in the atmosphere, a site above the ground layer starts with an advantage, and dry high sites also absorb less infrared light. Isolated peaks and coastal mountains, where air has flowed smoothly over the ocean before rising over the summit, tend to have the steadiest air, which is why large telescopes stand on volcanic summits in the ocean and on the high Andes. The two remedies for what remains are to leave the atmosphere, as space telescopes do, or to measure and undo the wrinkles in real time, the subject of *adaptive optics*. The same Kolmogorov statistics also underlie *coronagraphy and high-contrast imaging*, where the residual speckles set how faint a companion can be detected.
