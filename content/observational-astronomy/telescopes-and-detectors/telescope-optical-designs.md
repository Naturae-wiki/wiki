---
id: observational-astronomy/telescopes-and-detectors/telescope-optical-designs
title: Telescope optical designs
summary: Refractors and reflectors, and the Newtonian, Cassegrain, Ritchey-Chretien and Schmidt layouts. How each brings starlight to a focus, which aberrations it removes, and why large research telescopes are reflectors.
prerequisites: [optics/geometrical-optics/optical-instruments, optics/geometrical-optics/optical-aberrations]
tags: [astronomy, telescopes, optics, instrumentation]
aliases: [schemi ottici dei telescopi, telescopio riflettore, telescopio Cassegrain]
references:
  - title: "Astronomical Instruments, Telescopes"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59803/index.cnxml
    license: CC-BY-4.0
    note: Checked refractor limits (chromatic aberration, sagging, the 40-inch Yerkes lens), mirror coatings, Newton's 1668 reflector and the prime, Newtonian and Cassegrain foci.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

A telescope has one job before anything else: collect light over a large area and bring the light from each direction in the sky to its own point in a focal plane, where an eye, a camera or a spectrograph waits. A single curved lens or mirror does this well only for a star exactly on its axis and, for a lens, for one colour. Every telescope design is a way of paying for a larger aperture, a wider field or a more convenient focus with as few image defects as possible. The history of telescope optics is mostly the history of moving from lenses to mirrors and then of adding a second, and sometimes a third, optical surface to cancel what the first one gets wrong.

## Refractors and why they stopped growing

A **refractor** forms its image with a lens, the objective. Its weaknesses all come from the light having to pass through glass. The refractive index depends on wavelength, so a single lens focuses blue light closer than red light: **chromatic aberration**, which an achromatic doublet of two glasses reduces but does not remove. The glass must be free of bubbles and strain through its whole volume, both surfaces must be figured precisely, and the lens can be held only at its rim, so a large one sags under its own weight and changes shape as the telescope tilts. These problems grow quickly with size. The largest refractor in use, at Yerkes Observatory, has a lens of 40 inches (about $1.0\unit{m}$); a 49-inch instrument was built for the Paris Exposition of 1900 and dismantled afterwards. Since then almost every large research telescope, and every one of the largest, has been a reflector.

## Reflectors: one mirror and its foci

A concave mirror reflects all wavelengths alike, so it has no chromatic aberration at all; only its front surface must be accurate, and it can be supported over its whole back. Mirrors are coated with a thin reflecting metal, usually aluminium or silver. Isaac Newton built the first working reflector in 1668.

The mirror's shape matters. As [optical aberrations](../../optics/geometrical-optics/optical-aberrations.md) shows, a sphere sends rays far from the axis to a focus slightly short of the paraxial one (spherical aberration), while a **paraboloid** brings every ray parallel to its axis to exactly one point, because all optical paths from a distant on-axis star to that focus are equal. A paraboloid is therefore perfect on the axis. Off the axis it suffers **coma**: a star image turns into a small fan with a bright head, growing in proportion to the angle from the axis and much faster for steep, short-focus mirrors. The field over which a single paraboloid gives sharp images is small, typically a fraction of a degree for a fast mirror.

Where to put the detector is the next question. At **prime focus** it sits in the beam in front of the mirror, which works for a camera in a large telescope but blocks too much light in a small one. The **Newtonian** places a flat mirror at $45^\circ$ just inside the focus and sends the cone out through the side of the tube. A flat mirror changes neither the focal length nor the aberrations; it only folds the light path.

![Ray paths computed from the mirror shapes in three layouts: a Newtonian, in which a flat diagonal folds the converging beam out of the tube; a Cassegrain, in which a convex secondary placed inside the prime focus lengthens the focal length and sends the beam through a hole in the primary; and a Schmidt camera, in which rays from two directions pass the corrector plate at the centre of curvature of a spherical mirror and focus on a curved surface.](../../../figures/observational-astronomy/telescopes-and-detectors/reflector-layouts.svg)

## The Cassegrain family: folding and lengthening the focus

In a **Cassegrain** telescope the converging beam meets a small convex secondary mirror before it reaches the prime focus. The secondary reflects it back through a hole in the primary to a focus behind it, where heavy instruments can be mounted close to the telescope's balance point. In the classical form the primary is a paraboloid and the secondary a hyperboloid. A hyperboloid reflects light aimed at one of its foci towards the other focus, so if its first focus coincides with the prime focus of the paraboloid, the on-axis image stays perfect.

The secondary also multiplies the focal length. Let the primary have focal length $f_1$, and let the secondary stand a distance $s$ in front of the prime focus. For the secondary, the prime focus is a virtual object at distance $s$ behind it. The secondary forms a real image at distance $s'$, and with the mirror equation in the sign convention of [mirrors and lenses](../../optics/geometrical-optics/mirrors-and-lenses.md), a virtual object counts as negative:

$$
\frac{1}{f_2} = \frac{1}{-s} + \frac{1}{s'} .
$$

Its transverse magnification is $m = s'/s$. Rays leave the secondary converging as if they came from a single lens of focal length $f = m f_1$ placed at the primary, so the image scale is that of a much longer telescope packed into a short tube. The final focal ratio is $N = f/D$, where $D$ is the primary's diameter.

The **Ritchey–Chrétien** design keeps the Cassegrain layout but makes both mirrors hyperboloids, with conic constants chosen so that spherical aberration and coma both vanish. Such a two-mirror system, free of both, is called *aplanatic*. What remains is astigmatism and a curved focal surface, which set the limit to the usable field. The design suits telescopes that feed wide cameras, because coma would otherwise spoil images away from the centre of the field.

## Schmidt cameras: a sphere made to work

The Schmidt camera takes the opposite route. A spherical mirror has no preferred axis: seen from its centre of curvature, every direction is equivalent. If the aperture stop is placed at the centre of curvature, every star in the field meets the mirror in the same way, so there can be no coma and no astigmatism. The only defect left is spherical aberration, the same for every direction, and the design removes it with a thin aspheric **corrector plate** in the stop that slightly retards and deflects the outer rays. The price follows from the same symmetry: each direction focuses at half the radius of curvature from the mirror, so the focal surface is itself a sphere about the centre of curvature, of radius $R_c/2$ where $R_c$ is the mirror's radius of curvature, and since the corrector sits at the centre of curvature the tube is twice as long as the focal length. In return a Schmidt camera gives sharp images over many degrees at a fast focal ratio, which suits it to wide surveys of the sky.

## Worked example: a Cassegrain focus

Take an illustrative telescope with a primary of diameter $D = 1.0\unit{m}$ and focal length $f_1 = 3.0\unit{m}$ ($f/3$). The secondary is placed $2.4\unit{m}$ from the primary, so $s = 3.0 - 2.4 = 0.6\unit{m}$ inside the prime focus, and the final focus is to lie $0.5\unit{m}$ behind the primary, so $s' = 2.4 + 0.5 = 2.9\unit{m}$.

The magnification is $m = 2.9/0.6 = 4.83$, the effective focal length $f = 4.83 \times 3.0\unit{m} = 14.5\unit{m}$, and the focal ratio $f/14.5$. The secondary's focal length follows from $1/f_2 = -1/0.6 + 1/2.9 = -1.322\unit{m^{-1}}$, so $f_2 = -0.757\unit{m}$: a convex mirror, as expected. To intercept the whole on-axis cone it must be $D\,s/f_1 = 1.0 \times 0.6/3.0 = 0.20\unit{m}$ across, blocking $0.2^2 = 4$ percent of the collecting area.

The plate scale is $206\,265''/f$:

```python
f = 3.0 * 2.9 / 0.6                  # effective focal length in m
scale = 206265 / f / 1000            # arcsec per mm
airy = 1.22 * 550e-9 * f / 1.0       # Airy radius in m at 550 nm
print(f"{f:.1f} m, {scale:.1f} arcsec/mm, {scale*0.015:.2f} arcsec per 15 um pixel, Airy radius {airy*1e6:.1f} um")
```

```output
14.5 m, 14.2 arcsec/mm, 0.21 arcsec per 15 um pixel, Airy radius 9.7 um
```

A pixel of $15\unit{\mu m}$ covers $0.21''$, comfortably sampling a seeing disc of about one arcsecond, while the diffraction-limited Airy disc, $9.7\unit{\mu m}$ in radius, would need finer pixels or a longer focal length.

## Checks

When the secondary moves to the prime focus, $s \to 0$ and $m \to \infty$: the secondary would have to be infinitely strong, which is why it always stands well inside the focus. A flat secondary ($f_2 \to \infty$) gives $s' = s$ and $m = 1$, the Newtonian case, where the focal length is unchanged. In the Schmidt camera, removing the corrector leaves a bare sphere whose blur is the same at every field angle, consistent with the symmetry argument.

## Common misconceptions

Magnification is not what defines a telescope; the aperture fixes how much light it collects and how fine the detail can be, as explained in [optical instruments](../../optics/geometrical-optics/optical-instruments.md). The secondary mirror does not appear as a dark spot in the image of a star; it removes a little light and slightly changes the diffraction pattern, because every point of the aperture contributes to every point of the image. A parabolic mirror is not free of all aberrations: it is perfect only on its axis.

## Connections

The design choices here rest on [optical aberrations](../../optics/geometrical-optics/optical-aberrations.md) and the image formation of [mirrors and lenses](../../optics/geometrical-optics/mirrors-and-lenses.md). The focal plane they create is read out by detectors such as [charge-coupled devices](ccd-detectors.md). Later pages take up *light-gathering power, plate scale and angular resolution*, *atmospheric seeing* and *adaptive optics*, which decide whether the optical quality designed here is actually reached on the sky.
