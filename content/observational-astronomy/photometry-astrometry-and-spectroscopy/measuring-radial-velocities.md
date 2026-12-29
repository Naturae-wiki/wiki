---
id: observational-astronomy/photometry-astrometry-and-spectroscopy/measuring-radial-velocities
title: Measuring radial velocities
summary: How astronomers turn tiny Doppler shifts of thousands of spectral lines into a velocity, by cross-correlation and template fitting, how iodine cells, lamps, etalons and laser frequency combs calibrate the wavelength scale, and what limits the precision.
prerequisites: [observational-astronomy/photometry-astrometry-and-spectroscopy/spectrograph-design, mechanics/mechanical-waves/doppler-effect]
tags: [astronomy, spectroscopy, exoplanets, instrumentation]
aliases: [misura della velocità radiale, spettroscopia Doppler]
references:
  - title: "Precise Radial Velocities"
    author: Burt, Dumusque, Halverson
    url: https://arxiv.org/abs/2511.01954
    license: CC-BY-4.0
    note: Checked signal sizes (100 m/s hot Jupiters, 10 cm/s Earth analogs), 1 km/s pixels, iodine cells (500 to 620 nm), lamps, etalons, combs, fibre scrambling and activity jitter.
  - title: "The Doppler Effect"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59799/index.cnxml
    license: CC-BY-4.0
    note: Checked the non-relativistic Doppler formula relating wavelength shift to radial velocity and its worked examples.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

A star's spectrum carries a velocity in the position of its lines. If the star moves away from us, every line shifts to longer wavelength by the same fraction, $v/c$. Measuring that shift for a single line to a few kilometres per second is easy; measuring it to one metre per second, the level needed to find planets, is one of the hardest problems in observational astronomy. The shift is then a thousandth of a detector pixel. Nobody measures such a thing on one line. Instead the information in thousands of lines is combined into one number, and the spectrograph's wavelength scale is tied to a reference that is itself stable to that level. This page explains how the combination is done, how the reference works, and what in the end limits the result.

## The signal to be measured

For speeds much smaller than light, the [Doppler effect](../../mechanics/mechanical-waves/doppler-effect.md) gives

$$
\frac{\Delta\lambda}{\lambda} = \frac{v_r}{c},
$$

where $v_r$ is the radial velocity, positive for recession, $\lambda$ the rest wavelength and $\Delta\lambda$ the observed shift. A star with a planet moves around the common centre of mass, and its radial velocity varies with semi-amplitude

$$
K = \left(\frac{2\pi G}{P}\right)^{1/3}\frac{M_p\sin i}{(M_\star+M_p)^{2/3}}\frac{1}{\sqrt{1-e^2}},
$$

with $P$ the orbital period, $M_p$ and $M_\star$ the masses, $i$ the inclination and $e$ the eccentricity. Only $M_p\sin i$ appears, so the method gives a minimum mass unless the inclination is known. Typical semi-amplitudes range from about a hundred metres per second for hot Jupiters down to about ten centimetres per second for an Earth analogue around a Sun-like star.

Spectrographs built for this work have pixels that span roughly $1\unit{km/s}$ each. A $1\unit{m/s}$ signal is therefore $10^{-3}$ pixel, and an Earth analogue $10^{-4}$ pixel.

## Combining many lines: cross-correlation and templates

The shift of one absorption line can be found by fitting its centre. How precisely depends on how many photons define it. For a line profile of width $s$ built from $N$ detected photons, each photon's wavelength is a sample from the profile, and the mean of $N$ samples has standard error $s/\sqrt N$. In velocity units the centroid error is

$$
\sigma_v \approx \frac{c}{\lambda}\frac{s}{\sqrt{N}} = \frac{w}{\sqrt N},
$$

where $w = cs/\lambda$ is the line width in velocity. For an absorption line the photons that matter are those missing from the continuum, and the steep flanks of the line carry most of the information, so deep, narrow lines are worth more than shallow, broad ones. The scaling with $1/\sqrt N$ survives.

Combining $n$ independent lines of similar quality reduces the error by a further $\sqrt n$. The standard way to do this is the **cross-correlation function** (CCF). A mask is built with a window at the rest wavelength of each usable line. It is shifted by a trial velocity $v$, all the wavelengths scaled by $1+v/c$, and the flux of the observed spectrum falling inside the windows is summed. When the trial velocity matches the star's, every window sits in a line core and the summed flux is lowest. The CCF is thus an average line profile built from thousands of lines, and its centre, found by fitting a Gaussian or another model, is the radial velocity. An alternative is to fit a high signal-to-noise template of the same star directly to each observation, letting only the velocity and a few nuisance parameters vary; this uses every pixel and gives similar or better precision for cool stars with crowded spectra.

![Cross-correlation function computed for a synthetic spectrum of 25 absorption lines, each 3 km/s wide, shifted by +2.0 km/s. The mean flux under the line mask is plotted against the trial velocity; it reaches its minimum at the star's true velocity, marked by the dashed line, and rises towards the continuum for velocities far from it, where the mask windows fall between lines.](../../../figures/observational-astronomy/photometry-astrometry-and-spectroscopy/rv-cross-correlation.svg)

## Calibrating the wavelength scale

A centroid in pixels becomes a velocity only through the wavelength solution, the map from pixel to wavelength. Any drift of the spectrograph, from a temperature change of the optics, a pressure change in the air inside, or a different illumination of the slit, moves the lines just as a velocity would. Two strategies are used.

The first puts the reference in the starlight itself. An **iodine absorption cell**, a temperature-controlled glass cell of iodine vapour, is placed in the beam ahead of the spectrograph. It imprints thousands of narrow molecular lines on the stellar spectrum, so instrumental drifts affect star and reference identically. The cost is a loss of light, a limited wavelength range of roughly $120\unit{nm}$, and a demanding model with many free parameters to separate the cell lines from the stellar ones.

The second builds a stabilised spectrograph, in vacuum and at tightly controlled temperature, fed by optical fibres, and records a reference spectrum alongside the star on a second fibre. Hollow-cathode lamps give emission lines of known wavelength but irregular spacing and brightness. **Fabry–Pérot etalons** give a dense, regular comb of transmission peaks, very stable over a night but needing an absolute reference. **Laser frequency combs** produce evenly spaced emission lines whose frequencies are locked to an atomic clock, and they are the most accurate references in use. Fibres also scramble the light, so that seeing and guiding errors change the illumination of the spectrograph less.

## Worked example: how small is an Earth analogue?

Take a signal of $K = 0.10\unit{m/s}$ observed at $\lambda = 550\unit{nm}$. The wavelength shift is

$$
\Delta\lambda = \lambda\frac{v}{c} = 550\times10^{-9}\unit{m}\times\frac{0.10}{2.998\times10^8} = 1.8\times10^{-16}\unit{m},
$$

a tenth of a femtometre. With pixels of $1\unit{km/s}$ the shift is $0.10/1000 = 10^{-4}$ pixel; for a detector with $15\unit{\mu m}$ pixels (an illustrative value) that is $1.5\unit{nm}$ on the detector, a few atomic spacings in the silicon.

How many photons does photon noise allow? Suppose, for illustration, lines $w = 3\unit{km/s}$ wide and a target of $\sigma_v = 1\unit{m/s}$. From $\sigma_v = w/\sqrt{N}$ the spectrum must supply the information of $N = (3000/1)^2 = 9\times10^6$ photons in an effective line. Spread over $3000$ lines this is only $3000$ effective photons per line, which is why bright stars and broad wavelength coverage are both essential.

```python
c, lam = 2.998e8, 550e-9
for K in (100.0, 1.0, 0.1):
    print(f"K = {K:5.1f} m/s: shift {lam*K/c:.1e} m, {K/1000:.0e} pixel")
```

```output
K = 100.0 m/s: shift 1.8e-13 m, 1e-01 pixel
K =   1.0 m/s: shift 1.8e-15 m, 1e-03 pixel
K =   0.1 m/s: shift 1.8e-16 m, 1e-04 pixel
```

## Checks and limits

The centroid formula behaves sensibly: an infinitely narrow line ($w \to 0$) or infinitely many photons ($N \to \infty$) gives perfect precision, and the error has the units of $w$, a velocity. Doubling the exposure does not halve the error; it reduces it only by a factor $\sqrt 2$.

In practice the limit is often not photons but the star. Convection on the stellar surface, oscillations, spots and faculae rotating across the disc all shift or distort the line profiles, by amounts from tens of centimetres to tens of metres per second in Sun-like stars depending on the phenomenon, comparable to or larger than the signal of small planets. This stellar activity barrier is attacked by averaging over oscillation periods, by modelling activity with indicators such as the shape of the CCF, and by observing over many rotations.

## Common misconceptions

The measured radial velocity is not the star's speed but only the component along the line of sight, and a single epoch says nothing about a planet; only the variation over time does. The resolving power of the spectrograph is not the precision: a resolution element of several kilometres per second can yield a centroid to better than a metre per second, because thousands of lines and millions of photons are combined. Finally, a measured shift must be corrected for Earth's own motion, about $2\pi\times1\unit{au}/1\unit{yr} \approx 30\unit{km/s}$ around the Sun plus its rotation, before it refers to the barycentre of the solar system.

## Connections

The method rests on [spectrograph design](spectrograph-design.md), which sets resolving power and stability, and on the [Doppler effect](../../mechanics/mechanical-waves/doppler-effect.md). It shares calibration ideas with *spectroscopic data reduction*. Its main scientific use, the discovery and weighing of exoplanets, combines with transit photometry to give true masses and densities, and the same CCF technique measures binary orbits and the velocities of stars in clusters and galaxies.
