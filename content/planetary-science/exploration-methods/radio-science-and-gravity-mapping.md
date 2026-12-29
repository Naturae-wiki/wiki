---
id: planetary-science/exploration-methods/radio-science-and-gravity-mapping
title: "Radio science: gravity mapping and radio occultation"
summary: How the radio link between a spacecraft and Earth doubles as an instrument, with Doppler tracking measuring a planet's gravity field and occultations, where the signal grazes the planet, probing its atmosphere, ionosphere and rings.
prerequisites: [planetary-science/exploration-methods/spacecraft-mission-architectures, planetary-science/planetary-interiors/planetary-gravity-fields]
tags: [planetary-science, spacecraft, gravity, atmospheres, radio]
aliases: [radioscienza, radio occultazione, mappatura gravitazionale]
references:
  - title: "On the estimation of Sulfuric Acid Vapor concentrations below the Venus cloud deck using the Akatsuki Radio Science Experiment"
    author: Banerjee, Choudhary, Tripathi, Imamura, Ando
    url: https://arxiv.org/abs/2601.08507
    license: CC-BY-4.0
    note: Checked the retrieval chain from bending angle and impact parameter by Abel inversion and Bouguer's law, refractivity proportional to density with its K value, and the hydrostatic temperature step.
  - title: "General Properties of the Moon (Astronomy 2e, section 9.1)"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59831/index.cnxml
    license: CC-BY-4.0
    note: Checked that the twin GRAIL spacecraft, launched into lunar orbit in 2011, mapped the Moon's interior structure by precise tracking.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

Every spacecraft talks to Earth by radio, and that link is itself a sensitive instrument. The frequency of a stable radio tone, compared on the ground with an atomic clock, reveals the spacecraft's speed along the line of sight to a small fraction of a millimetre per second. As the spacecraft orbits a planet, the planet's uneven gravity speeds it up and slows it down, so the tracking data become a map of the gravity field. And when the spacecraft passes behind the planet as seen from Earth, the signal skims through the atmosphere on its way: it is bent, delayed and dimmed, and those changes, inverted, give profiles of density, temperature and pressure. These two techniques, gravity mapping and radio occultation, make up most of what planetary scientists call **radio science**. They need no dedicated instrument beyond a very stable oscillator and the communications antenna.

## Doppler tracking and what it measures

A ground station sends a tone at frequency $f$; the spacecraft locks onto it and returns it, and the station compares the returned frequency with the transmitted one. If the spacecraft moves with velocity $v_r$ along the line of sight, the two-way shift is, to first order in $v_r/c$,

$$
\Delta f = -\frac{2 v_r}{c}\,f,
$$

with $v_r$ positive for a receding spacecraft. The factor 2 arises because the signal is shifted once on the way up and once on the way down. The tracking thus yields $v_r(t)$, and the spacecraft's position follows from integrating it together with ranging, which times the round trip.

The motion of an orbiter is fixed by the planet's gravity, which the page on [planetary gravity fields](../planetary-interiors/planetary-gravity-fields.md) writes as a sum of spherical harmonics with coefficients $J_n$, $C_{nm}$ and $S_{nm}$. Each coefficient perturbs the orbit in a characteristic way. The flattening term $J_2$, for instance, makes the orbital plane precess steadily, while a harmonic of degree $n$ produces wiggles in the velocity with a horizontal scale of about $2\pi R/n$ on a planet of radius $R$. In practice a model of the orbit is fitted to days or months of Doppler data, with the gravity coefficients as unknowns alongside the spacecraft's initial state, the pressure of sunlight on it and any thruster firings.

A simple estimate shows the size of the signal. Treat a local excess of mass $\Delta m$ as a point a distance $b$ below the spacecraft's track, and let the spacecraft pass at speed $v$. The extra pull acts mainly while the spacecraft is within a distance of order $b$, for a time of order $b/v$, and integrating the perpendicular component of $G\Delta m/r^2$ along a straight pass gives the impulse approximation

$$
\Delta v = \frac{2G\Delta m}{b\,v}.
$$

The resolution of the map is set by $b$: a low orbit sees small structures, a high one blurs them. That is why the best maps come from low orbiters, and from pairs of spacecraft that measure the changing distance between themselves, as the twin GRAIL spacecraft did around the Moon.

## A worked example

The following numbers are illustrative but realistic in size: an X-band link at $f = 8.4\,\mathrm{GHz}$, a Doppler precision of $0.1\,\mathrm{mm/s}$, and a buried mass excess of $10^{15}\,\mathrm{kg}$ passed at $b = 50\,\mathrm{km}$ by an orbiter moving at $1.6\,\mathrm{km/s}$, roughly a low lunar orbit.

```python
G, c, f = 6.674e-11, 2.998e8, 8.4e9
dv_min = 1e-4                       # Doppler precision, m/s
print(f"two-way shift for 0.1 mm/s: {2*f*dv_min/c*1e3:.1f} mHz")
dm, b, v = 1e15, 5e4, 1.6e3         # mass excess, distance, speed
dv = 2*G*dm/(b*v)
print(f"velocity change: {dv*1e3:.2f} mm/s = {dv/dv_min:.0f} x precision")
```

```output
two-way shift for 0.1 mm/s: 5.6 mHz
velocity change: 1.67 mm/s = 17 x precision
```

A shift of a few millihertz on a carrier of $8.4\times10^9\,\mathrm{Hz}$ is a fractional change of under $10^{-12}$, which is why the oscillators must be so stable. The mass excess of $10^{15}\,\mathrm{kg}$ is that of a block of rock about $10\,\mathrm{km}$ on a side with a density contrast of $1000\,\mathrm{kg/m^3}$, and it produces a velocity change seventeen times the noise.

## Radio occultation

When the spacecraft moves behind the planet, the ray to Earth passes through ever deeper layers of the atmosphere. Gas has a refractive index $\mu$ slightly above one, and its *refractivity* $N = \mu - 1$ is proportional to the number density $n$ of molecules, $N = Kn$, where $K$ depends on composition; for the atmosphere of Venus, 96.5 per cent carbon dioxide and 3.5 per cent nitrogen, $K = 1.804\times10^{-29}\,\mathrm{m^3}$. Because the refractivity falls with height, the lower part of a wavefront travels more slowly and the ray bends towards the planet by an angle $\delta$, as the figure shows.

![A radio ray from a spacecraft passes through the atmosphere of a planet, reaching its closest distance r0 from the centre, and is bent towards the planet by the angle delta before travelling on to Earth; the dashed line shows the path it would follow without an atmosphere. The atmosphere's thickness is exaggerated.](../../../figures/planetary-science/exploration-methods/radio-occultation-geometry.svg)

The bending angle is measured through the extra Doppler shift it produces: bending changes the direction in which the signal leaves the spacecraft, and so the component of the spacecraft's velocity along the ray. From the bending angle $\delta$ and the impact parameter $a$, the distance of the ray's asymptote from the planet's centre, the refractive index at the ray's closest point $r_0$ follows by an Abel inversion that peels the atmosphere layer by layer from the top, assuming spherical symmetry,

$$
\ln\mu(r_0) = \frac1\pi\int_{a(r_0)}^\infty\frac{\delta(a')\,\dd a'}{\sqrt{a'^2-a(r_0)^2}},
\qquad a = \mu(r_0)\,r_0,
$$

the second relation being Bouguer's law for rays in a spherically layered medium. The refractivity then gives the number density, the density integrated downwards with hydrostatic balance gives the pressure, and the ideal gas law gives the temperature, starting from an assumed temperature at the top.

For an estimate of the bending, take an exponential atmosphere, $N = N_0 e^{-(r-r_0)/H}$. Near the closest point a straight ray at distance $x$ along the path is at height $r - r_0\approx x^2/(2r_0)$, and the bending is the integral of the refractivity gradient along the ray:

$$
\delta \approx \int_{-\infty}^\infty\frac{N_0}{H}e^{-x^2/(2r_0H)}\,\dd x = N_0\sqrt{\frac{2\pi r_0}{H}}.
$$

With an illustrative density of $10^{25}\,\mathrm{m^{-3}}$, $N_0 = 1.8\times10^{-4}$; with $r_0 = 6100\,\mathrm{km}$ and $H = 15\,\mathrm{km}$, also illustrative, $\delta\approx1.8\times10^{-4}\times50.6 = 9.1\times10^{-3}\,\mathrm{rad}$, about half a degree. The factor $\sqrt{2\pi r_0/H}$, here about 50, is the long path through the layer, and it is what makes the method sensitive.

## Checks, limits and misconceptions

If the atmosphere vanishes, $N_0\to0$ and so does $\delta$, and the inversion returns $\mu = 1$. A thicker scale height gives less bending at the same density, because the gradient is gentler. The amplitude of the signal also carries information: defocusing by the curved, layered atmosphere dims it, and the remaining loss measures absorption, for instance by sulfuric acid vapour below the clouds of Venus. Free electrons in an ionosphere lower the refractive index and bend the ray the other way, by an amount that depends on frequency, so using two frequencies separates them from the neutral gas. A ring occultation instead measures how much of the signal the ring particles block and scatter, which gives optical depths and particle sizes.

A common error is to think gravity is measured by an accelerometer on board. Doppler tracking measures the spacecraft's free fall from outside; an accelerometer in free fall reads only non-gravitational forces. Nor does a gravity map alone give the interior: it constrains the distribution of mass, and inferring structure needs the shape and assumptions about density, as on the page on [planetary gravity fields](../planetary-interiors/planetary-gravity-fields.md). The occultation method complements [stellar occultations](stellar-occultations-by-solar-system-bodies.md), which use starlight instead of a spacecraft's signal, and [planetary radar](planetary-radar.md), which bounces radio waves off the surface.
