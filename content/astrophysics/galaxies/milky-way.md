---
id: astrophysics/galaxies/milky-way
title: "The Milky Way"
summary: "Structure of our Galaxy, with its disk, bulge, halo and spiral arms, and our position within it."
prerequisites: []
tags: [astrophysics, galaxies, milky-way, galactic-structure, galactic-rotation]
aliases: [Via Lattea, la Galassia, struttura della Galassia]
status: ai-draft
generated_by: claude-fable-5-2
reviews: []
references:
  - title: "Milky Way"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Milky_Way"
    license: "CC-BY-SA-4.0"
    note: "Disk diameter, number of stars, stellar and total mass, Sun's speed and height, bar size and angle, arm names, Sgr A* mass, classification, ages, satellites."
  - title: "Galactic Center"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Galactic_Center"
    license: "CC-BY-SA-4.0"
    note: "Distance to the Galactic Centre (GRAVITY value and the range of estimates since 2000), obscuration by dust."
  - title: "Globular cluster"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Globular_cluster"
    license: "CC-BY-SA-4.0"
    note: "Number of Milky Way globular clusters, their place in the halo, Shapley's 1918 argument and why his distances were too large."
  - title: "Thin disk"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Thin_disk"
    license: "CC-BY-SA-4.0"
    note: "Scale height and scale length of the thin disk, its share of the disk stars, comparison with the thick disk."
  - title: "Oort constants"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Oort_constants"
    license: "CC-BY-SA-4.0"
    note: "Measured values of A and B (Gaia, 2017) and their meaning as local shear and vorticity."
---

The **Milky Way** is the galaxy we live in: a flattened, rotating system of a few hundred billion stars, gas and dust, held together by gravity. From inside it we see its disk edge-on, as the faint band of light that crosses the night sky and gives the Galaxy its name. Because we sit inside the disk, and dust hides most of it at visible wavelengths, its shape had to be reconstructed piece by piece. The picture to keep in mind is a thin disk with a swelling in the middle, wrapped in a large, sparse, roughly spherical halo, with the Sun in the disk a little more than half-way out. This page describes those parts, shows how our position in the Galaxy was found, and derives from the Sun's orbit the mass that lies inside it.

Distances are in parsecs: $1\unit{pc} = 3.086\times10^{16}\unit{m} \approx 3.26$ light-years, and $1\unit{kpc} = 10^3\unit{pc}$. Masses are in solar masses, $M_\odot = 1.989\times10^{30}\unit{kg}$.

## The parts of the Galaxy

**Disk.** Most of the stars, and almost all the cold gas and dust, lie in a disk whose stars can be followed out to a diameter of about $27\unit{kpc}$. The density of stars falls roughly exponentially both outwards and away from the mid-plane,

$$
\rho(R, z) \approx \rho_0\, e^{-R/R_d}\, e^{-|z|/h},
$$

where $R$ is the distance from the rotation axis, $z$ the height above the mid-plane, $R_d$ the **scale length** and $h$ the **scale height** (both lengths: the distance over which the density drops by a factor $e$). For the **thin disk**, which holds about $95\%$ of the disk stars, $h \approx 300\unit{pc}$ and $R_d$ is estimated between $2.5$ and $4.5\unit{kpc}$. The disk is therefore several tens of times wider than it is thick. A second, more diffuse population, the **thick disk**, reaches further from the plane; its stars are older and poorer in heavy elements. Stars are still forming in the thin disk today.

**Bulge and bar.** The central few kiloparsecs hold a dense concentration of mostly old stars, the **bulge**. It is not round: much of it is an elongated **bar**, whose half-length is estimated between $1$ and $5\unit{kpc}$ and which points $10^\circ$ to $50^\circ$ away from our line of sight to the centre. The Milky Way is classified as a barred spiral galaxy. At the very centre sits the compact radio source Sagittarius A\*, a black hole of about $4\times10^{6}\,M_\odot$.

**Stellar halo.** Around the disk is a roughly spherical, very sparse halo of old stars. Its most conspicuous members are the **globular clusters**, compact balls of hundreds of thousands of stars each; more than $150$ are known. They are among the oldest objects in the Galaxy, close to the age of the universe, and many move on orbits that are inclined to the disk or even retrograde.

**Dark halo.** The motions of stars, gas and satellite galaxies require far more mass than the $5$ to $6\times10^{10}\,M_\odot$ found in stars: estimates of the total mass are around $10^{12}\,M_\odot$, most of it in an extended halo that emits no light. This is the subject of *evidence for dark matter*.

![Schematic map of the Milky Way, to scale. Left: the disk seen from the north galactic pole, with the central bar, the Sun's orbit (dashed) and the directions of galactic longitude $l$ seen from the Sun. Right: the Galaxy seen edge-on, with the thin disk, the bulge and the halo of globular clusters (dashed circle of radius 20 kpc; cluster positions are illustrative).](../../../figures/astrophysics/galaxies/milky-way-structure.svg)

The figure shows the two views to scale. On the right, the thin disk is the narrow band and the globular clusters fill a sphere around it, concentrated towards the centre. On the left, the directions of [galactic longitude](../observational-foundations/celestial-coordinates.md) $l$ are drawn from the Sun: $l = 0^\circ$ points to the centre and $l = 90^\circ$ along the direction of rotation.

## Where we are

Counting stars in different directions suggests, misleadingly, that the Sun is near the centre: the counts fall off similarly all around the band of the Milky Way. The reason is dust in the disk, which dims starlight so strongly that in visible light we see only a few kiloparsecs in the plane.

The way out is to use objects that lie *outside* the dusty plane. In 1918 Harlow Shapley measured distances to globular clusters from the variable stars they contain and found their distribution to be lopsided: most lie in one half of the sky, around the constellation Sagittarius. If the clusters form a system centred on the centre of the Galaxy, as their orbits require, then the Sun must be far from that centre, in the direction opposite to Sagittarius. This is the method illustrated in the right panel of the figure: the Sun is displaced from the centre of the cloud of clusters. Shapley's own distances were too large, because the variable stars he used are fainter than he assumed and because he ignored the dimming by dust, but the conclusion stands.

Today the distance from the Sun to the Galactic Centre is known from the orbits of stars around Sagittarius A\*:

$$
R_0 = 8.18 \pm 0.03\unit{kpc} \approx 26\,700\ \text{light-years}
$$

(GRAVITY collaboration; other determinations since 2000 lie between $7.4$ and $8.7\unit{kpc}$). The Sun is also very close to the mid-plane, between $5$ and $30\unit{pc}$ to its north, which is much less than the scale height. It lies at the inner edge of a minor spiral feature, the Orion Arm.

## Rotation and the mass inside the Sun's orbit

The disk is supported against gravity by rotation: its stars move on nearly circular orbits around the centre, all in the same sense. The Sun's orbital speed is about $V_0 = 220\unit{km/s}$.

**Worked example: the galactic year.** For a [circular orbit](../../mechanics/gravitation-and-central-forces/circular-orbits.md) of radius $R_0 = 8.2\unit{kpc} = 2.53\times10^{20}\unit{m}$,

$$
T = \frac{2\pi R_0}{V_0} = \frac{2\pi \times 2.53\times10^{20}\unit{m}}{2.2\times10^{5}\unit{m/s}} = 7.2\times10^{15}\unit{s} \approx 230\ \text{million years}.
$$

In its $4.6$ billion years the Sun has completed about $20$ orbits.

**Worked example: enclosed mass.** For a star on a circular orbit, gravity supplies the centripetal acceleration, $V^2/R = g(R)$. If the mass inside the orbit were distributed spherically, the [shell theorem](../../mechanics/gravitation-and-central-forces/shell-theorem.md) would give $g = GM(<R)/R^2$, where $M(<R)$ is the mass inside radius $R$ and $G = 6.674\times10^{-11}\unit{m^3\,kg^{-1}\,s^{-2}}$. Then

$$
M(<R) = \frac{V^2 R}{G}, \qquad M(<R_0) = \frac{(2.2\times10^{5})^2 \times 2.53\times10^{20}}{6.674\times10^{-11}}\unit{kg} = 1.8\times10^{41}\unit{kg} \approx 9\times10^{10}\,M_\odot .
$$

**Checks.** Dimensions: $[V^2R/G] = [L]^2[T]^{-2}[L]\,/\,[L]^3[M]^{-1}[T]^{-2} = [M]$. The acceleration that keeps the Sun on its orbit is $V_0^2/R_0 \approx 1.9\times10^{-10}\unit{m/s^2}$, eleven orders of magnitude below the acceleration of gravity at the Earth's surface. Size of the error: a flattened disk pulls somewhat harder in its plane than a sphere of the same mass, so the formula overestimates the mass of a pure disk, by some tens of per cent at most and not by a factor of several. The result already exceeds the estimated mass of all the stars of the Galaxy, although part of them lie outside the Sun's orbit, and the estimates of the total mass are ten times larger still. The reason is that $V(R)$, the **rotation curve**, stays close to $200$–$220\unit{km/s}$ far beyond the Sun, so that $M(<R) \propto R$ keeps growing where the starlight has faded.

## Differential rotation and the Oort constants

Since $V$ is roughly constant, the angular velocity $\Omega(R) = V/R$ decreases outwards: the disk does not turn like a rigid body. Inner stars overtake us and outer stars fall behind. This **differential rotation** is what we measure locally.

Take a star on a circular orbit of radius $R$, seen from the Sun at distance $d$ and galactic longitude $l$. Let $\alpha$ be the angle between the star's velocity and the line of sight. The star's speed along the line of sight is $R\,\Omega(R)\cos\alpha$, and the Sun's own motion contributes $R_0\Omega_0 \sin l$ along the same line. In the triangle Sun–star–centre the sine rule gives $R\cos\alpha = R_0 \sin l$, so the line-of-sight velocity of the star relative to the Sun is

$$
v_r = \left[\Omega(R) - \Omega_0\right] R_0 \sin l .
$$

For a nearby star, $d \ll R_0$, we have $R - R_0 \approx -d\cos l$ and $\Omega(R) - \Omega_0 \approx -(\dd\Omega/\dd R)_{R_0}\, d\cos l$. Using $\sin l\cos l = \tfrac12 \sin 2l$,

$$
v_r = A\, d\, \sin 2l, \qquad A = -\frac{R_0}{2}\left(\frac{\dd\Omega}{\dd R}\right)_{R_0}.
$$

The same expansion for the velocity across the line of sight gives $v_t = d\,(A\cos 2l + B)$ with $B = A - \Omega_0$. $A$ and $B$ are the **Oort constants**; $A$ measures the local shear and $B$ the local rotation of the flow. From their definitions,

$$
A - B = \Omega_0 = \frac{V_0}{R_0}, \qquad A + B = -\left(\frac{\dd V}{\dd R}\right)_{R_0}.
$$

**Limiting cases.** For rigid rotation $\Omega$ is constant, so $A = 0$ and no star shows a line-of-sight velocity. For a flat rotation curve, $\Omega = V_0/R$ gives $A = -B = V_0/(2R_0)$.

**Comparison with data.** Measurements with the Gaia satellite give $A = 15.3 \pm 0.4$ and $B = -11.9 \pm 0.4\unit{km\,s^{-1}\,kpc^{-1}}$. Then $A - B = 27.2\unit{km\,s^{-1}\,kpc^{-1}}$ and $V_0 = 27.2 \times 8.18 \approx 222\unit{km/s}$, in agreement with the value used above, while $A + B = 3.4\unit{km\,s^{-1}\,kpc^{-1}}$ means the rotation curve near the Sun falls by only a few kilometres per second per kiloparsec: it is nearly flat, and $A \neq 0$ rules out rigid rotation.

## Spiral arms

The young, bright stars and the gas clouds of the disk are concentrated in **spiral arms**. Four main arms are usually named (Perseus, Norma and Outer, Scutum–Centaurus, Carina–Sagittarius), together with smaller features such as the Orion Arm that holds the Sun. Their exact layout is uncertain, because we observe them from inside and through dust; they are traced mainly by radio and infrared observations of gas and star-forming regions.

The arms cannot be fixed sets of stars. With a flat rotation curve, a star at $R = 4\unit{kpc}$ completes an orbit in half the time taken by a star at $8\unit{kpc}$, so a pattern made of the same stars would be wound into a tight spiral of more than ten turns within a few billion years. The arms are instead thought to be regions of higher density through which stars and gas pass, much as cars pass through a traffic jam; gas compressed on entering an arm forms the bright young stars that make the arm visible.

## Common mistakes

- **"The Sun is at the centre", or "in the outskirts".** It is $8.2\unit{kpc}$ from the centre in a disk whose stars extend to about $13\unit{kpc}$: slightly beyond half-way out.
- **"The Galaxy rotates like a wheel."** The speed, not the angular velocity, is roughly constant with radius, so the inner parts complete their orbits sooner.
- **"The spiral arms are where the stars are."** The arms stand out because of rare, very luminous young stars; the bulk of the disk's stellar mass is spread much more smoothly.
- **"The band of the Milky Way is the whole Galaxy."** The band is the nearby part of the disk seen from inside. Apart from rare events such as supernova 1987A in the Large Magellanic Cloud, every individual star visible to the naked eye, in any direction, belongs to the Galaxy.
- **Treating $M = V^2R/G$ as the total mass.** It is the mass *inside* radius $R$, under the assumption of circular orbits and a roughly spherical distribution.

## Connections

This page uses [universal gravitation](../../mechanics/gravitation-and-central-forces/universal-gravitation.md) and [circular orbits](../../mechanics/gravitation-and-central-forces/circular-orbits.md), and the galactic coordinates defined in [celestial coordinates](../observational-foundations/celestial-coordinates.md). *Galactic dynamics* builds on the rotation curve, the enclosed mass and the Oort constants introduced here, and treats orbits that are not exactly circular. The gas and dust of the disk are described in *phases of the interstellar medium*. The gap between the mass traced by rotation and the mass seen in stars is taken up in *evidence for dark matter*. The Milky Way is not isolated: it is orbited by smaller satellite galaxies, among them the Large and Small Magellanic Clouds.
