---
id: astrophysics/compact-objects/astrophysical-black-holes
title: Astrophysical black holes
summary: Regions of spacetime from which nothing escapes, formed by the collapse of massive stars or by mergers.
prerequisites: [astrophysics/compact-objects/neutron-stars]
tags: [astrophysics, compact-objects, event-horizon, general-relativity, supermassive-black-holes, x-ray-binaries]
aliases: [buchi neri astrofisici, buco nero, buchi neri stellari e supermassicci]
references:
  - title: Black hole
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Black_hole
    license: CC-BY-SA-4.0
    note: Checked mass classes, Sagittarius A* mass and star S2, the 2019 image, GW150914 masses, photon sphere at 1.5 radii, 5.7 to 42 percent efficiency, 62 nK for one solar mass, 1916 and 1939 papers.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A neutron star has a greatest possible mass. What happens to a collapsing core that is heavier? No known force can stop it, and general relativity gives the answer: the matter falls inside a surface from which nothing can return, not even light. What remains is a **black hole**. For an outside observer it is the simplest object in astronomy. It has no solid surface, no composition, no temperature that we could measure, only a mass and a spin. (An electric charge would be possible, but surrounding gas would soon neutralise it.) Black holes are dark, but their surroundings are not. This page asks how astronomers find them, weigh them, and become convinced that nothing else would fit.

## The horizon

For [neutron stars](neutron-stars.md) we met the **Schwarzschild radius** of a mass $M$,

$$
r_\text s = \frac{2GM}{c^2} = 2.95\unit{km}\times\frac{M}{M_\odot},
$$

where $G$ is the gravitational constant and $c$ the speed of light. If a non-rotating mass lies entirely within $r_\text s$, the sphere of this radius is an **event horizon**: signals sent from inside never reach the outside. Setting the Newtonian escape velocity equal to $c$ happens to give the same formula, but the picture is different. A stone thrown from inside the horizon does not rise and fall back. Every possible path, for light too, leads inwards.

The radius is proportional to the mass, not to its cube root. So the mean density needed is

$$
\frac{M}{\tfrac43\pi r_\text s^3} = \frac{3c^6}{32\pi G^3M^2}\propto\frac1{M^2} .
$$

For $10\,M_\odot$ it is $1.8\times10^{17}\unit{kg/m^3}$, near nuclear density. For $6.5\times10^9\,M_\odot$ it is $0.44\unit{kg/m^3}$, thinner than air. Making a very massive black hole needs no exotic matter. (The volume used is the Euclidean one. It is a convenient measure, not the volume inside.)

A real black hole rotates, and is described by the *Kerr* solution. Its spin is measured by a number from 0 to 1, the fraction of the greatest possible angular momentum, $GM^2/c$. The formulas below are for zero spin.

## Orbits near a black hole

Far away, a black hole attracts exactly like a star of the same mass. The difference appears within a few $r_\text s$. For a particle in free fall, general relativity gives an equation much like the Newtonian one for the [effective potential](../../mechanics/gravitation-and-central-forces/effective-potential.md). We quote it:

$$
\left(\frac{\dd r}{\dd\tau}\right)^2 = \frac{\mathcal E^2}{c^2}-V(r),\qquad
V(r) = \left(1-\frac{r_\text s}{r}\right)\left(c^2+\frac{L^2}{r^2}\right),
$$

where $\tau$ is the particle's own time and $\mathcal E$ and $L$ are its constant energy (rest energy included) and angular momentum, both per unit mass. Expanding the product gives $c^2-2GM/r+L^2/r^2-r_\text sL^2/r^3$. The middle terms are twice the Newtonian effective potential. The last is new: an attraction that wins at small $r$. The centrifugal barrier now has a top.

Circular orbits need $\dd V/\dd r = 0$:

$$
\frac{c^2r_\text s}{r^2}-\frac{2L^2}{r^3}+\frac{3r_\text sL^2}{r^4} = 0
\quad\Longrightarrow\quad
r = \frac{L^2}{c^2r_\text s}\left(1\pm\sqrt{1-\frac{3c^2r_\text s^2}{L^2}}\right).
$$

The plus sign is a minimum of $V$, a stable orbit; the minus sign a maximum, an unstable one. As $L$ decreases they approach and merge when $L^2 = 3c^2r_\text s^2$, at

$$
r_\text{ISCO} = 3r_\text s = \frac{6GM}{c^2},
$$

the **innermost stable circular orbit**. Closer in, a particle that loses a little angular momentum falls in.

**Energy released.** At this orbit $V = \left(1-\tfrac13\right)\left(c^2+\tfrac{3c^2r_\text s^2}{9r_\text s^2}\right) = \tfrac23\cdot\tfrac43c^2 = \tfrac89c^2$. On a circular orbit $\mathcal E^2 = c^2V$, so $\mathcal E = \sqrt{8/9}\,c^2 = 0.943\,c^2$. Gas that spirals slowly from far away to this orbit must therefore give up

$$
1-\sqrt{8/9} = 5.7\ \text{percent}
$$

of its rest energy, eight times what hydrogen fusion yields. For a black hole with the greatest spin and gas turning the same way, the figure reaches 42 percent. This is what makes black holes bright.

**Light.** Photons can circle, on an unstable orbit, at $r = 1.5\,r_\text s$. A ray coming from far away is captured if it is aimed closer to the centre than $b = \tfrac{3\sqrt3}2r_\text s = 2.6\,r_\text s$. Against a bright background the hole therefore shows a dark disc of this radius, its **shadow**, larger than the horizon.

![Left: effective potential for three values of the angular momentum. A dot marks each stable circular orbit; at the last stable one, at three Schwarzschild radii, the minimum disappears. Right: computed paths of light near a black hole (black disc). Rays aimed closer than 2.6 Schwarzschild radii are captured (dashed), the others are bent (solid). The dotted circle is the light orbit](../../../figures/astrophysics/compact-objects/black-hole-orbits-and-light.svg)

## Three ways to weigh the invisible

**1. A star circling nothing: the Galactic Centre.** Infrared telescopes have followed the star S2 around the radio source Sagittarius A\* through a full orbit. Its period is $16.05$ years and the semi-major axis of its ellipse appears as $0.1255$ arcseconds. At a distance of $8180\unit{pc}$ this is $a = 0.1255\times8180 = 1027\unit{AU}$. [Kepler's third law](../../mechanics/gravitation-and-central-forces/keplers-laws.md), in units of years, astronomical units and solar masses, gives

$$
M = \frac{a^3}{P^2} = \frac{1027^3}{16.05^2}\,M_\odot = 4.2\times10^6\,M_\odot .
$$

At its closest S2 passes at about $120\unit{AU}$, some $1400$ Schwarzschild radii, moving at $7700\unit{km/s}$. All that mass is inside that orbit and shows no light of stars.

**2. A star pulled by a dark companion.** In an *X-ray binary* a normal star circles an unseen partner that feeds on its gas. From the Doppler shifts of the visible star we get the period $P$ and the amplitude $K$ of its velocity along the line of sight. Suppose circular orbits, with radii $a_1$ (star, mass $M_1$) and $a_2$ (partner, mass $M_2$) about the centre of mass, $a = a_1+a_2$ and $M_1a_1 = M_2a_2$. Seen at an inclination $i$, $K = 2\pi a_1\sin i/P$. Insert $a = a_1(M_1+M_2)/M_2$ in Kepler's law $4\pi^2a^3/P^2 = G(M_1+M_2)$:

$$
f\equiv\frac{PK^3}{2\pi G} = \frac{M_2^3\sin^3i}{(M_1+M_2)^2} < M_2 .
$$

The **mass function** $f$ is a lower limit to the partner's mass, whatever $M_1$ and $i$ are. In V404 Cygni, $P = 6.47$ days and $K = 208.5\unit{km/s}$ give $f = 6.1\,M_\odot$. That is far above the maximum mass of a neutron star, at most about $3\,M_\odot$. The first strong candidate of this kind was Cygnus X-1, whose mass is put between about 14 and 21 solar masses.

**3. Gravitational waves.** On 14 September 2015 the LIGO detectors recorded the merger of two black holes of roughly 35 and 30 solar masses, GW150914. About $3\,M_\odot c^2 = 5\times10^{47}\unit J$ left as gravitational waves in a fraction of a second. Such signals give the masses directly and show that black holes also grow by merging.

**And an image.** In April 2019 the Event Horizon Telescope, a network of radio dishes, showed a bright ring around a dark centre in the galaxy M87. For $6.5\times10^9\,M_\odot$ at $16.8\unit{Mpc}$ the predicted shadow diameter is $3\sqrt3\,r_\text s/d = 40$ microarcseconds, and the observed ring is about $42$. For Sagittarius A\*, with the mass and distance above, the prediction is $53$, and its image, published later, agrees too.

## Families and origins

- **Stellar black holes**, from a few to about a hundred solar masses, are left by the collapse of massive stars. Whether a given star leaves a neutron star or a black hole depends on its core and on how much matter falls back.
- **Supermassive black holes**, $10^5$ to $10^{10}\,M_\odot$, sit at the centres of most large galaxies. When they are fed they shine as *active galactic nuclei*. How they started is an open question. They may have grown from remnants of the first stars or from the direct collapse of large gas clouds, by accretion and mergers.
- **Intermediate** ones, $10^2$ to $10^5\,M_\odot$, are few and less certain.

Karl Schwarzschild published the solution in 1916, and J. Robert Oppenheimer and Hartland Snyder showed in 1939 that a collapsing ball of gas without pressure ends this way.

## Checks and common mistakes

- **Dimensions.** $GM/c^2$: $\mathrm{(m^3\,kg^{-1}\,s^{-2})\,kg/(m^2\,s^{-2})} = \mathrm m$.
- **Newtonian limit.** For $L\gg cr_\text s$ the stable orbit is at $r\approx2L^2/(c^2r_\text s) = L^2/GM$, as for planets.
- **"Black holes suck everything in."** If the Sun became a black hole of the same mass, the Earth's orbit would not change. Only paths within a few $r_\text s$ are doomed.
- **"Tides always tear you apart at the horizon."** The stretching over a length $h$ is about $2GMh/r_\text s^3\propto M^{-2}$. For $h = 2\unit m$ it is $2\times10^8\unit{m/s^2}$ at $10\,M_\odot$ and $10^{-3}\unit{m/s^2}$ at Sagittarius A\*.
- **"They evaporate."** Stephen Hawking's radiation corresponds to $62\unit{nK}$ for one solar mass and less for larger ones, far colder than the cosmic background at $2.7\unit K$. Astrophysical black holes absorb more than they emit.
- **What is really proved.** Observations show large dark masses in tiny volumes, whose surroundings behave as general relativity predicts. The horizon itself cannot be seen directly, and the theory's infinite density at the centre is taken as a sign that it is incomplete there.

## Connections

Black holes begin where [neutron stars](neutron-stars.md) end. *Accretion* explains how the 5.7 percent is turned into light, and *active galactic nuclei* apply it to the largest examples. The binary formula for $f$ returns, for planets, in *exoplanet detection methods*.
