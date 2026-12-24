---
id: cosmology/dark-matter-and-dark-energy/dark-matter-evidence
title: "Evidence for dark matter"
summary: "Observations from rotation curves, lensing, clusters and the CMB indicating non-luminous matter."
prerequisites: []
tags: [cosmology, dark-matter, rotation-curves, galaxy-clusters, gravitational-lensing]
aliases: [evidenze della materia oscura, prove dell'esistenza della materia oscura, massa mancante]
status: ai-draft
generated_by: claude-fable-5-2
reviews: []
references:
  - title: "Dark matter"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Dark_matter"
    license: "CC-BY-SA-4.0"
    note: "Zwicky 1933, Bullet Cluster argument, growth of structure, microlensing limits on compact objects, modified gravity and its difficulties with the CMB."
  - title: "Galaxy rotation curve"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Galaxy_rotation_curve"
    license: "CC-BY-SA-4.0"
    note: "Expected inverse square root decline, Rubin and Ford's results (1975 report, 21 Sc galaxies in 1980), neutral hydrogen curves, MOND proposed in 1983."
  - title: "Coma Cluster"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Coma_Cluster"
    license: "CC-BY-SA-4.0"
    note: "Velocity dispersion, binding mass, gas temperature, Zwicky's factor of 400, about 90% dark matter."
  - title: "Bullet Cluster"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Bullet_Cluster"
    license: "CC-BY-SA-4.0"
    note: "Redshift 0.296, the 2006 lensing study by Clowe et al., 8 sigma offset between mass peaks and X-ray gas."
  - title: "Lambda-CDM model"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Lambda-CDM_model"
    license: "CC-BY-SA-4.0"
    note: "Planck 2018 table: baryon density, cold dark matter density, total matter density, Hubble constant."
  - title: "Cosmic microwave background"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Cosmic_microwave_background"
    license: "CC-BY-SA-4.0"
    note: "Redshift of about 1100 at recombination, size of the anisotropies, what the first three acoustic peaks measure."
  - title: "Gravitational lens"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Gravitational_lens"
    license: "CC-BY-SA-4.0"
    note: "Factor of two between the relativistic and Newtonian deflection, strong and weak lensing, mass maps from weak lensing."
  - title: "Milky Way"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Milky_Way"
    license: "CC-BY-SA-4.0"
    note: "Rotation speed, stellar mass, total mass estimates and local dark matter density of the Milky Way."
---

There are two ways to measure how much matter an astronomical system contains. One is to add up what shines: stars, glowing gas, dust. The other is to weigh the system through gravity, from the speeds of the bodies that orbit in it or from the bending of light that passes it. In nearly every system where both can be done on scales of galaxies and larger, the second answer is several times the first. The matter that makes up the difference neither emits nor absorbs light at any wavelength and is called **dark matter**. This page goes through the independent observations that lead to it, shows the reasoning with numbers, and ends with what those observations require of whatever dark matter is.

Units: $1\unit{kpc} = 3.086\times10^{19}\unit{m}$, $1\unit{Mpc} = 10^3\unit{kpc}$, solar mass $M_\odot = 1.989\times10^{30}\unit{kg}$, $G = 6.674\times10^{-11}\unit{m^3\,kg^{-1}\,s^{-2}}$.

## Rotation curves of spiral galaxies

In a spiral galaxy, stars and gas move on nearly [circular orbits](../../mechanics/gravitation-and-central-forces/circular-orbits.md). For a circular orbit of radius $R$ and speed $V$, gravity supplies the centripetal acceleration. If the mass is distributed roughly spherically, the [shell theorem](../../mechanics/gravitation-and-central-forces/shell-theorem.md) says only the mass $M(<R)$ inside the orbit matters:

$$
\frac{V^2}{R} = \frac{G M(<R)}{R^2} \quad\Longrightarrow\quad V(R) = \sqrt{\frac{G M(<R)}{R}}, \qquad M(<R) = \frac{V^2 R}{G}.
$$

The function $V(R)$ is the **rotation curve**. It is measured from the [Doppler shift](../../mechanics/mechanical-waves/doppler-effect.md) of spectral lines, for stars in the bright disk and, much further out, for neutral hydrogen gas through its radio line.

**Prediction.** The light of a spiral galaxy is concentrated towards its centre and fades quickly outwards. Beyond the radius that contains most of the light, $M(<R)$ should be nearly constant, and the speed should fall as $V \propto R^{-1/2}$, as for the planets around the Sun.

**Observation.** It does not. In the 1970s Vera Rubin and Kent Ford, with optical spectra, and radio astronomers mapping hydrogen found that rotation curves stay flat as far out as they can be followed, well beyond the visible disk. A flat curve, $V = \text{const}$, means

$$
M(<R) = \frac{V^2}{G}\,R \;\propto\; R ,
$$

the enclosed mass keeps growing where there is almost no light. Differentiating, $\dd M = 4\pi r^2 \rho\,\dd r = (V^2/G)\,\dd r$, so the density of this extended **halo** falls as $\rho(r) = V^2/(4\pi G r^2)$.

![Rotation curve of a galaxy like the Milky Way (illustrative model). Left: the speed predicted from the visible matter alone (dashed), the observed flat curve (solid) and the contribution a dark halo must supply (dotted). Right: the enclosed mass, which saturates for visible matter but grows in proportion to radius when computed from the observed speed.](../../../figures/cosmology/dark-matter-and-dark-energy/rotation-curve-mass-discrepancy.svg)

The figure shows the argument for a model with $6\times10^{10}\,M_\odot$ of visible matter and an observed speed of $220\unit{km/s}$. The dashed and solid curves separate beyond a few kiloparsecs, and the gap widens with radius.

**Worked example: the Milky Way.** The Sun orbits at $R_0 = 8.2\unit{kpc}$ with $V \approx 220\unit{km/s}$:

$$
M(<R_0) = \frac{(2.2\times10^{5}\unit{m/s})^2 \times 2.53\times10^{20}\unit{m}}{6.674\times10^{-11}\unit{m^3\,kg^{-1}\,s^{-2}}} = 1.8\times10^{41}\unit{kg} \approx 9\times10^{10}\,M_\odot .
$$

The stars of the whole Galaxy add up to only $5$ to $6\times10^{10}\,M_\odot$. If the speed stays near $220\unit{km/s}$ out to $40\unit{kpc}$, the same formula gives $4.5\times10^{11}\,M_\odot$, seven to nine times the stellar mass; estimates of the total out to $200\unit{kpc}$ are around $10^{12}\,M_\odot$. **Check of the density law:** $\rho = V^2/(4\pi G R_0^2) = 9\times10^{-22}\unit{kg/m^3}$, or $0.013\,M_\odot\unit{pc^{-3}}$. This is the total density a spherical model needs at the Sun's distance; the dark matter density estimated there is about $0.009\,M_\odot\unit{pc^{-3}}$, the same order. **Dimensions:** $[V^2R/G] = [L]^3[T]^{-2}/([L]^3[M]^{-1}[T]^{-2}) = [M]$.

## Clusters of galaxies

The first evidence came from clusters. In 1933 Fritz Zwicky noticed that the galaxies of the Coma Cluster move so fast relative to one another, around $1000\unit{km/s}$, that the cluster would fly apart unless it held far more mass than its galaxies show; he estimated a density at least $400$ times that of the luminous matter. His number was too high, mainly because the distance scale of the time was wrong, but the discrepancy survived.

**The method.** For a system of bodies bound by gravity and in a steady state, the *virial theorem* relates the time-averaged kinetic energy $K$ and gravitational potential energy $U$: $2K + U = 0$. Let $\sigma$ be the spread (standard deviation) of the galaxies' velocities along the line of sight, which is what Doppler shifts give. If the motions are isotropic, the mean square speed is $3\sigma^2$ and $K = \tfrac32 M\sigma^2$. For a uniform sphere of mass $M$ and radius $R$, $U = -\tfrac35 GM^2/R$. Then

$$
3M\sigma^2 = \frac{3}{5}\frac{GM^2}{R} \quad\Longrightarrow\quad M = \frac{5\sigma^2 R}{G}.
$$

**Worked example.** With $\sigma = 1000\unit{km/s}$ and, as a round figure for the size of a rich cluster, $R = 1\unit{Mpc} = 3.086\times10^{22}\unit{m}$,

$$
M = \frac{5 \times (10^{6}\unit{m/s})^2 \times 3.086\times10^{22}\unit{m}}{6.674\times10^{-11}\unit{m^3\,kg^{-1}\,s^{-2}}} = 2.3\times10^{45}\unit{kg} \approx 1\times10^{15}\,M_\odot ,
$$

the same order as the $7\times10^{14}\,M_\odot$ quoted for Coma from detailed analyses. A cluster holds about a thousand galaxies, each with the stellar mass of the Milky Way ($6\times10^{10}\,M_\odot$) or less, so its stars account for less than a tenth of this.

**An independent check: hot gas.** Clusters are filled with gas so hot that it shines in X-rays. Gas particles and galaxies move in the same gravitational well, so their random speeds should be similar: $kT \approx \mu m_p \sigma^2$, where $m_p$ is the proton mass and $\mu \approx 0.6$ the mean mass per particle of ionised gas in units of $m_p$. For $\sigma = 1000\unit{km/s}$ this gives $kT \approx 6\unit{keV}$; the measured temperature of the Coma gas is $8$ to $9\unit{keV}$. Two different tracers thus agree on the depth of the well. The gas itself outweighs the stars and is most of the ordinary matter in a cluster, yet about $90\%$ of the mass of Coma remains unaccounted for.

## Gravitational lensing

Mass bends light. General relativity predicts that a light ray passing a mass $M$ at closest distance $b$ is deflected by the angle

$$
\alpha = \frac{4GM}{c^2 b},
$$

twice the value of a Newtonian calculation; for a ray grazing the Sun this is $1.75''$, confirmed since 1919. The formula uses neither orbits nor any assumption of equilibrium, so it weighs a system in a way independent of the two methods above. A cluster with $M = 7\times10^{14}\,M_\odot$ deflects a ray passing at $b = 1\unit{Mpc}$ by $\alpha = 1.3\times10^{-4}\unit{rad} \approx 28''$, enough to stretch background galaxies into arcs (**strong lensing**) or to distort their shapes slightly but coherently over the whole field (**weak lensing**). Lensing masses of clusters agree with those from galaxy motions and from X-ray gas.

**The Bullet Cluster.** Lensing also shows *where* the mass is. In the system 1E 0657-56, at redshift $0.296$, two clusters have passed through each other. The hot gas of each, which is most of the ordinary matter, was slowed by the collision and sits in the middle. The galaxies, which rarely hit one another, passed through. A weak-lensing map published in 2006 places the two mass peaks with the galaxies, displaced from the gas at a significance of $8\sigma$. Most of the mass therefore behaves like the galaxies, as a collisionless component, and is not the gas. This is hard to obtain by changing the law of gravity while keeping only visible matter, since the strongest gravity would then be expected where most of the visible mass is.

## The cosmic microwave background and the growth of structure

The cosmic microwave background (CMB) is light released when the universe had cooled to about $3000\unit{K}$, at redshift $z \approx 1100$, and atoms formed. Its temperature varies across the sky by about one part in $10^5$. Before that moment ordinary matter was ionised and tightly coupled to the light, and the mixture oscillated as sound waves: gravity compressed it and radiation pressure pushed back. Dark matter feels gravity but not radiation pressure, so it did not take part in the oscillation and only deepened the wells. The two kinds of matter therefore leave different marks on the pattern of hot and cold spots. The relative heights of the odd and even peaks in its spectrum fix the density of ordinary (baryonic) matter, and the third peak is sensitive to the dark matter density. The Planck satellite finds, in units where $h = H_0/(100\unit{km\,s^{-1}\,Mpc^{-1}}) = 0.674$,

$$
\Omega_b h^2 = 0.0224 \pm 0.0001, \qquad \Omega_c h^2 = 0.120 \pm 0.001, \qquad \Omega_m h^2 = 0.1428 \pm 0.0011,
$$

for baryons, cold dark matter and all matter, each as a fraction $\Omega$ of the critical density. So $\Omega_b \approx 0.049$ and $\Omega_c \approx 0.264$: dark matter is $0.120/0.1428 = 84\%$ of all matter, about $5.4$ times the ordinary matter.

**Growth of structure.** Small density contrasts in matter grow in proportion to the scale factor of the universe, which has increased by a factor of about $1100$ since the CMB was released. Had there been only ordinary matter, with contrasts of $10^{-5}$ at that time, they would have reached at most about $10^{-5}\times1100 \approx 10^{-2}$ today, far short of the galaxies and clusters we see. Dark matter, free of radiation pressure, started clumping earlier and provided wells already deep for the ordinary matter to fall into.

## What the evidence requires

Taken together, the observations specify the missing component quite tightly:

- **Dark**: no detectable emission or absorption, hence no electric charge to speak of.
- **Not ordinary matter**: the CMB counts baryons separately, whatever form they are in. Faint stars, planets or black holes made from ordinary matter are also limited directly: searches for their lensing of background stars exclude compact objects between about half an Earth mass and $30\,M_\odot$ as the bulk of the halo.
- **Collisionless**, or nearly so: it passed through the Bullet Cluster collision and forms extended halos instead of settling into disks.
- **Cold**: slow-moving early on, so that small structures could form first. Fast-moving light particles such as the known neutrinos would erase them.
- **Stable** over the age of the universe, since it is seen both in the CMB and today.

No particle of the Standard Model has all these properties. What could have them is the subject of *dark matter candidates* and, on the particle side, of *dark matter*.

## Common mistakes and limits

- **"Dark matter is just matter that is hard to see."** Dim ordinary matter is counted in $\Omega_b$. The gap between $\Omega_b$ and $\Omega_m$ is the evidence for something non-baryonic.
- **"Rotation curves are the proof."** They are the most intuitive piece, but taken alone they could be explained by modifying gravity at low accelerations, as proposed in 1983 (MOND). The case rests on agreement between unrelated methods: dynamics, hot gas, lensing, the CMB and structure growth. Modified gravity without dark matter has not reproduced the clusters and the CMB spectrum.
- **Confusing dark matter with dark energy.** Dark matter clumps and attracts; dark energy is smooth and drives the *accelerating expansion*.
- **Applying $M = V^2R/G$ blindly.** It assumes circular orbits and near-spherical symmetry; a flat disk changes the coefficient by some tens of per cent, not by the factor of five to ten at stake.
- **Limits.** All the evidence is gravitational. It fixes how much dark matter there is and how it is distributed, but says almost nothing about its mass per particle or its non-gravitational interactions.

## Connections

The dynamical arguments use [universal gravitation](../../mechanics/gravitation-and-central-forces/universal-gravitation.md) and [circular orbits](../../mechanics/gravitation-and-central-forces/circular-orbits.md); the rotation of our own Galaxy is described in *the Milky Way*. The uniform background on which the CMB argument rests is set up in the [cosmological principle](../homogeneous-universe/cosmological-principle.md), and the growth of density contrasts is treated in *cosmological perturbations*. *Dark matter candidates* builds on the list of required properties given here.
