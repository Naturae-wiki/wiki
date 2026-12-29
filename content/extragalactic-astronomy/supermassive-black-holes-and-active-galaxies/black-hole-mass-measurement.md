---
id: extragalactic-astronomy/supermassive-black-holes-and-active-galaxies/black-hole-mass-measurement
title: Measuring supermassive black hole masses
summary: Stellar and gas dynamics, masers and reverberation mapping as methods to weigh black holes in other galaxies.
prerequisites: [extragalactic-astronomy/supermassive-black-holes-and-active-galaxies/supermassive-black-holes-in-galaxy-centres, astrophysics/galaxies/active-galactic-nuclei]
tags: [extragalactic-astronomy, black-holes, stellar-dynamics, masers, reverberation-mapping]
aliases: [misura della massa dei buchi neri supermassicci, mappatura per riverberazione]
references:
  - title: "Reverberation mapping of active galactic nuclei: from X-ray corona to dusty torus"
    author: Cackett, Bentz, Kara
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC8188568/
    license: CC-BY-4.0
    note: Checked the method, cross-correlation, the mass formula, the calibration of f at 4 to 5, the extra factor of 2 to 3 and the radius-luminosity relation.
  - title: "The Distance to NGC 4258 from Individual Maser Component Tracking"
    author: van der Boom, Kushnir
    url: https://arxiv.org/abs/2601.14374
    license: CC-BY-4.0
    note: Checked the maser geometry, velocities and accelerations, the fitted mass and distance, and the doubts about percent-level precision.
  - title: "Supermassive black hole mass in the massive elliptical galaxy M87 from integral-field stellar dynamics using OASIS and MUSE with adaptive optics: assessing systematic uncertainties"
    author: Simon, Cappellari, Hartke
    url: https://arxiv.org/abs/2303.18229
    license: CC-BY-4.0
    note: Checked the gas, stellar and shadow masses of M87, the sphere of influence of 5 to 6 arcseconds and the mass-anisotropy degeneracy.
  - title: "ALMA CO(2-1) Gas Dynamics in NGC 315: A Multi-Method Benchmark for Supermassive Black Hole Mass Measurement"
    author: Nguyen, Boizelle et al.
    url: https://arxiv.org/abs/2608.31015
    license: CC-BY-4.0
    note: Checked the number of dynamical masses, the comparison of methods, and the gas and stellar masses of NGC 315.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A black hole gives itself away by what it does to the motion of things around it. To weigh one, find matter close enough to feel mainly its pull, measure how fast that matter moves and how far away it is, and use $M\approx v^2r/G$. In the Milky Way the matter can be a [single star](sagittarius-a-star.md). In other galaxies single stars near the centre cannot be separated, and astronomers use whatever tracer the galaxy offers: the blended light of many stars, a disc of gas, natural microwave lasers, or the flickering of an active nucleus. The methods share one equation and differ in what they know badly. This page follows each from its measurement to its weak point.

## Where the black hole rules

Let $\sigma$ be the velocity dispersion of the stars in the central part of the galaxy. The black hole of mass $M$ dominates within the **radius of influence**, where the orbital speed around it equals $\sigma$:

$$
r_\text{inf} = \frac{GM}{\sigma^2} .
$$

(Another definition takes the radius that encloses a mass of stars equal to $M$. The two can differ by a factor of a few.) For $M = 10^8\,M_\odot$ and $\sigma = 200\unit{km/s}$ this is $10.8\unit{pc}$. At a distance of $20\unit{Mpc}$ it spans $0.11$ arcseconds, close to the sharpest that single optical telescopes resolve, and at $100\unit{Mpc}$ only $0.02$. That is why direct measurements, about 200 so far, are confined mostly to nearby or very massive examples.

If the observations do not resolve $r_\text{inf}$, the black hole and the stars of the centre blur together, and more of one can be traded for less of the other.

## Stars: many orbits at once

A spectrum of the nucleus adds up the light of very many stars. Its absorption lines are shifted by their mean motion and broadened by their spread. If a massive dark body sits in the middle, the spread rises towards the centre.

To read a mass from it, use the balance of a steady spherical system. Random motion acts as a pressure $n\sigma_r^2$, where $n$ is the number density of stars and $\sigma_r$ their radial dispersion, as in the Jeans equation of [galactic dynamics](../../astrophysics/galaxies/galactic-dynamics.md). In spherical geometry a second term appears if the dispersion $\sigma_t$ in each sideways direction differs from $\sigma_r$. With $\beta = 1-\sigma_t^2/\sigma_r^2$,

$$
\frac{\dd(n\sigma_r^2)}{\dd r}+\frac{2\beta}{r}\,n\sigma_r^2 = -n\,\frac{GM(r)}{r^2} .
$$

Close to the black hole $M(r)\approx M$. Try $n\propto r^{-\gamma}$, constant $\beta$ and $\sigma_r^2\propto1/r$. Then $n\sigma_r^2\propto r^{-(\gamma+1)}$, its derivative is $-(\gamma+1)\,n\sigma_r^2/r$, and

$$
M = (1+\gamma-2\beta)\,\frac{r\sigma_r^2}{G} .
$$

The formula shows the weakness of the method. The same dispersion gives different masses for different $\beta$, that is, for stars on more radial or more circular orbits. With $\gamma = 1.5$, going from $\beta = 0$ to $\beta = 0.3$ changes the factor from $2.5$ to $1.9$. This is the **mass–anisotropy degeneracy**. It is reduced by fitting the full shape of the lines at many positions, not only their width, with models built from large sets of orbits. The mass and distribution of the stars must be fitted too. In return, the method needs no gas and no activity.

## Gas discs

Gas can settle into a thin rotating disc. If it moves on circles, at radius $r$ its speed is $v = \sqrt{GM(r)/r}$, and in a disc inclined by $i$ from face-on the largest line-of-sight speed is $v\sin i$. So

$$
M(r) = \frac{r\,v_\text{los}^2}{G\sin^2i} .
$$

The equation is simple, but the assumption of circular motion may fail. Hot ionised gas near an active nucleus is stirred by turbulence and outflows. If part of its support against gravity comes from such motion, it rotates more slowly than a circular orbit requires, and the mass comes out too low. An error in $i$ matters most for discs seen nearly face-on. Cold molecular gas, observed at millimetre wavelengths by interferometers such as ALMA, is much calmer and has become a preferred tracer.

## Masers: the cleanest case

In some active galaxies water vapour in a disc less than a parsec from the black hole amplifies microwaves, like a laser. The disc must be almost edge-on, because amplification needs a long path of gas at the same line-of-sight velocity. Such discs are therefore rare. The spots are so bright and small that radio telescopes linked across continents locate them to a few hundredths of a milliarcsecond or better.

The model case is NGC 4258. Masers at the two edges of its disc move at about $\pm1000\unit{km/s}$ relative to the galaxy, and their speeds fall as $1/\sqrt r$, as they must around a single compact mass. The left panel of the figure shows how an extended cluster would differ.

![Left: orbital speed in the disc of NGC 4258 for the published mass and distance, against angular distance in thousandths of an arcsecond. A dark cluster of the same total mass, here with a scale of 0.1 parsec, would give the dashed curve instead. A and B are the radii used in the worked example. Right: a simulated active nucleus, with vertical scales shifted. The emission line repeats the variations of the continuum later and smoothed; comparing the curves gives back a delay of 15.5 days, against 15 put in.](../../../figures/extragalactic-astronomy/supermassive-black-holes-and-active-galaxies/weighing-by-orbits-and-echoes.svg)

## Worked example: mass and distance of NGC 4258

The input values below are computed from the published disc fit and rounded; they stand in for a much larger set of real data. Angles $\theta$ are measured from the centre of the disc, and $D$ is the unknown distance, so that $r = \theta D$.

1. **Edge masers (B)** at $\theta = 4.65\unit{mas}$ move at $1000\unit{km/s}$. Since $v^2 = GM/(\theta D)$, the disc has the constant $k = v^2\theta = GM/D = 4.65\times10^6$ in units of $\mathrm{km^2\,s^{-2}\,mas}$.
2. **Front masers (A)** lie on the near side, in front of the centre. There the gas moves almost across our view, and its line-of-sight velocity changes in proportion to the offset on the sky, with slope $s = v/\theta = 280\unit{km/s}$ per mas. From $v^2 = k/\theta$ and $v = s\theta$ we get $\theta^3 = k/s^2 = 59.3$, so $\theta = 3.90\unit{mas}$ and $v = 1092\unit{km/s}$.
3. **Their acceleration** points away from us, towards the centre. Spectra taken over several years show their velocities drift by $a = 8.5\unit{km/s}$ per year, which is $2.69\times10^{-4}\unit{m/s^2}$. As $a = v^2/r$,

$$
r = \frac{(1.092\times10^6)^2}{2.69\times10^{-4}}\unit{m} = 4.43\times10^{15}\unit{m} = 0.144\unit{pc} .
$$

The angle $3.90\unit{mas}$ is $1.891\times10^{-8}\unit{rad}$, so $D = r/\theta = 7.6\unit{Mpc}$, and

$$
M = \frac{v^2r}{G} = \frac{(1.092\times10^6)^2\times4.43\times10^{15}}{6.674\times10^{-11}}\unit{kg} = 7.9\times10^{37}\unit{kg} = 4.0\times10^7\,M_\odot .
$$

The published fit has $3.97\times10^7\,M_\odot$ at $7.58\unit{Mpc}$, with quoted errors of about 1 percent. A reanalysis of 2026 that followed individual spots found distances from $6.7$ to $8.1\unit{Mpc}$, depending on which spots were selected and how they were matched between dates. It concludes that this way of using the present data cannot reach a precision of 1 percent.

## Reverberation: time instead of angle

In type 1 [active nuclei](../../astrophysics/galaxies/active-galactic-nuclei.md) the broad emission lines come from gas far too close in to be resolved, with rare exceptions. But the gas answers the flickering of the central source with a delay. Gas at distance $r$, in a direction that makes an angle $\theta$ with the line from the source away from us, sends its light along a path longer by $r(1+\cos\theta)$. Averaged over a spherical shell $\cos\theta$ vanishes, so the mean delay is

$$
\tau = \frac rc .
$$

Light curves of the continuum and of a line are shifted against each other until they match best. The peak or centroid of this *cross-correlation* gives $\tau$, which must be divided by $1+z$ for a source at redshift $z$. With the velocity width $V$ of the line,

$$
M = f\,\frac{c\tau V^2}{G} .
$$

The factor $f$ holds everything unknown about the geometry. If $V$ is the dispersion of the line, orbits in random directions have $V^2 = v^2/3$ and $f = 3$. A thin rotating ring has $V^2 = \tfrac12v^2\sin^2i$ and $f = 2/\sin^2i$: that is $8$ at $30^\circ$ and $17$ at $20^\circ$. Since $i$ is usually unknown, an average is fixed by demanding that active galaxies obey the same relation between black hole mass and stellar dispersion, the *M–σ relation*, as quiet ones. It comes out at 4 to 5.

**Example** (invented values): $\tau = 15$ days, $V = 1800\unit{km/s}$, $f = 4.5$. Then $r = 3.9\times10^{14}\unit{m}$, or $0.013\unit{pc}$, and $M = 4.3\times10^7\,M_\odot$. For one object the unknown geometry adds an uncertainty of a factor of 2 to 3.

Long campaigns can be avoided. The delay grows roughly as the square root of the luminosity, so one spectrum gives both $r$, from the brightness, and $V$. Such *single-epoch* masses exist for more than $10^5$ active nuclei, but they inherit every uncertainty above and add their own, above all for distant quasars unlike the nearby galaxies used for calibration.

## Do the methods agree?

In M87, for a distance of $16.8\unit{Mpc}$, ionised gas gave $2.7$ to $3.6\times10^9\,M_\odot$ and stars $5.4$ to $6.2\times10^9$. The size of the shadow gave $(6.5\pm0.7)\times10^9$. A later stellar analysis found $8.7\times10^9$, mainly because it used a different profile for the innermost stars. In NGC 315 cold gas gives $2.0\times10^9\,M_\odot$, 32 percent below the value from stars. The differences exceed many of the quoted errors, which usually describe the fit and not the assumptions behind it.

## Common misconceptions

- **"A small error bar means an accurate mass."** The systematic errors listed above are often larger.
- **"Broad lines are wide because the gas is hot."** Thermal motion of gas at $10^4\unit{K}$ is about $10\unit{km/s}$. The widths of thousands of kilometres per second are orbital.
- **"Reverberation is independent of the other methods."** Its scale $f$ is usually calibrated through stellar and gas-dynamical masses.
- **"The $M$–$\sigma$ relation measures black holes."** It predicts a likely value from the galaxy, which is not a measurement.

## Connections

The masses obtained here are the raw material of the *black hole mass and bulge relations* and of estimates of how close *quasars* and *Seyfert galaxies* come to their Eddington limit. The maser distance to NGC 4258 also anchors the [extragalactic distance ladder](../distances-and-scaling-relations/extragalactic-distance-ladder.md).
