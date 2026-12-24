---
id: astrophysics/observational-foundations/astronomical-distances
title: Astronomical distances
summary: The distance ladder from parallax to standard candles, used to measure distances from the solar system to remote galaxies.
prerequisites: [astrophysics/observational-foundations/magnitudes]
tags: [astrophysics, parallax, distance-ladder, cepheids, standard-candles, parsec]
aliases: [distanze astronomiche, scala delle distanze cosmiche, parallasse annua]
references:
  - title: Cosmic distance ladder
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Cosmic_distance_ladder
    license: CC-BY-SA-4.0
    note: Checked the astronomical unit, the parallax angle, Cepheid range (29 Mpc) and errors, Hubble's 1923 work, Baade's correction, the 0.1 magnitude scatter of Type Ia supernovae and the range of H0.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A photograph of the sky is flat. A faint point of light may be a small star nearby or a brilliant galaxy a billion times farther off, and nothing in the image says which. Almost everything physical about a source, its size, its luminosity, its mass, stays unknown until its distance is found. No single method covers the whole range, from planets to the most remote galaxies. Astronomers use a chain of methods instead, the **distance ladder**: a geometrical method measures nearby objects, these calibrate the brightness of some recognisable type of star, that type is then found in farther places and calibrates something brighter still. Each rung stands on the one below, and so do its errors.

## The first rung: parallax

Hold up a finger and look at it with one eye, then the other: it jumps against the background. The Earth's orbit supplies two "eyes" very far apart. Over a year, a nearby star traces a small ellipse against the distant background stars. Its **parallax** $p$ is the angle that the radius of the Earth's orbit, one **astronomical unit** (au), would subtend seen from the star. The apparent swing over six months is therefore up to $2p$.

![Left: a nearby star seen from opposite sides of the Earth's orbit shifts against the background. The parallax p is half of the total shift; real angles are smaller than one arcsecond. Right: approximate ranges of the methods. Neighbouring rungs overlap, and in the overlap the nearer one calibrates the farther one; radar only fixes the length of the baseline](../../../figures/astrophysics/observational-foundations/parallax-and-distance-ladder.svg)

In the right triangle of the figure, with $d$ the distance from the Sun to the star and $a = 1\unit{au}$,

$$
\tan p = \frac{a}{d}.
$$

All stellar parallaxes are below one arcsecond, so $\tan p = p$ to better than one part in $10^{10}$, with $p$ in radians. One radian is $180\times3600/\pi = 206\,265$ arcseconds. Hence

$$
d = \frac{a}{p} = \frac{206\,265\unit{au}}{p/1''} .
$$

The length $206\,265\unit{au}$ is the **parsec**, the distance at which one astronomical unit subtends one arcsecond. The rule becomes

$$
d\,[\mathrm{pc}] = \frac{1}{p\,['']} .
$$

The astronomical unit is defined as exactly $149\,597\,870\,700\unit{m}$, which gives $1\unit{pc} = 3.0857\times10^{16}\unit{m}$. Its size was found by timing radar echoes from planets and signals from spacecraft, so the whole ladder rests on a light travel time.

**Example.** Proxima Centauri, the nearest star after the Sun, has $p = 0.768''$, so $d = 1/0.768 = 1.30\unit{pc}$, or $4.25$ light-years.

**Range.** Since $d = 1/p$, a small error $\sigma_p$ in the parallax gives

$$
\sigma_d = \left|\frac{\dd d}{\dd p}\right|\sigma_p = \frac{\sigma_p}{p^2}
\quad\Longrightarrow\quad
\frac{\sigma_d}{d} = \frac{\sigma_p}{p} = \sigma_p\,d .
$$

The relative error grows in proportion to the distance. With $\sigma_p = 0.02$ milliarcseconds, typical of the *Gaia* satellite for fairly bright stars, it reaches 10 percent at $0.1/(2\times10^{-5}) = 5000\unit{pc}$. This covers a good part of our Galaxy, but no other large galaxy.

## Standard candles

A **standard candle** is an object whose luminosity can be known without knowing its distance. If its absolute magnitude is $M$ and we observe an apparent magnitude $m$, the [distance modulus](magnitudes.md) gives

$$
m - M = 5\log_{10}\frac{d}{10\unit{pc}} + A
\quad\Longrightarrow\quad
d = 10^{\,1+(m-M-A)/5}\unit{pc},
$$

where $A$ is the dimming by interstellar dust, in magnitudes, in the same band. The formula assumes the inverse-square law in a static, flat space, which holds well for redshifts much below 1.

Let $\mu = m-M-A$ have an uncertainty $\sigma_\mu$. Since $\ln d = \mu\ln(10)/5 + \text{const}$,

$$
\frac{\sigma_d}{d} = \frac{\ln 10}{5}\,\sigma_\mu = 0.461\,\sigma_\mu .
$$

An error of $0.1$ magnitudes is a distance error of about 5 percent, *at any distance*. That is the great advantage over parallax: a candle does not become less accurate because it is far, only because it is faint.

**Cepheids.** Cepheid variables are pulsating supergiant stars whose brightness rises and falls regularly over days to months. Henrietta Leavitt discovered that the brighter ones pulsate more slowly. The reason can be sketched. A star pulsates in about the time a pressure disturbance, or free fall, takes to cross it, which depends only on its mean density: $P\propto(G\bar\rho)^{-1/2}\propto R^{3/2}M_*^{-1/2}$, with $R$ the radius and $M_*$ the mass. Cepheids have a narrow range of surface temperatures, so their luminosity goes roughly as $R^2$. A larger star is therefore both brighter and slower. One calibration, from Cepheids with measured parallaxes, is

$$
M_V \approx -4.05 - 2.43\left(\log_{10}\frac{P}{1\unit{day}} - 1\right).
$$

A Cepheid with $P = 30\unit{days}$ then has $M_V = -5.21$, about $10^4$ times the visual luminosity of the Sun. Stars this bright can be picked out in other galaxies, out to a few tens of megaparsecs ($1\unit{Mpc} = 10^6\unit{pc}$) with the Hubble Space Telescope. In 1923 Edwin Hubble used them to show that the Andromeda Nebula lies far outside the Milky Way.

**Type Ia supernovae.** These are thermonuclear explosions of [white dwarfs](../compact-objects/white-dwarfs.md). They reach similar peak luminosities, near $M\approx-19.3$ in blue and visual light. They are not identical: those that fade more slowly are intrinsically brighter. After correcting for this, the remaining scatter is only about $0.1$ magnitudes. Being some $10^{5.6}$ times brighter than a Cepheid of $30$ days, they can be seen across a large part of the observable universe. But none has exploded close enough for a parallax, so their absolute magnitude must be taken from galaxies that also contain Cepheids, or another calibrated candle.

## The last rung: the Hubble flow

Beyond the Local Group, spectra show that galaxies recede, faster the farther they are. For redshifts $z\ll1$,

$$
v \approx cz \approx H_0\,d,
$$

with $c$ the speed of light and $H_0$ the **Hubble constant**, in kilometres per second per megaparsec. The ladder supplies the $d$ needed to find $H_0$; after that a redshift alone gives a distance. The rule fails for nearby galaxies, whose random velocities of a few hundred $\mathrm{km/s}$ are as large as the expansion itself. At high redshift "distance" needs a careful definition, which depends on the *cosmological model*.

## Worked example: climbing the ladder

The magnitudes below are invented but realistic.

**Step 1.** In a galaxy X, a Cepheid (one of many, in practice) pulsates with a period of $30\unit{days}$ and has mean $m_V = 24.5$, dimmed by $A = 0.2$. Its absolute magnitude is $-5.21$, so $\mu = 24.5+5.21-0.2 = 29.51$ and $d = 10^{1+29.51/5}\unit{pc} = 8.0\unit{Mpc}$.

**Step 2.** A Type Ia supernova in X peaked at $m = 10.2$ after correction for dust and fading rate. Its absolute magnitude is $M = 10.2-29.51 = -19.31$. The supernova is now a calibrated candle.

**Step 3.** A similar supernova in a remote galaxy Y peaks at a corrected $m = 16.1$. Then $\mu = 16.1+19.31 = 35.41$ and $d = 121\unit{Mpc}$. The $5.9$ magnitudes between the two supernovae alone give the distance ratio, $10^{5.9/5} = 15.1$.

**Step 4.** Lines in the spectrum of Y are shifted by $z = 0.0285$, so $v\approx cz = 8540\unit{km/s}$ and

$$
H_0 \approx \frac{8540\unit{km/s}}{121\unit{Mpc}} \approx 71\unit{km/s/Mpc}.
$$

This lies inside the range of 60 to 80 found by actual studies.

**How the error climbs.** Suppose the zero point $-4.05$ is wrong and Cepheids are really $0.1$ magnitudes brighter. Every $\mu$ after step 1 increases by $0.1$, every distance grows by the factor $10^{0.02} = 1.047$, and $H_0$ falls by the same factor. Observing a thousand more supernovae would not reveal the mistake. This happened on a large scale: Walter Baade found that two types of Cepheid with different luminosities had been confused, and extragalactic distances doubled, which corresponds to $5\log_{10}2 = 1.5$ magnitudes.

## Checks

- **Dimensions.** $a/p$ is a length because radians are dimensionless; $v/H_0$ is $\mathrm{(km/s)/(km\,s^{-1}\,Mpc^{-1})} = \mathrm{Mpc}$.
- **Limits.** As $p\to0$, $d\to\infty$. When $m-M-A = 0$, $d = 10\unit{pc}$, as the definition of absolute magnitude requires.
- **Consistency.** Where two rungs overlap they must agree. Independent routes, such as eclipsing binary stars, whose sizes follow from their orbits, test the ladder without using its lower rungs.

## Common mistakes

- **Using the full swing as the parallax.** $p$ corresponds to a baseline of $1\unit{au}$, not the $2\unit{au}$ between January and July.
- **Inverting a poor parallax.** With a 20 percent error, $p = 1.0\pm0.2$ milliarcseconds means $830$ to $1250\unit{pc}$: the interval is not symmetric, and the mean of $1/p$ overestimates the distance. A noisy parallax can even be negative, which only says that the true parallax is smaller than, or comparable to, the error.
- **Ignoring dust.** Omitting $A = 0.2$ in step 1 would put galaxy X about 10 percent too far.
- **Adding random and systematic errors alike.** Scatter averages out over many objects; a wrong calibration does not.
- **Forgetting selection.** In a survey limited by apparent brightness, the most distant objects detected are the unusually luminous ones. Assigning them the average $M$ makes them seem too close.

## Connections

The page turns the distance modulus of [magnitudes](magnitudes.md) into a measuring tool. The velocities of the last rung come from *astronomical spectroscopy*. Matching the main sequences of two star clusters in the *Hertzsprung–Russell diagram* gives another rung, and the correction $A$ is the subject of *interstellar dust and extinction*. The *cosmological redshift* and *Hubble's law* pages explain what the final rung measures.
