---
id: astrophysics/planetary-systems-and-exoplanets/exoplanet-detection-methods
title: Exoplanet detection methods
summary: Radial velocity, transit, microlensing and direct imaging techniques used to find planets around other stars.
prerequisites: [astrophysics/planetary-systems-and-exoplanets/planet-formation]
tags: [astrophysics, exoplanets, radial-velocity, transits, gravitational-microlensing, direct-imaging]
aliases: [metodi di rivelazione degli esopianeti, metodo delle velocità radiali, metodo dei transiti]
references:
  - title: Methods of detecting exoplanets
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Methods_of_detecting_exoplanets
    license: CC-BY-SA-4.0
    note: Checked 13 m/s and 9 cm/s for the Sun, transit odds 0.47 and 10 percent, 80 ppm, 1999 transits, false positives, microlensing range, 1992 pulsar planets, imaging of 2M1207b and HR 8799.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Seen from a nearby star, the Earth would be billions of times fainter than the Sun and almost touching it: a firefly beside a searchlight, viewed from another continent. For this reason nearly all known **exoplanets**, planets of other stars, were found without being seen. We watch the star, and look for what the planet does to it. It makes the star wobble, it hides a little of its light, or its gravity bends the light of another star behind. Each effect reveals different properties, and each method is blind in its own way. A census of planets makes sense only if we know what the net lets through.

We write $M_*$ and $R_*$ for the mass and radius of the star, $m$ and $R_p$ for those of the planet, $a$ for the semi-major axis of the orbit and $P$ for its period. The inclination $i$ is the angle between the orbit's axis and the line of sight, so $i = 90^\circ$ is an orbit seen edge-on.

## Radial velocity: the star's wobble

Star and planet both circle their common centre of mass. If the relative orbit is a circle of radius $a$, the star moves on one of radius $a_* = a\,m/(M_*+m)$, at speed $2\pi a_*/P$. Only the component along the line of sight shifts the spectral lines, by the Doppler effect. Its amplitude is

$$
K = \frac{2\pi a}{P}\,\frac{m\sin i}{M_*+m} .
$$

Eliminate $a$ with [Kepler's third law](../../mechanics/gravitation-and-central-forces/keplers-laws.md), $a = [G(M_*+m)P^2/4\pi^2]^{1/3}$, where $G$ is the gravitational constant:

$$
K = \left(\frac{2\pi G}{P}\right)^{1/3}\frac{m\sin i}{(M_*+m)^{2/3}} .
$$

For an orbit of eccentricity $e$ the result is divided by $\sqrt{1-e^2}$, and the curve is no longer a sine. The period and $K$ are measured, $M_*$ is estimated from the star's spectrum, and since $m\ll M_*$ the formula gives $m\sin i$. This is a *minimum* mass: the tilt stays unknown.

**Numbers.** Jupiter ($P = 11.9$ years) moves the Sun by $K = 12.5\unit{m/s}$, the Earth by $0.089\unit{m/s}$. A speed of $1\unit{m/s}$ shifts a line at $500\unit{nm}$ by $1.7\times10^{-6}\unit{nm}$. Instruments reach this level by averaging thousands of lines and holding a stable reference. The best go somewhat below $1\unit{m/s}$, but stars themselves seethe and carry spots at that level. The first planet found around a star like the Sun, 51 Pegasi b, was announced by Michel Mayor and Didier Queloz in 1995, with $K$ near $56\unit{m/s}$ and a period of only $4.2$ days.

**What it favours.** $K\propto m\,P^{-1/3}M_*^{-2/3}$: heavy planets, close orbits, light stars.

## Transits: the star's shadow

If the orbit is nearly edge-on, the planet crosses the star's disk once per orbit. Neglecting the planet's own light and the darkening of the star's edge, the fraction of light lost is the ratio of the areas,

$$
\delta = \left(\frac{R_p}{R_*}\right)^2 ,
$$

which gives the planet's *radius* if $R_*$ is known. For Jupiter and the Sun $\delta = 1.0$ percent. For the Earth it is $8.4\times10^{-5}$, too small to measure through the unsteady air, so such searches are made from space.

**How long.** For a circular orbit with $a\gg R_*$, the planet moves at $2\pi a/P$ and crosses at most the full diameter, $2R_*$, in

$$
T\approx\frac{P}{\pi}\,\frac{R_*}{a} .
$$

An Earth crosses the Sun in 13 hours, once a year.

**How likely.** A transit is seen if the planet's centre passes, on the sky, within $R_*$ of the star's centre. At closest approach the distance is $a\cos i$, so we need $\cos i<R_*/a$. For orbits oriented at random, $\cos i$ is spread evenly between 0 and 1, because the area of a sphere between two parallel planes is proportional to their distance. So

$$
\text{probability} = \frac{R_*}{a} .
$$

It is $0.47$ percent for an Earth–Sun twin and $9$ percent at $0.05\unit{AU}$. Therefore transit surveys, such as that of the *Kepler* space telescope, watch very many stars at once. A dip must repeat at regular intervals, and imitations, such as a pair of eclipsing stars in the background, must be excluded, often with velocities.

![Computed signals. Left: velocity of a Sun-like star with a planet of one Jupiter mass and a 4-day period, on a circular orbit (solid) and with eccentricity 0.5 (dashed). Middle: central transit across a Sun-like star at 1 AU, for a planet as large as Jupiter (solid) and Neptune (dashed). Right: a background star brightened by a single lens (dashed) and by the same lens with a planet of a thousandth of its mass (solid), which adds a brief spike](../../../figures/astrophysics/planetary-systems-and-exoplanets/planet-signals.svg)

## Worked example: density of a hot giant

HD 209458 b was the first planet seen in transit, in 1999. Take rounded values: $P = 3.525$ days, $K = 84\unit{m/s}$, $\delta = 1.46$ percent (after correcting for the darker edge of the star's disk), $M_* = 1.12\,M_\odot$ and $R_* = 1.16\,R_\odot$.

1. Since it transits, $\sin i\approx1$ and
$$
m = K\left(\frac{P}{2\pi G}\right)^{1/3}M_*^{2/3} = 1.3\times10^{27}\unit{kg} = 0.68\ \text{Jupiter masses}.
$$
2. $R_p = \sqrt{0.0146}\times1.16\,R_\odot = 9.8\times10^7\unit m = 1.36$ Jupiter radii (equatorial, $7.15\times10^7\unit m$).
3. The density is $m/(\tfrac43\pi R_p^3) = 330\unit{kg/m^3}$, a third of that of water. It is a ball of gas, swollen by the heat of a star only $a = 0.047\unit{AU}$ away.

Neither method alone could tell this. Together they distinguish gas from rock, which is why planets with both measurements matter most for the theory of their formation. During the transit some starlight also filters through the planet's atmosphere, which opens the way to its composition.

## Microlensing: the star as a lens

Mass bends light. According to general relativity, a ray passing a mass $M$ at distance $b$ is deflected by the small angle $4GM/(c^2b)$, where $c$ is the speed of light. Let a lens star lie at distance $D_L$ and a background source star at $D_S$. Let $\beta$ be the angle on the sky between lens and source, and $\theta$ the angle at which an image appears, so that $b = D_L\theta$. The geometry of small angles gives $\theta D_S = \beta D_S+(D_S-D_L)\,4GM/(c^2D_L\theta)$, or

$$
\beta = \theta-\frac{\theta_E^2}{\theta},\qquad
\theta_E = \sqrt{\frac{4GM}{c^2}\,\frac{D_S-D_L}{D_LD_S}} .
$$

The **Einstein angle** $\theta_E$ is the radius of the bright ring seen at perfect alignment. In units of $\theta_E$, with $u = \beta/\theta_E$, the two images are at $y_\pm = \tfrac12(u\pm\sqrt{u^2+4})$. Lensing preserves the brightness of each patch of sky, so each image is magnified by the ratio of areas, $|(y/u)\,\dd y/\dd u| = y_\pm^2/(u\sqrt{u^2+4})$. The images are too close to separate; we see the sum,

$$
A = \frac{y_+^2+y_-^2}{u\sqrt{u^2+4}} = \frac{u^2+2}{u\sqrt{u^2+4}} .
$$

As the lens drifts past, $u$ falls and rises, and the source brightens and fades once, by the same factor in all colours. A planet near one of the images distorts it and adds a short extra signal.

**Example.** A lens of $0.3\,M_\odot$ at $4\unit{kpc}$ in front of a source at $8\unit{kpc}$ has $\theta_E = 0.55$ milliarcseconds, or $2.2\unit{AU}$ at the lens. Moving across at $200\unit{km/s}$ it crosses this radius in 19 days. The planet's signal lasts roughly $\sqrt{m/M}$ of this time: about a day for Jupiter, an hour and a half for an Earth. The method is best for planets at one to ten astronomical units, that is, around $\theta_E$. It reaches planets thousands of parsecs away and even planets without a star, but the alignment does not repeat.

## Direct imaging: seeing the planet

Two quantities matter: contrast and separation. A planet of reflectivity $A_g$ reflects, at full phase, about

$$
\frac{F_p}{F_*}\approx A_g\left(\frac{R_p}{a}\right)^2
$$

of the starlight. This is $4\times10^{-9}$ for Jupiter and $5\times10^{-10}$ for the Earth (with assumed $A_g = 0.5$ and $0.3$); at half phase, when the planet stands farthest from the star, it is a few times less. At $10\unit{pc}$ the two would stand $0.52$ and $0.10$ arcseconds from the Sun. A telescope of diameter $D = 8\unit m$ can in principle resolve $\lambda/D = 0.04$ arcseconds at $1.6\unit{\mu m}$, so the difficulty is the glare more than the angle. A mask (*coronagraph*) blocks the star, and fast deformable mirrors correct the blur of the air.

Young giant planets are far easier. Still hot from their formation, they glow in the infrared: at $1000\unit K$ a Jupiter-sized body has $3\times10^{-5}$ of the Sun's brightness at $2.2\unit{\mu m}$, treating both as blackbodies. So the images obtained so far, like those of the giants around HR 8799, show mostly young, massive planets on wide orbits. Imaging gives the planet's own light, and so its spectrum. Its mass, however, must usually be inferred from models of cooling.

## Which method finds what

| Method | Measures | Best for | Main weakness |
|---|---|---|---|
| radial velocity | $m\sin i$, $P$, $e$ | heavy, close planets of quiet stars | unknown tilt |
| transit | $R_p$, $P$ | large, close planets | rare alignment, false alarms |
| microlensing | $m/M$, projected distance | cold planets, distant stars | happens once |
| imaging | light, orbit | young giants far out | contrast |

Two more deserve mention. **Timing** uses a natural clock: planets were found around a *pulsar* in 1992, before any around ordinary stars, and shifts of transit times betray further planets. **Astrometry** measures the wobble on the sky. Its angle is $(m/M_*)\,a/d$ at distance $d$, half a milliarcsecond for Jupiter and the Sun at $10\unit{pc}$, and it *grows* with $a$.

## Checks, common mistakes and limits

- **Dimensions.** $(Gm/P)^{1/3}$ has units $(\mathrm{m^3\,s^{-3}})^{1/3} = \mathrm{m/s}$, and the remaining factors in $K$ are a ratio of masses.
- **Limits.** For $i\to0$, $K\to0$: a face-on orbit is invisible to the Doppler method. For $u\to\infty$, $A\to1$: no alignment, no magnification.
- **"Hot Jupiters are the most common planets."** They are the easiest to find. Corrected for bias, they accompany only around 1 percent of Sun-like stars.
- **"No dip means no planet."** Most planetary systems are simply tilted.
- **Forgetting the star.** $m$ and $R_p$ come from ratios. An error of 5 percent in $R_*$ alone is 15 percent in the planet's density.
- **Limits.** The formulas assume one planet, circular orbits where stated, a quiet star and a uniform disk.

## Connections

The orbits are those of the [two-body problem](../../mechanics/gravitation-and-central-forces/two-body-problem.md). The masses, sizes and orbits found here test the theory of [planet formation](planet-formation.md). *Exoplanet atmospheres and habitability* goes on from the transit method to ask what these worlds are like.
