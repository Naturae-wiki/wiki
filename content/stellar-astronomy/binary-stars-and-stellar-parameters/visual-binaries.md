---
id: stellar-astronomy/binary-stars-and-stellar-parameters/visual-binaries
title: Visual binaries and orbit determination
summary: How astronomers follow the relative orbit of a resolved pair of stars over years, correct it for the tilt of the orbit, and combine its angular size with the parallax and Kepler's third law to weigh the two stars.
prerequisites: [stellar-astronomy/binary-stars-and-stellar-parameters/binary-and-multiple-star-systems, astrophysics/observational-foundations/astronomical-distances]
tags: [stellar-astronomy, binary-stars, stellar-masses, astrometry, orbits]
aliases: [binarie visuali, stelle doppie visuali, orbita relativa]
references:
  - title: "Measuring Stellar Masses"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59899/index.cnxml
    license: CC-BY-4.0
    note: Checked the definition of a visual binary, Kepler's third law in solar units, and Sirius with about 20 au, about 50 years and 3.2 solar masses in total.
  - title: "The Nearest Stars, Brown Dwarfs, and White Dwarfs"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m60002/index.cnxml
    license: CC-BY-4.0
    note: Took the distance of Sirius A and B, 8.6 light-years, used to compute the parallax and the angular orbit size.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

A visual binary is a pair of stars that a telescope can separate and that is bound by gravity, so that over years one star is seen to move around the other. Following that motion is the oldest direct way of weighing stars. The observer measures, night after night and year after year, where the fainter star lies with respect to the brighter one. The points trace an ellipse on the sky. Once the tilt of the orbit is removed, the ellipse gives the period and the size of the orbit in angle, the parallax turns the angle into astronomical units, and Kepler's third law turns size and period into the total mass of the pair.

## The relative orbit and what is measured

Each star moves around the common centre of mass, but the easier thing to measure is the position of the companion relative to the primary. Seen from the primary, the companion follows a Keplerian ellipse with the primary at one focus, whose semi-major axis $a$ is the sum of the semi-major axes of the two orbits about the centre of mass. This **relative orbit** obeys [Kepler's laws](../../mechanics/gravitation-and-central-forces/keplers-laws.md) with the total mass $M_1+M_2$ in place of the mass of the Sun.

Each observation gives two numbers: the angular separation $\rho$, in arcseconds, and the position angle $\theta$, the direction of the companion measured from north through east. Historically these came from a filar micrometer at the eyepiece; today they come from speckle interferometry, adaptive optics, long-baseline interferometers and space astrometry, which reach separations far below the seeing limit of a ground-based telescope. A plot of $(\rho,\theta)$ over many years gives the **apparent orbit**.

## Why the apparent orbit is not the true one

The orbit plane is in general tilted to the sky by an inclination $i$. Projection onto the sky squeezes the ellipse along one direction by a factor $\cos i$. The result is still an ellipse, because a parallel projection is a linear map and maps ellipses to ellipses, but it is a different ellipse. Its eccentricity and semi-major axis are not those of the real orbit, and, as the figure shows, the primary no longer sits at a focus of the apparent ellipse.

![The dashed curve is a binary orbit of eccentricity 0.5 drawn in its own plane, with the primary star at a focus. The solid curve is the same orbit seen tilted by 60 degrees: it is squeezed perpendicular to the line of nodes, the primary is no longer at its focus, but the primary, the projected centre C and the projected periastron P still lie on one straight line.](../../../figures/stellar-astronomy/binary-stars-and-stellar-parameters/visual-binary-apparent-orbit.svg)

That displacement is the key to undoing the projection. A linear map keeps straight lines straight and keeps ratios of lengths along any one line. In the true orbit, the centre $C$ of the ellipse, the focus where the primary sits and the periastron point $P$ all lie on the major axis, and the distance from the centre to the focus is $ae$ while the distance from the centre to periastron is $a$. After projection, $C$, the primary and $P$ are still on one line, the projected major axis, and the primary still divides $CP$ in the ratio $e$:

$$
e=\frac{\overline{C\,\text{primary}}}{\overline{CP}}\quad\text{(lengths measured on the sky)} .
$$

So the true eccentricity can be read off the apparent ellipse. Knowing $e$, the projected positions of the foci and the shape of the apparent ellipse fix the remaining geometry: the inclination $i$, the position angle of the line of nodes $\Omega$ (where the orbit plane cuts the sky), the argument of periastron $\omega$, and the true angular semi-major axis $\alpha$. Together with the period $P_\text{orb}$ and the time of periastron passage, these are the seven classical orbital elements. In practice they are found by a least-squares fit of a Keplerian model to all the $(\rho,\theta)$ measurements, often through the linear Thiele–Innes constants, but the geometric argument shows why the problem has a solution at all.

One ambiguity remains. Positions on the sky cannot tell which half of the orbit lies nearer to us: the orbit and its mirror image in the plane of the sky project identically. So the ascending node cannot be told from the descending one, and $\Omega$ and $\omega$ are each known only up to $180^\circ$. Radial velocities of either star remove the ambiguity.

## From angles to masses

The fitted $\alpha$ is an angle. If the system has parallax $p$, a length of one astronomical unit at that distance subtends $p$, so the semi-major axis in astronomical units is

$$
a_\text{au}=\frac{\alpha}{p},
$$

with $\alpha$ and $p$ in the same angular unit. Kepler's third law for two bodies of masses $M_1$ and $M_2$ is

$$
P_\text{orb}^2=\frac{4\pi^2}{G\,(M_1+M_2)}\,a^3 .
$$

For the Earth and the Sun, $a=1\unit{au}$ and $P_\text{orb}=1\unit{yr}$ with a total mass very close to one solar mass, so dividing the binary's law by the Earth's eliminates $4\pi^2/G$:

$$
\frac{M_1+M_2}{M_\odot}=\frac{a_\text{au}^3}{P_\text{yr}^2}=\frac{(\alpha/p)^3}{P_\text{yr}^2}.
$$

Dimensional check: both sides are pure numbers once $a$ is in astronomical units and $P$ in years.

The individual masses need one more measurement. If the positions of both stars are measured against background stars, each star's own ellipse about the centre of mass is known, with angular semi-major axes $\alpha_1$ and $\alpha_2$ adding to $\alpha$. The centre of mass condition $M_1\alpha_1=M_2\alpha_2$ gives the ratio $M_2/M_1=\alpha_1/\alpha_2$, and with the sum, each mass. Radial velocities of both stars give the same ratio.

## Worked example: Sirius

Sirius and its white dwarf companion form a bright visual binary. The two stars are separated by about $20\unit{au}$ on average, with a period of about $50$ years, at a distance of $8.6$ light-years. One parsec is $3.26$ light-years, so the distance is $8.6/3.26 = 2.64\unit{pc}$ and the parallax is

$$
p=\frac{1}{2.64}=0.379'' .
$$

The angular semi-major axis on the sky (after correction for inclination) is then $\alpha = 20\times0.379 = 7.6''$. An observer who starts from what is measured, $\alpha=7.58''$, $p=0.379''$ and $P=50\unit{yr}$, finds

$$
a_\text{au}=\frac{7.58}{0.379}=20.0,\qquad \frac{M_1+M_2}{M_\odot}=\frac{20.0^3}{50^2}=\frac{8000}{2500}=3.2 .
$$

The pair weighs about $3.2$ solar masses. Splitting this total between the bright star and the white dwarf needs the absolute orbits of the two stars or their radial velocities, as described above.

## How sensitive the answer is

The total mass goes as $p^{-3}$. Differentiating the logarithm, $\delta M/M = 3\,\delta p/p$ (plus $3\,\delta\alpha/\alpha$ and $2\,\delta P/P$ for the other measurements, combined in quadrature if independent). A parallax good to 1 percent therefore limits the mass to 3 percent at best. This is why visual binary masses were few and rough before space astrometry, and why most precise stellar masses today come from eclipsing and double-lined spectroscopic binaries, where distances do not enter.

A limiting case checks the formula. If the companion were a planet of negligible mass orbiting a Sun-like star at $1\unit{au}$, $P=1\unit{yr}$, the formula returns $M_1+M_2=1\,M_\odot$, as it must.

## Common misconceptions

The bright star does not stand still while the faint one circles it: both move around the centre of mass, and the relative orbit is a mathematical construction, not the path of either star through space. The apparent ellipse is not the orbit; reading the period from it is safe, but its axes and eccentricity are distorted, and the primary is off its focus. Kepler's third law with the parallax gives the sum of the masses, not the mass of either star. Finally, a pair that looks close on the sky need not be a binary at all: an optical double shows straight-line, not orbital, relative motion.

## Where this fits

The page builds on the classification of [binary and multiple star systems](binary-and-multiple-star-systems.md) and on [parallax](../../astrophysics/observational-foundations/astronomical-distances.md). The same Kepler's law, without the need for a distance, returns in *spectroscopic binaries and the mass function* and *eclipsing binaries and their light curves*, and the masses from all three kinds of binary are combined in *measuring stellar masses* and used to establish *the mass-luminosity relation*.
