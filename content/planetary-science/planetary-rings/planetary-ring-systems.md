---
id: planetary-science/planetary-rings/planetary-ring-systems
title: Planetary ring systems
summary: The rings of the four giant planets compared, from Saturn's broad bright icy sheets to the narrow dark ribbons of Uranus and Neptune and the dust of Jupiter, with their particle sizes, optical depths and likely origins.
prerequisites: [planetary-science/magnetospheres-and-tides/roche-limit]
tags: [planetary-science, rings, giant-planets]
aliases: [anelli planetari, sistemi di anelli]
references:
  - title: "Planetary Rings (and Enceladus)"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m62178/index.cnxml
    license: CC-BY-4.0
    note: Checked ring radii (Uranus 51,000 km is 2.0, not the tabulated 2.2, planet radii), masses, reflectivities, Saturn ring sizes, the Epsilon Ring, the 1977 occultation and origin ideas.
  - title: "The Giant Planets"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59858/index.cnxml
    license: CC-BY-4.0
    note: Checked the mean densities of the four giant planets used for the Roche limits in the figure.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

A planetary ring is a swarm of independent particles, each a tiny moon on its own nearly circular orbit, spread into a sheet that lies in the planet's equatorial plane. All four giant planets have one, and they could hardly look more different. Saturn's rings are broad, bright and massive enough to make a moon a few hundred kilometres across. Those of Uranus and Neptune are a handful of narrow black ribbons separated by wide empty lanes. Jupiter's is a faint band of dust. What they share is position: every main ring system lies close to its planet, at distances where tides stop loose material from gathering into a moon. A few quantities, the particle size, the optical depth and the reflectivity, sort this variety into a small number of types.

## Four systems side by side

Radii in units of the planet's radius are the natural scale, because the Roche limit is proportional to it.

| Planet | Outer radius (km) | Outer radius (planet radii) | Mass (kg) | Reflectivity |
|---|---|---|---|---|
| Jupiter | 128,000 | 1.8 | about $10^{10}$, uncertain | unknown |
| Saturn | 140,000 | 2.3 | about $10^{19}$ | about 60% |
| Uranus | 51,000 | 2.0 | about $10^{14}$ | about 5% |
| Neptune | 63,000 | 2.5 | about $10^{12}$ | about 5% |

Saturn's main rings are made mostly of water ice, in particles from sand grains to boulders the size of a house. The bright B ring has the most closely packed particles; the A and C rings on either side are translucent. The main rings span about $70\,000\unit{km}$ in radius yet are on average only about $20\unit m$ thick, a ratio of several million to one. Uranus has narrow rings, most of them less than $10\unit{km}$ wide; the most massive, the Epsilon ring, is about $100\unit{km}$ wide at $51\,000\unit{km}$ from the planet. Its particles are as dark as coal, probably rich in carbon compounds like the dark material of many comets and outer-system moons. Neptune's four rings are similar but even fainter, and the outermost is clumped into denser arcs rather than spread evenly round its orbit. Jupiter's ring, and Saturn's diffuse E ring, are made of fine dust that is constantly lost and replaced: Jupiter's from grains knocked off small inner moons, the E ring from the ice plumes of Enceladus.

Rings are not confined to giant planets. Rings have been found around the dwarf planets Haumea and Quaoar and around at least one smaller body, which shows that the physics below does not depend on the central body being large.

## Why rings sit inside the Roche limit

The page on the [Roche limit](../magnetospheres-and-tides/roche-limit.md) showed that a body held together only by gravity cannot exist, in equilibrium, closer to a planet of mean density $\rho_M$ and radius $R$ than about

$$
d_\text{fluid} \approx 2.44\,R\left(\frac{\rho_M}{\rho_m}\right)^{1/3},
$$

where $\rho_m$ is the density of the orbiting material. Inside that distance two particles that touch are pulled apart by the tide faster than their mutual gravity can hold them, so collisions grind and scatter material rather than build it up. A ring is what loose material looks like in that zone. Collisions dissipate energy but conserve angular momentum, so debris on randomly inclined orbits flattens into a thin disc, which the planet's equatorial bulge holds in the equatorial plane.

The figure compares each system's outer edge with the fluid Roche limit for icy particles of density $1000\unit{kg/m^3}$, using the planets' mean densities of $1300$, $700$, $1300$ and $1600\unit{kg/m^3}$. The main rings of all four planets lie inside or near this limit, and the large moons lie well outside. Saturn's outer edge sits just beyond the limit computed for solid ice; for porous aggregates of lower density the limit moves outwards and covers it.

![Horizontal bars show how far the ring system of each giant planet extends, in units of the planet's radius, starting from the planet's surface at 1. A dashed vertical mark on each bar shows the fluid Roche limit for ice of density 1000 kg per cubic metre, about 2.7 radii for Jupiter and Uranus, 2.2 for Saturn and 2.9 for Neptune; every ring system ends inside or close to its mark.](../../../figures/planetary-science/planetary-rings/ring-extent-vs-roche.svg)

## Optical depth: how much a ring blocks

The single most useful number for a ring is its **normal optical depth** $\tau$. Imagine a light beam crossing the ring perpendicular to its plane. Take a thin slab of the ring containing $n$ particles per unit volume, each of radius $a$ and cross-section $\pi a^2$. Over a small thickness $\dd z$ the fraction of the beam intercepted is $n\pi a^2\,\dd z$, so the intensity obeys $\dd I = -n\pi a^2 I\,\dd z$. Integrating through the whole ring gives

$$
I = I_0\,e^{-\tau}, \qquad \tau = \int n\pi a^2\,\dd z = N\pi a^2,
$$

where $N$ is the number of particles per unit area of ring. For a beam that crosses the ring at an angle $B$ to its plane, the path is longer by $1/\sin B$, so the transmitted fraction is $e^{-\tau/\sin B}$. This assumes particles do not systematically shadow one another, which is only approximate in dense rings.

Optical depth links to the mass. The surface mass density is $\Sigma = N\cdot\tfrac43\pi a^3\rho$ for particles of material density $\rho$. Dividing by $\tau = N\pi a^2$,

$$
\frac{\Sigma}{\tau} = \frac{4}{3}\rho a \quad\Longrightarrow\quad a = \frac{3\Sigma}{4\rho\tau}.
$$

So if $\tau$ is measured from how starlight dims and $\Sigma$ from the waves that moons raise in the ring (the subject of *ring dynamics*), their ratio gives a typical particle size. Dimensions check: $\Sigma$ in $\mathrm{kg/m^2}$ divided by $\rho$ in $\mathrm{kg/m^3}$ leaves metres. For a real ring with a wide range of sizes, $a$ is a weighted average dominated by the large particles that carry the mass, while $\tau$ is dominated by the more numerous small ones.

## Observing rings by occultation

Most of what we know about narrow rings comes from occultations, in which a star passes behind the ring and its light is dimmed. The rings of Uranus were discovered in 1977 in exactly this way: the star blinked several times before the planet itself covered it, and again symmetrically afterwards. Because the timing of the dimming can be measured to fractions of a second, occultations resolve ring structure far more finely than direct images; at Saturn they have mapped features about $10\unit{km}$ across. Reflectivity is measured separately from images in reflected sunlight, and the contrast between the icy rings of Saturn, reflecting about 60% of the light, and the dark rings of Uranus and Neptune, at about 5%, is one of the clearest compositional differences in the outer solar system.

## A worked example: Saturn's rings in numbers

Suppose a star seen through part of Saturn's rings drops to 30% of its brightness, and the ring plane is tilted at $B = 20^\circ$ to the line of sight. Then $e^{-\tau/\sin B} = 0.30$, so

$$
\tau = -\sin 20^\circ\,\ln 0.30 = 0.342 \times 1.204 = 0.41.
$$

Now the mass. Saturn's ring system has a mass of about $10^{19}\unit{kg}$. Spread over the main rings, from the inner edge of the C ring at about $74\,500\unit{km}$ to the outer edge of the A ring at $136\,780\unit{km}$, the area is $\pi(r_2^2 - r_1^2) = 4.1\times10^{16}\unit{m^2}$, so the mean surface density is about $240\unit{kg/m^2}$. If, for illustration, the ring had an average optical depth of $1$ and particles of ice with $\rho = 900\unit{kg/m^3}$, the typical radius would be

$$
a = \frac{3 \times 240}{4 \times 900 \times 1} = 0.2\unit m.
$$

That sits comfortably in the range from sand to boulders. Finally, gathering $10^{19}\unit{kg}$ of ice of density $917\unit{kg/m^3}$ into one sphere gives a diameter $D = (6M/\pi\rho)^{1/3} = 275\unit{km}$, close to the icy moon of about $250\unit{km}$ often quoted for the B ring's mass.

## Checks and limiting cases

As $\tau \to 0$ the transmission tends to 1 and the ring leaves no mark on a star's light. As $\tau$ grows large the transmitted light falls exponentially and the formula for $a$ breaks down, because particles hide behind one another and adding more mass no longer adds blocking area. Viewed nearly edge-on, $\sin B \to 0$ and even a tenuous ring becomes opaque along the line of sight, while its projected area shrinks towards zero.

## Common misconceptions

Rings are not solid sheets, and they do not rotate as a wheel: each particle follows Kepler's third law, so with Saturn's mass of 95 Earth masses the inner edge of the C ring completes an orbit in about $5.8$ hours and the outer edge of the A ring in about $14$ hours. Nor is a ring necessarily ancient. Dusty rings like Jupiter's would disappear in a short time without resupply, and whether Saturn's main rings formed with the planet or much later is still argued over. The Roche limit does not forbid moons inside it: small, strong moons survive there, held by their material strength rather than by gravity, and they shepherd and supply several rings.

## Where this leads

The two broad explanations for rings are a moon broken up by an impact and tides, or material that never managed to form a moon. Neither has been settled for any given system, though several rings appear young enough to favour break-up. Later pages take up the detail: *the rings of Saturn* covers the structure, mass and age debate of the main rings, and *ring dynamics* explains how moons confine narrow rings, open gaps and launch the waves from which surface densities are measured.
