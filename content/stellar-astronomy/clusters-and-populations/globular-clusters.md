---
id: stellar-astronomy/clusters-and-populations/globular-clusters
title: Globular clusters
summary: Old, dense, nearly spherical clusters of hundreds of thousands of stars in the Galactic halo and bulge, their structure, internal dynamics, ages and multiple stellar populations.
prerequisites: [astrophysics/galaxies/milky-way]
tags: [astrophysics, star-clusters, stellar-dynamics, galactic-halo]
aliases: [ammasso globulare, ammassi globulari]
references:
  - title: "Star Clusters"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59926/index.cnxml
    license: CC-BY-4.0
    note: Checked the number in the Galaxy, diameters, masses and star numbers, halo and bulge location, Omega Centauri's distance and red giants near 4000 K.
  - title: "Globular cluster"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Globular_cluster
    license: CC-BY-SA-4.0
    note: Checked relaxation time of order a billion years, mass segregation, core collapse in about 20 percent, binaries as heat source, multiple populations, NGC 2808 and 12.7 Gyr ages.
  - title: "Physical and Orbital Data for the Planets (Astronomy 2e, appendix)"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59998/index.cnxml
    license: CC-BY-4.0
    note: Checked Neptune's semi-major axis of 30.06 AU, used to compare a light-month with the size of its orbit.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

A globular cluster is a ball of stars, typically some hundreds of thousands of them, packed into a region a few tens of light-years across and bound tightly enough by its own gravity to have survived for most of the age of the Universe. Seen through a telescope it looks like a fuzzy sphere that resolves into stars at the edge but merges into a glowing blur towards the centre. Because its stars formed at nearly the same time, and because the cluster is old, it is a fossil from the youngest days of the [Milky Way](../../astrophysics/galaxies/milky-way.md). It is also a laboratory for gravitational dynamics: the stars are close enough together that, over billions of years, their mutual pulls reshape the whole system.

## What a globular cluster is

The Milky Way has about 150 known globular clusters. Most lie in the spherical halo that surrounds the disc, and some lie in the central bulge; a few are more than 60,000 light-years from the disc. Their diameters range from about 50 to more than 450 light-years, their masses from about $10^4$ to $10^6$ solar masses, and their membership from $10^4$ to $10^6$ stars. The most massive in our Galaxy is Omega Centauri, at about 16,000 light-years, which contains several million stars.

Three properties set them apart from the [open clusters](open-clusters.md) of the disc. They are old, with ages of billions of years. They are poor in elements heavier than helium, which astronomers call metals, as expected for stars that formed before many generations of earlier stars had enriched the gas. And they are dense: in the inner parts the stars are packed far more tightly than around the Sun, so that from a planet orbiting a central star the nearest neighbours would be light-months away. Their brightest stars are red giants with surface temperatures of about $4000\unit{K}$, because all the hot, massive stars they once had have long since died. On a [Hertzsprung-Russell diagram](../../astrophysics/stars/hertzsprung-russell-diagram.md) such a cluster shows a main sequence cut off at a turnoff below about one solar mass, a red giant branch, a horizontal branch of helium-burning stars and, at faint magnitudes, white dwarfs.

## Structure: a dense core and a tidal edge

The light of a globular cluster falls off smoothly from the centre. Astronomers describe this with three radii. The core radius is where the surface brightness drops to half its central value. The half-light radius encloses half the total light, and it ranges from a few to a few tens of parsecs. The tidal radius is where the pull of the Galaxy on a star equals the pull of the cluster; stars that wander beyond it are stripped away and join the halo, sometimes as long tidal streams that trace the cluster's orbit. The ratio of tidal to core radius, called the concentration, ranges from loose clusters with large cores to so-called core-collapsed clusters whose brightness keeps rising into the very centre.

## Why the stars rearrange themselves: two-body relaxation

In a galaxy, a star moves in the smooth average field of all the others and almost never feels any single one. In a globular cluster that is no longer true over the cluster's lifetime, and the reason can be derived.

Take a cluster of $N$ stars of mass $m$, radius $R$ and typical speed $v$. A star passing another at impact parameter $b$ gets a small sideways kick. The force is about $Gm^2/b^2$ and acts for a time of about $2b/v$, so the change in speed is

$$
\delta v \approx \frac{2Gm}{bv}.
$$

The kicks point in random directions, so their squares add. In one crossing of the cluster, the number of stars passed with impact parameter between $b$ and $b+\dd b$ is the fraction of the cluster's cross-section in that ring, times $N$: $N\,2\pi b\,\dd b/(\pi R^2)$. Summing $\delta v^2$ over all rings from a smallest impact parameter $b_\text{min}$ out to $R$ gives

$$
\Delta v^2 \approx \int_{b_\text{min}}^{R} \left(\frac{2Gm}{bv}\right)^2 \frac{2Nb\,\dd b}{R^2} = 8N\left(\frac{Gm}{Rv}\right)^2 \ln\Lambda, \qquad \Lambda = \frac{R}{b_\text{min}}.
$$

A bound cluster in equilibrium obeys the virial theorem, so $v^2 \approx GNm/R$, which means $Gm/(Rv) = v/N$. Then each crossing changes the squared speed by $\Delta v^2 \approx 8v^2\ln\Lambda/N$. The star's original velocity has been forgotten once the accumulated $\Delta v^2$ reaches $v^2$, which takes $N/(8\ln\Lambda)$ crossings. The smallest relevant impact parameter is roughly $R/N$, the distance at which one star would deflect another strongly, so $\Lambda \approx N$ and

$$
t_\text{relax} \approx \frac{N}{8\ln N}\, t_\text{cross}, \qquad t_\text{cross} = \frac{R}{v}.
$$

Each factor carries the units of time only through $t_\text{cross}$; the ratio in front is a pure number, as it must be.

![The ratio of relaxation time to crossing time, N divided by 8 ln N, plotted on logarithmic axes against the number of stars, rising from about 18 for an open cluster of a thousand stars to about nine thousand for a globular cluster and some hundreds of millions for a large galaxy.](../../../figures/stellar-astronomy/clusters-and-populations/relaxation-time-ratio.svg)

## A worked example

Take a cluster of $5\times10^5$ solar masses with a half-mass radius of $3\unit{pc}$, values chosen for illustration but typical. A refinement of the virial estimate for the mean squared speed is $\langle v^2\rangle \approx 0.4\,GM/r_\text{h}$. With $G = 4.30\times10^{-3}\unit{pc\,(km/s)^2}$ per solar mass,

$$
\langle v^2\rangle \approx 0.4 \times \frac{4.30\times10^{-3}\times 5\times10^5}{3} \approx 287\unit{(km/s)^2},
$$

so $v \approx 17\unit{km/s}$ in three dimensions, or about $10\unit{km/s}$ along one line of sight, which is the kind of velocity dispersion measured from the Doppler shifts of individual giants. The crossing time is $3\unit{pc}/17\unit{km/s}$. With $1\unit{pc} = 3.086\times10^{13}\unit{km}$ this is $5.5\times10^{12}\unit{s}$, or $0.17$ million years.

If the mean stellar mass is half a solar mass, $N = 10^6$ and $N/(8\ln N) = 10^6/(8\times13.8) \approx 9000$. The relaxation time is then about $9000\times0.17 \approx 1.6\times10^3$ million years, roughly $1.6$ billion years. This matches the order of one billion years usually quoted for real clusters. A cluster billions of years old has lived through several relaxation times, so its stars have exchanged energy many times over.

```python
import numpy as np
G, M, rh, N = 4.30e-3, 5e5, 3.0, 1e6      # pc (km/s)^2 / Msun, Msun, pc
v = np.sqrt(0.4 * G * M / rh)              # km/s
t_cross = rh * 3.086e13 / v / 3.156e13     # Myr
t_relax = N / (8 * np.log(N)) * t_cross / 1e3
print(f"v = {v:.1f} km/s, t_cross = {t_cross:.2f} Myr, t_relax = {t_relax:.1f} Gyr")
```

```output
v = 16.9 km/s, t_cross = 0.17 Myr, t_relax = 1.6 Gyr
```

## Consequences of relaxation

Relaxation drives a globular cluster towards a state like a gas in thermal contact, with a twist. Encounters tend to share kinetic energy equally, so heavy stars slow down and sink towards the centre while light stars speed up and move outwards. This mass segregation is observed: binaries and massive stars are concentrated in cores. Some stars gain enough energy to exceed the escape speed and leave, slowly evaporating the cluster, while the tidal field of the Galaxy strips its outskirts. About a fifth of the Milky Way's globular clusters show the signature of core collapse. Because a self-gravitating system has negative heat capacity, the core that loses energy to the halo contracts and heats up instead of cooling, which feeds the runaway called core collapse. Binary stars in the core halt it: a hard binary that meets a third star tends to tighten and fling the intruder out faster, so it acts as an energy source. Dense cores also make stellar collisions and exchanges common enough to create unusual objects, such as blue stragglers above the turnoff and millisecond pulsars spun up in binaries.

## Ages and multiple populations

Because the stars of a cluster share a distance and nearly a birth date, the luminosity of the main-sequence turnoff gives an age once the distance is known. Globular clusters come out among the oldest objects in the Galaxy; dating by the coolest white dwarfs has given ages as great as about 12.7 billion years. Their ages therefore set a lower limit on the age of the Universe. Fitting theoretical isochrones is the subject of a later page.

For decades globular clusters were treated as the textbook example of a simple stellar population, one age and one composition. Modern observations show that nearly all globular clusters contain multiple populations of stars that differ slightly in composition and age, and that can appear as split sequences in colour-magnitude diagrams. In NGC 2808, for example, high-precision imaging separates three close but distinct main sequences, and the most massive clusters, such as Omega Centauri, are the clearest cases. How these populations formed is still debated.

## Misconceptions and limits

A globular cluster is not a miniature galaxy: its dynamics are shaped by star-star encounters over its lifetime, while a large galaxy is effectively collisionless, as the figure shows. Nor are its stars close to touching: a light-month, the spacing in a dense core, is about 5000 astronomical units, more than eighty times the diameter of Neptune's orbit. Nor are all globular clusters alike in composition: the metal-rich ones are associated with the bulge and the metal-poor ones with the halo, although both groups are very old. Finally, the relaxation formula is an order-of-magnitude result: real clusters have a spectrum of masses and a density that varies with radius, so the relaxation time in the core is much shorter than at the half-mass radius.

## Where this leads

The page builds on the structure of the [Milky Way](../../astrophysics/galaxies/milky-way.md) and the stellar evolution summarised in the [Hertzsprung-Russell diagram](../../astrophysics/stars/hertzsprung-russell-diagram.md). The *colour-magnitude diagrams of star clusters*, *isochrone ages* and *stellar populations* pages use globular clusters as their main examples, and the low-mass giants that dominate their light are described on the page on [the red giant branch and the helium flash](../evolved-stars/red-giant-branch.md).
