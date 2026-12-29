---
id: stellar-astronomy/binary-stars-and-stellar-parameters/spectroscopic-binaries
title: Spectroscopic binaries and the mass function
summary: Periodic Doppler shifts reveal binaries too close to resolve. The radial-velocity curve gives the period, eccentricity and velocity amplitudes, and from them the mass function, or each mass times the cube of the sine of the inclination when both stars are seen.
prerequisites: [stellar-astronomy/binary-stars-and-stellar-parameters/binary-and-multiple-star-systems, observational-astronomy/photometry-astrometry-and-spectroscopy/measuring-radial-velocities]
tags: [stellar-astronomy, binary-stars, stellar-masses, spectroscopy, radial-velocity]
aliases: [binarie spettroscopiche, funzione di massa]
references:
  - title: "Measuring Stellar Masses"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59899/index.cnxml
    license: CC-BY-4.0
    note: Checked double and merging lines, the radial-velocity curve about a systemic velocity, Mizar A (104 d), typical periods of days to months and separations below 1 AU.
  - title: "Diameters of Stars"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59900/index.cnxml
    license: CC-BY-4.0
    note: Checked that Algol was shown to be a single-lined spectroscopic binary in 1889, its faint companion's lines being too weak to see.
  - title: "A Python Code to Determine Orbital Parameters of Spectroscopic Binaries"
    author: Milson, Barton, Bennett
    url: https://arxiv.org/abs/2011.13914
    license: CC-BY-4.0
    note: Checked the radial-velocity equation with true anomaly and argument of periastron, the semi-amplitude K, and that only a1 sin i can be found from velocities.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

Most binary stars are far too close together, or too far away, for a telescope to split them. Yet as the two stars circle their centre of mass, each spends half of every orbit moving towards us and half moving away, and its spectral lines shift to the blue and to the red in step. A spectroscopic binary is a star whose lines swing back and forth with a fixed period. Plotting the line-of-sight velocity against time gives a radial-velocity curve, and the shape and height of that curve hold almost everything Kepler's laws can tell us about the orbit. What they cannot tell us is the tilt of the orbit, and that one missing angle shapes the whole subject: it is why the result is a mass function rather than a mass.

## Single-lined and double-lined systems

If the two stars have comparable brightness, the spectrum shows two sets of lines that move in opposite directions, split apart when one star approaches and the other recedes, and merge when both move across the line of sight. Such a system is double-lined (SB2). Mizar A, whose doubled and merging lines were noticed in 1889, has a period of 104 days. If one star is much fainter, its lines are lost in the glare of the other and only one set moves: the system is single-lined (SB1). Algol was confirmed as a binary in this way in the same year, from the shifting lines of the bright star alone. Many companions in single-lined systems are low-mass main-sequence stars, white dwarfs, neutron stars or black holes, which is why the mass function matters well beyond ordinary stars.

Periods of spectroscopic binaries span a wide range, but the most easily studied have periods of days to months and separations below an astronomical unit. Short periods mean large velocities and many cycles per observing season; very long periods give small amplitudes that take years to cover.

## The radial-velocity curve of a Keplerian orbit

Let star 1 move on an ellipse of semi-major axis $a_1$ and eccentricity $e$ about the centre of mass, with period $P$. Its position in the orbit is described by the true anomaly $\nu$, the angle from periastron. The orbit plane is tilted by the inclination $i$ to the plane of the sky ($i = 90^\circ$ is edge-on), and periastron lies at an angle $\omega$ from the ascending node, measured in the orbit plane. The height of the star above the sky plane is $z = r\sin(\nu+\omega)\sin i$, where $r = a_1(1-e^2)/(1+e\cos\nu)$ is its distance from the centre of mass.

The radial velocity is $\dot z$. Differentiating, $\dot z = \sin i\,[\dot r\sin(\nu+\omega) + r\dot\nu\cos(\nu+\omega)]$. Kepler's second law gives $r^2\dot\nu = h$, constant, with $h = 2\pi a_1^2\sqrt{1-e^2}/P$. From the orbit equation, $\dot r = h e\sin\nu/[a_1(1-e^2)]$ and $r\dot\nu = h(1+e\cos\nu)/[a_1(1-e^2)]$. Inserting these and using $\sin\nu\sin(\nu+\omega) + \cos\nu\cos(\nu+\omega) = \cos\omega$,

$$
v_{r,1}(t) = \gamma + K_1\left[\cos(\nu+\omega) + e\cos\omega\right],\qquad
K_1 = \frac{2\pi a_1\sin i}{P\sqrt{1-e^2}},
$$

where $\gamma$ is the systemic velocity of the centre of mass and $K_1$ is the semi-amplitude, half the difference between the largest and smallest velocity. Star 2 obeys the same equation with $K_2$ and $\omega$ increased by $180^\circ$, so its curve is the mirror image about $\gamma$. To get $v_r$ as a function of time one solves Kepler's equation $M = E - e\sin E$ for the eccentric anomaly $E$, with mean anomaly $M = 2\pi(t-T_0)/P$, and converts $E$ to $\nu$.

A circular orbit gives a pure sine wave. An eccentric orbit gives a skewed curve: the star whips through periastron quickly, so the velocity changes sharply there and slowly near apastron. Fitting the curve therefore yields $P$, $e$, $\omega$, the time of periastron $T_0$, $\gamma$ and $K_1$. What it cannot yield separately is $a_1$ and $i$: only the product $a_1\sin i$ appears.

![Computed radial-velocity curves of a double-lined binary with semi-amplitudes 50 and 80 km/s about a systemic velocity of 20 km/s. Left, a circular orbit: two mirror-image sine waves. Right, the same amplitudes with eccentricity 0.5, where each curve is skewed by the fast passage through periastron. Solid and dashed lines distinguish the stars.](../../../figures/stellar-astronomy/binary-stars-and-stellar-parameters/spectroscopic-binary-rv-curves.svg)

## The mass function

Kepler's third law for the relative orbit, of semi-major axis $a = a_1 + a_2$, is $G(M_1+M_2)P^2 = 4\pi^2a^3$. The centre of mass condition gives $a_1 = aM_2/(M_1+M_2)$. Replace $a_1\sin i$ by its value from $K_1$, $a_1\sin i = K_1P\sqrt{1-e^2}/2\pi$, cube it and divide by Kepler's law:

$$
f(M) \equiv \frac{M_2^3\sin^3 i}{(M_1+M_2)^2} = \frac{P K_1^3\,(1-e^2)^{3/2}}{2\pi G}.
$$

The right-hand side contains only measured quantities, so the mass function $f(M)$ is known for every single-lined binary. It has units of mass. Since $\sin i \le 1$ and $M_1 + M_2 > M_2$, it is a strict lower limit on the mass of the unseen companion: $M_2 > f(M)$. This is the argument used to identify stellar black holes in X-ray binaries, where a mass function larger than the greatest mass a neutron star can have rules out a neutron star whatever the inclination and the visible star's mass.

For a double-lined binary both semi-amplitudes are known. Their ratio gives the mass ratio directly, since each star's orbit scales inversely with its mass: $K_1/K_2 = a_1/a_2 = M_2/M_1$. Adding the two orbits and repeating the argument gives each mass separately, up to the same factor:

$$
M_{1,2}\sin^3 i = \frac{P\,(1-e^2)^{3/2}\,(K_1+K_2)^2\,K_{2,1}}{2\pi G}.
$$

## A worked example

Take an illustrative double-lined binary with a circular orbit, $P = 10.0$ days $= 8.64\times10^5\unit{s}$, $K_1 = 50.0\unit{km/s}$ and $K_2 = 80.0\unit{km/s}$, the system of the figure. With $G = 6.674\times10^{-11}\unit{m^3\,kg^{-1}\,s^{-2}}$ and $M_\odot = 1.989\times10^{30}\unit{kg}$:

The mass ratio is $M_2/M_1 = 50/80 = 0.625$. The mass of star 1 is

$$
M_1\sin^3 i = \frac{(8.64\times10^5)(1.30\times10^5)^2(8.0\times10^4)}{2\pi(6.674\times10^{-11})} = 2.79\times10^{30}\unit{kg} = 1.40\,M_\odot,
$$

and $M_2\sin^3 i = 0.625\times1.40 = 0.875\,M_\odot$. The separation is $a\sin i = P(K_1+K_2)/2\pi = 1.79\times10^{10}\unit{m}$, or $0.119\unit{AU}$, about 26 solar radii.

If only star 1 had been visible, the mass function would be $f(M) = PK_1^3/2\pi G = 2.58\times10^{29}\unit{kg} = 0.129\,M_\odot$: a true but weak statement that the companion exceeds $0.13\,M_\odot$.

The inclination matters strongly. At $i = 80^\circ$, $\sin^3 i = 0.955$ and $M_1 = 1.47\,M_\odot$; at $i = 60^\circ$, $\sin^3 i = 0.650$ and $M_1 = 2.16\,M_\odot$. If the system also eclipses, $i$ is close to $90^\circ$ and the masses are fixed to a few per cent. This is why [eclipsing binaries](eclipsing-binaries.md) that are also double-lined are the main source of precise stellar masses.

## Checking the formulae

Kepler's third law in solar units, $a^3 = (M_1+M_2)P^2$ with $a$ in AU and $P$ in years, is an independent check. With $M_1 + M_2 = 2.276\,M_\odot$ and $P = 10/365.25 = 0.02738$ years, $a = (2.276\times0.02738^2)^{1/3} = 0.1195\unit{AU}$, the same as from the velocities, as it must be for $i = 90^\circ$.

Two limits check the mass function. If the companion is a test particle, $M_2 \ll M_1$, then $f(M) \approx M_2^3\sin^3 i/M_1^2$, which is tiny: planets around stars produce velocity amplitudes of metres per second, not kilometres per second. If the orbit is face-on, $i = 0$, the stars move only across the sky, $K_1 = 0$ and the binary is invisible spectroscopically, as the formula says. Dimensionally, $PK^3/G$ has units of $\mathrm{s\,(m/s)^3/(m^3\,kg^{-1}\,s^{-2})} = \mathrm{kg}$.

## Common misconceptions

The semi-amplitude $K$ is not the orbital speed. It is the line-of-sight part, reduced by $\sin i$, and in an eccentric orbit it is not the mean speed either. The more massive star has the smaller amplitude, not the larger, because it sits closer to the centre of mass. The mass function is not the companion's mass: it is a lower bound, often far below the true value, and only a statistical distribution of inclinations or an independent measurement of $i$ turns it into a mass. A single-lined binary is not one with a dark companion; the companion may simply be a faint ordinary star. Finally, a systemic velocity different from zero has nothing to do with the orbit; it is the motion of the whole pair relative to the Sun.

## Where this leads

The method rests on the precise Doppler measurements described in [measuring radial velocities](../../observational-astronomy/photometry-astrometry-and-spectroscopy/measuring-radial-velocities.md) and on the two-body orbit of [binary and multiple star systems](binary-and-multiple-star-systems.md). Combined with the radii of [eclipsing binaries](eclipsing-binaries.md) or the angular orbit of [visual binaries](visual-binaries.md), it yields individual masses and leads to the mass-luminosity relation. The same mass function, applied to X-ray binaries, measures compact objects, and applied to stars with planets, it becomes the radial-velocity method of exoplanet detection.
