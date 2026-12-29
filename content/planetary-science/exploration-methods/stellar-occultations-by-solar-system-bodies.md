---
id: planetary-science/exploration-methods/stellar-occultations-by-solar-system-bodies
title: Stellar occultations by solar system bodies
summary: How timing the disappearance and reappearance of a star behind an asteroid, dwarf planet or moon, seen from several sites, measures its size and shape to kilometre accuracy and reveals thin atmospheres and narrow rings.
prerequisites: [planetary-science/solar-system-overview/architecture-of-the-solar-system]
tags: [planetary-science, observational-techniques, small-bodies, trans-neptunian-objects]
aliases: [occultazione stellare, occultazioni stellari]
references:
  - title: "Stellar occultations by Trans-Neptunian Objects"
    author: "Sicardy, Braga-Ribas, Buie et al."
    url: https://arxiv.org/abs/2411.07026
    license: CC-BY-4.0
    note: Checked the Fresnel scale, stellar diameters, the 500 km imaging limit, ellipse fits, the 4.6 scale height limit, ring discoveries and Chariklo's size and rings.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

A distant asteroid or dwarf planet is far too small to be resolved by a telescope: a body 1000 km across at 40 astronomical units subtends about 35 milliarcseconds, and the best current imaging resolves only details some 500 km across at that distance. Yet such a body can be measured to within a kilometre. When it passes in front of a star, its shadow sweeps across the Earth at tens of kilometres per second, and an observer inside the shadow track sees the star wink out and return. The duration of the disappearance, multiplied by the shadow's speed, is the length of one line across the body. Many observers spread across the track give many such lines, and together they trace the outline of the body. The same light curve also shows whether the star fades gradually, which means an atmosphere bends its light, or blinks briefly before and after the main event, which means a ring.

## Shadows, chords and light curves

A star is so far away that its light arrives as parallel rays. The occulting body therefore casts a shadow on the Earth with the same size and shape as the body's outline projected onto the plane of the sky.

Because the Earth and the body both move, the shadow crosses the Earth along a band. An observer at a fixed point in that band records a **light curve**, the flux from the star (plus the faint light of the body itself) against time. For an airless body with a sharp limb the light curve is a square well: constant flux, a sudden drop at time $t_1$, a flat bottom, and a sudden rise at $t_2$. Seen in the sky plane, the star's path behind the body is a straight segment called a **chord**, of length

$$
L = v\,(t_2 - t_1),
$$

where $v$ is the speed of the shadow relative to the observer, in $\mathrm{km/s}$, known from the orbits of the Earth and the body. An observer outside the band records no drop, a *negative chord*, which is also useful because it says where the limb is not.

![On the left, the circular outline of an occulting body in the sky plane, crossed by the dashed tracks of a star seen from five stations; the three tracks that cross the body are drawn as red chords ending at the moments of disappearance and reappearance, the two outer tracks miss. On the right, the square-well light curve recorded at station B, with the star hidden between times t1 and t2.](../../../figures/planetary-science/exploration-methods/occultation-chords.svg)

## How fast the shadow moves

For a body beyond the asteroid belt observed near opposition, the shadow speed is set mostly by the Earth's own orbital motion. The Earth moves at $v_\oplus = 2\pi\,(1\,\mathrm{au})/(1\,\mathrm{yr}) \approx 29.8\unit{km/s}$. A body on a circular orbit of radius $a$ moves at $v_\oplus/\sqrt{a/1\,\mathrm{au}}$, from Kepler's third law, which gives about $4.7\unit{km/s}$ at $40\unit{au}$. At opposition both velocities point the same way, so the shadow crosses the Earth at roughly the difference, about $25\unit{km/s}$, minus or plus a fraction of a kilometre per second from the Earth's rotation depending on where the observer stands.

A body 1000 km across hides the star for about 40 s at most. A video camera taking frames every $0.2\unit{s}$ samples the chord every $5\unit{km}$, and fitting the edges of the light curve does better than one frame.

## What limits the sharpness

Two effects blur the edge of the shadow. The first is diffraction. Light passing the limb produces Fresnel fringes on a characteristic length

$$
\lambda_F \simeq \sqrt{\frac{\lambda\,\Delta}{2}},
$$

where $\lambda$ is the wavelength and $\Delta$ the distance from the observer to the body. For visible light, $\lambda = 0.55\,\mu\mathrm{m}$, and $\Delta = 39\unit{au} = 5.8\times10^{12}\unit{m}$, this gives $\lambda_F \approx 1.3\unit{km}$. The second is the star's own angular size projected to the distance of the body, which for faint blue stars is a fraction of a kilometre at 50 au but can reach a couple of kilometres for red stars. Whichever is larger sets the resolution, so a single chord is known to about a kilometre. For comparison, the best current imaging systems resolve about 500 km at the distance of Pluto, so the occultation does better by more than two orders of magnitude.

The practical limit is usually prediction rather than physics. The shadow track may be only a few hundred kilometres wide, so the position of the star and the orbit of the body must be known to a few milliarcseconds. Star positions from the Gaia astrometric mission, combined with orbits refined by earlier occultations, have made such predictions routine for many trans-Neptunian objects.

## Worked example: a radius from two chords

Suppose an illustrative event in which a body at $40\unit{au}$ occults a star, and the shadow moves at $v = 25.08\unit{km/s}$. Station A records a disappearance lasting $31.74\unit{s}$; station B, which lies $350\unit{km}$ from A measured across the track, records $36.62\unit{s}$. Assume the outline is a circle of radius $R$.

The chord lengths are $L_A = 25.08 \times 31.74 = 796.0\unit{km}$ and $L_B = 918.4\unit{km}$. A chord at distance $y$ from the centre has half-length $\sqrt{R^2 - y^2}$, so with the centre a distance $y_A$ from chord A and $y_B = 350 - y_A$ from chord B (both chords on opposite sides of the centre),

$$
R^2 = y_A^2 + \left(\tfrac{L_A}{2}\right)^2 = (350 - y_A)^2 + \left(\tfrac{L_B}{2}\right)^2 .
$$

The $y_A^2$ terms cancel, leaving a linear equation:

$$
y_A = \frac{350^2 + (L_B/2)^2 - (L_A/2)^2}{2 \times 350}.
$$

```python
import numpy as np
v, tA, tB, sep = 25.08, 31.74, 36.62, 350.0      # km/s, s, s, km
LA, LB = v * tA, v * tB
yA = (sep**2 + (LB / 2)**2 - (LA / 2)**2) / (2 * sep)
R = np.hypot(yA, LA / 2)
print(f"chords {LA:.1f} km and {LB:.1f} km")
print(f"centre {yA:.1f} km from chord A, radius {R:.1f} km")
```

```output
chords 796.0 km and 918.4 km
centre 249.9 km from chord A, radius 470.0 km
```

The body has a radius of $470\unit{km}$, and chord B passes about $100\unit{km}$ from its centre. Two chords fix a circle; an ellipse in the sky plane has five parameters (two for the centre, two semi-axes and an orientation), and since each chord gives two points on the limb it needs at least three well spread chords. Large campaigns now gather dozens. If the mass of the body is known from a satellite's orbit, the volume from the occultation gives the bulk density, and the projected area together with the brightness gives the albedo, often to a few per cent.

## Checks and limiting cases

If station B had been exactly on the centre line, its chord would have been the diameter, $2R = 940\unit{km}$, lasting $37.5\unit{s}$; no chord can last longer, and the measured $36.62\unit{s}$ is indeed shorter. If the two chords had been equal, the formula would put the centre halfway between them, as symmetry demands. A timing error of $0.1\unit{s}$ changes a chord by $2.5\unit{km}$, comparable to the diffraction limit, so camera clocks must be tied to a time standard such as GPS.

## Atmospheres and rings

An atmosphere bends starlight towards the shadow centre by refraction, and because density rises steeply downwards, deeper rays are bent more and spread out. The star fades over tens of seconds instead of vanishing. For an isothermal atmosphere with scale height $H$, much smaller than the radius, the flux approaches its full value exponentially with height, and a light curve with 1 % noise can detect gas up to about $4.6H$ above the level where the flux is halved. Pluto's scale heights of a few tens of kilometres make its atmosphere obvious in occultations, and repeated events since the 1980s have tracked its pressure changing over the years. Near the centre of the shadow, rays bent around the whole limb can converge and produce a brief brightening, the *central flash*, whose height and shape probe the lowest layers of the atmosphere.

A ring produces short, sharp dips symmetric about the main event. Occultations found the narrow rings of Uranus in 1977 and, since 2013, rings around the Centaur Chariklo, the dwarf planet Haumea and the large trans-Neptunian object Quaoar. Chariklo, about 130 km in radius, has two narrow rings near 386 and 400 km from its centre, the inner one about 5 to 9 km wide and the outer one narrower and still unresolved, a structure no telescope could image. The page on [planetary ring systems](../planetary-rings/planetary-ring-systems.md) discusses what confines such rings.

## Common misconceptions

The shadow is not a cone that shrinks with distance, as an eclipse shadow of the Moon does. The Sun is a broad source, but a star is effectively a point, so the shadow has the full size of the body. A single chord does not give the diameter: it only gives a lower limit, because the observer could be anywhere across the track. A gradual fade does not always mean an atmosphere; a large stellar diameter or a grazing chord near a sloping limb can also soften the edges, which is why several chords and a known stellar size are needed.

## Connections

The page builds on the [architecture of the solar system](../solar-system-overview/architecture-of-the-solar-system.md), which places the Centaurs and trans-Neptunian objects whose sizes are mostly known this way. It complements [planetary radar](planetary-radar.md), which measures shapes of near-Earth bodies but whose echoes weaken with the fourth power of distance and so cannot reach the outer solar system. Occultations of radio signals from spacecraft, rather than starlight, are treated on the page *Radio science: gravity mapping and radio occultation*, which uses the same refraction physics to profile atmospheres.
