---
id: extragalactic-astronomy/galaxy-types/elliptical-galaxies
title: Elliptical galaxies
summary: Shapes, stellar populations, kinematics and hot gas of elliptical galaxies, and the slow and fast rotator classes.
prerequisites: [extragalactic-astronomy/galaxy-types/surface-brightness-profiles]
tags: [extragalactic-astronomy, galaxies, stellar-kinematics, stellar-populations]
aliases: [galassie ellittiche, galassia ellittica]
references:
  - title: "Early-Type Galaxies: Elliptical and S0 Galaxies, or Fast and Slow Rotators"
    author: Michele Cappellari
    url: https://arxiv.org/abs/2503.02746
    license: CC-BY-4.0
    note: Checked the E classes, cores, intrinsic shapes, fast and slow rotator criteria, critical mass, one-third share of slow rotators, virial factor 5, dark matter fraction and formation paths.
  - title: "Astronomy 2e, Types of Galaxies"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59958/index.cnxml
    license: CC-BY-4.0
    note: Checked the old red stars, the scarcity of cold gas and dust, the luminosity, mass and size of giant ellipticals, and the mass of dwarfs.
  - title: "Astronomy 2e, The Formation and Evolution of Galaxies and Structure in the Universe"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59974/index.cnxml
    license: CC-BY-4.0
    note: Checked that most of the gas had become stars when the universe was about 3 billion years old.
  - title: "The mass-dependent interplay of active galactic nuclei and supernova feedback in shaping the L_X-T relation of early-type galaxies"
    author: Haojie Xia, Feng Yuan, Bocheng Zhu et al.
    url: https://arxiv.org/abs/2608.03186
    license: CC-BY-4.0
    note: Checked the temperature range of the hot gas, its cooling by bremsstrahlung and lines, stellar mass loss as a source, and the steep observed relation between X-ray luminosity and temperature.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

An elliptical galaxy looks like the simplest object in the sky: a smooth, reddish glow, brightest in the middle, with no arms and hardly any dust or young stars. Its outline is an ellipse and its light fades outwards without a clear edge. The simplicity is deceptive. An ellipse on the sky does not tell us the true shape of the galaxy, nor whether it is flattened because it spins, as a planet is, or because its stars move faster in some directions than in others. The answer needs spectra as well as images, and it divides ellipticals into two families with different histories.

## Shapes on the sky and in space

The [Hubble sequence](hubble-sequence.md) labels an elliptical by its apparent ellipticity $\varepsilon = 1-b/a$, where $a$ and $b$ are the semi-axes of its isophotes. The class is E followed by the first decimal of $\varepsilon$, so a galaxy with $\varepsilon\approx0.32$ is an E3. Classes run from E0, round, to about E7. Flatter smooth galaxies are classified as S0, with a visible disc.

The label describes a projection. Suppose that the galaxy is an oblate spheroid $x^2+y^2+z^2/q^2 = 1$, with true axis ratio $q<1$, and that our line of sight makes an angle $i$ with the $z$ axis. The half-width of this body along a unit vector $\vec n$ is $\sqrt{n_x^2+n_y^2+q^2n_z^2}$. The short axis of the image is the sky direction in the plane of $z$ and the line of sight, so it has $n_z = \sin i$ and a component $\cos i$ perpendicular to $z$. The long axis is perpendicular to both and has half-width 1. The apparent axis ratio $q' = 1-\varepsilon$ is therefore

$$
q'^2 = \cos^2 i+q^2\sin^2 i .
$$

Edge-on ($i = 90^\circ$) we see $q' = q$; face-on ($i = 0$) every oblate galaxy is round. An intrinsic E6 has $q = 0.4$ and looks rounder than $\varepsilon = 0.15$ if $\cos^2 i>(0.85^2-0.4^2)/(1-0.4^2) = 0.67$, that is, $i<35^\circ$. For random orientations $\cos i$ is uniformly distributed between 0 and 1, so this happens in $1-0.82 = 18$ percent of cases. An E0 may be a sphere or a flat system seen from above.

## Old stars and little cold gas

The light comes mainly from red giants of an old population. Cold gas and dust are scarce, though not always absent, and star formation is weak or nil. In giant ellipticals most of the gas seems to have become stars by the time the universe was about 3 billion years old. [Stellar population synthesis](stellar-population-synthesis.md) shows that massive ellipticals are not only old but also rich in heavy elements, unlike the old stars of the Milky Way's halo.

Their spectra also carry a clock. Core-collapse supernovae, whose progenitors live for millions of years, release the so-called $\alpha$ elements such as oxygen and magnesium. Type Ia supernovae supply much of the iron, but many explode only after a billion years or more. A high ratio of magnesium to iron therefore means that star formation ended before most of that iron arrived: it was intense and short. The ratio rises towards the most massive ellipticals.

Sizes and masses span an enormous range. Giants reach $10^{11}\,L_\odot$ and masses of about $10^{13}\,M_\odot$ including dark matter, with diameters of several hundred thousand light-years. At the other end, dwarf ellipticals go down to about $10^6\,M_\odot$; they differ from the giants in structure, and this page is about the larger systems. Within the half-light radius $R_\text e$ most of the mass is nevertheless in stars; dynamical models typically attribute roughly a tenth of it to dark matter. The light follows a Sersic profile with an index that grows with luminosity, and the brightest ellipticals have a central **core**, where the profile flattens. The usual explanation is a pair of supermassive black holes, left by a merger, that threw stars out of the centre.

## Rotation or anisotropy

Stars almost never collide, so an elliptical has no gas pressure to support it. The random velocities of its stars, measured by the velocity dispersion $\sigma$ from the Doppler broadening of absorption lines, play that role. Unlike gas pressure, they can differ with direction. How much rotation does a given flattening need?

Apply the virial theorem along each axis separately. In a steady state, twice the kinetic energy of the motions along an axis equals the size of the corresponding part $W$ of the gravitational energy. Take the $z$ axis as the symmetry and rotation axis, view the galaxy edge-on along $x$, and let $V$ be the root-mean-square streaming velocity along the line of sight. Then

$$
M\left(V^2+\sigma_x^2\right) = |W_{xx}|,\qquad M\sigma_z^2 = |W_{zz}| .
$$

Define the anisotropy $\delta = 1-\sigma_z^2/\sigma_x^2$ and divide the two equations:

$$
\left(\frac V{\sigma_x}\right)^2 = (1-\delta)\,\frac{|W_{xx}|}{|W_{zz}|}-1 .
$$

If the density is constant on similar spheroids, the ratio of energies depends only on the shape. It equals 1 for a sphere, about $1+0.8\,\varepsilon$ for a slight flattening, $1.20$ at $\varepsilon = 0.2$ and $1.53$ at $\varepsilon = 0.4$. A flattened body holds itself more strongly along its long axes, so extra motion is needed there. If the dispersion is isotropic ($\delta = 0$) the motion must be rotation, and an E4 needs $V/\sigma = \sqrt{0.53} = 0.73$.

![Left: the apparent ellipticity of three oblate galaxies with true classes E6, E4 and E2 falls to zero as the view turns from edge-on to face-on. Right: the curve gives the ratio of rotation to velocity dispersion with which an isotropic galaxy is flattened by rotation alone; galaxies in the shaded region rotate too slowly and must have unequal dispersions, as in the worked example.](../../../figures/extragalactic-astronomy/galaxy-types/elliptical-shape-and-rotation.svg)

Many luminous ellipticals fall far below the curve. Some show barely detectable rotation, at the level of $5\,\mathrm{km/s}$. Their shape is due to anisotropy.

## Fast and slow rotators

Integral-field spectrographs record a spectrum at every point of the image and so map $V$ and $\sigma$ over the galaxy. The rotation is summarised by

$$
\lambda_R = \frac{\langle R\,|V|\rangle}{\langle R\sqrt{V^2+\sigma^2}\rangle},
$$

where the brackets are averages weighted by light, usually inside $R_\text e$. It is a dimensionless stand-in for angular momentum per unit mass, near 0 for no ordered motion and near 1 for a cold disc. A common criterion calls a galaxy a **slow rotator** if $\lambda_R<0.08+\varepsilon/4$ and $\varepsilon<0.4$, and a **fast rotator** otherwise.

*Fast rotators* turn about their short axis with a regular, disc-like velocity field. They are close to axisymmetric and contain stellar discs. *Slow rotators* have irregular or negligible rotation, sometimes with a small core that spins separately. They are nearly round and weakly triaxial, meaning that their three axes all differ. They often have cores in their light profile, become common above a stellar mass of about $2\times10^{11}\,M_\odot$, and live mostly in the densest parts of groups and clusters.

Only about one third of the galaxies classified as elliptical from images are slow rotators. The rest are disc systems whose discs are hidden by inclination, relatives of the *lenticular galaxies*. The number of true classes is still debated, but the kinematic division is less affected by viewing angle than the visual one.

## Hot gas

Dying stars return gas, and more falls in from outside. It moves in the same potential as the stars, so it is heated to a temperature at which its atoms have a similar velocity spread. Equating the one-dimensional thermal velocity variance $kT/\mu m_\text p$ with $\sigma^2$ gives

$$
T\approx\frac{\mu m_\text p\sigma^2}{k},
$$

with $\mu\approx0.6$ the mean particle mass of ionised gas in units of the proton mass $m_\text p$. The result is millions of kelvin, and the gas shines in X-rays through [bremsstrahlung](../../astrophysics/radiative-processes/thermal-bremsstrahlung.md) and spectral lines. The X-ray luminosity rises steeply with temperature, since shallow potentials hold gas poorly. In massive systems such gas should cool and form stars faster than is observed; heating by the central black hole is the leading explanation of why it does not.

## Worked example: a massive E2

Take an illustrative galaxy with $\varepsilon = 0.2$, $\sigma = 250\,\mathrm{km/s}$, $V = 30\,\mathrm{km/s}$, $R_\text e = 8\,\mathrm{kpc} = 2.47\times10^{20}\,\mathrm{m}$ and $\lambda_R = 0.09$. Treat it as oblate and seen edge-on.

1. **Class.** The threshold is $0.08+0.2/4 = 0.13$. Since $0.09<0.13$, it is a slow rotator.
2. **Cause of the flattening.** An isotropic E2 would need $V = 250\sqrt{1.20-1} = 112\,\mathrm{km/s}$. The measured $V/\sigma = 0.12$ gives $1-\delta = (1+0.12^2)/1.20 = 0.845$. Thus $\sigma_z = \sqrt{0.845}\,\sigma_x = 0.92\,\sigma_x$: a difference of 8 percent between the axes does what rotation does not.
3. **Mass.** The calibrated virial estimate $M\approx5R_\text e\sigma^2/G$ gives $1.16\times10^{42}\,\mathrm{kg} = 5.8\times10^{11}\,M_\odot$, above the mass at which slow rotators become common.
4. **Gas.** $T\approx0.6\,(1.67\times10^{-27})(2.5\times10^5)^2/(1.38\times10^{-23}) = 4.5\times10^6\,\mathrm{K}$, or $kT = 0.39\,\mathrm{keV}$, in soft X-rays.

As a check, let $\varepsilon\to0$: the energy ratio tends to 1 and the required rotation vanishes, as it must for a sphere.

## Formation

Slow rotators seem to have formed most of their stars early, stopped, and then grown by [mergers](../interactions-and-mergers/galaxy-mergers.md) of galaxies with little gas. Such mergers add stars mainly to the outskirts and scramble the orbits. Fast rotators probably grew more gradually as gas-rich discs whose bulges became prominent before star formation ceased. Real histories are mixed, and the details are an active subject.

## Common misconceptions

- **"Ellipticals do not rotate."** Most do; the giants that hardly rotate gave the class its reputation.
- **"The E number measures the true flattening."** It is a lower limit for an oblate galaxy, because projection can only make it look rounder.
- **"Ellipticals are an early stage of spirals."** The name *early type* is historical. Their stars are older on average.
- **"They contain no gas."** They lack much *cold* gas; the massive ones hold hot gas that is invisible in optical images.

## Connections

The page builds on [surface brightness profiles](surface-brightness-profiles.md) and on the collisionless orbits of [galactic dynamics](../../astrophysics/galaxies/galactic-dynamics.md). The virial estimate leads to the *fundamental plane*, the colours to [the red sequence](red-sequence-and-blue-cloud.md), and the central dispersion to [the black hole relations](../supermassive-black-holes-and-active-galaxies/m-sigma-relation.md).
