---
id: extragalactic-astronomy/groups-and-clusters/galaxy-cluster-masses
title: Measuring galaxy cluster masses
summary: Velocity dispersions, X-ray hydrostatic masses and gravitational lensing as three ways to weigh a galaxy cluster, why their answers differ, and what the Bullet Cluster shows.
prerequisites: [extragalactic-astronomy/groups-and-clusters/intracluster-medium, cosmology/large-scale-structure/gravitational-lensing]
tags: [extragalactic-astronomy, galaxy-clusters, dark-matter, gravitational-lensing, hydrostatic-equilibrium]
aliases: [massa degli ammassi di galassie, massa idrostatica, massa viriale di un ammasso]
references:
  - title: "Joint JWST-DECam Lensing Reveals That the Bullet Cluster Is a Minor Merger"
    author: Cho, Jee, Joo et al.
    url: https://arxiv.org/abs/2512.03150
    license: CC0-1.0
    note: Checked the Bullet Cluster's redshift, lensing masses and mass ratio, the older velocity-based masses, and the effect of fixing the concentration.
  - title: "A High-Caliber View of the Bullet Cluster Through JWST Strong and Weak Lensing Analyses"
    author: Cha, Cho, Joo et al.
    url: https://arxiv.org/abs/2503.21870
    license: CC-BY-4.0
    note: Checked the offsets of 150, 200 and 400 kpc between gas and mass, and the projected masses within 250 kpc.
  - title: "Hydrostatic mass bias for galaxy groups and clusters in the FLAMINGO simulations"
    author: Braspenning, Schaye, Schaller et al.
    url: https://arxiv.org/abs/2409.07849
    license: CC-BY-4.0
    note: Checked the hydrostatic formula, the simulated bias, the five X-ray to lensing ratios, instrument differences and lensing orientation errors.
  - title: "Caustic and hydrostatic mass bias: Implications for modified gravity"
    author: Butt, Haridasu, Boumechta et al.
    url: https://arxiv.org/abs/2401.04698
    license: CC-BY-4.0
    note: Checked how the caustic method works, its filling factor, and the masses of Abell 2029.
  - title: "Velocity dispersion vs cluster mass: a new scaling law with The Three Hundred clusters"
    author: Ferragamo, De Petris, Yepes et al.
    url: https://arxiv.org/abs/2111.01724
    license: CC-BY-4.0
    note: Checked the simulated relation between velocity dispersion and mass (normalisation 1172.7 km/s, slope 0.357).
  - title: "Feedback from Active Galactic Nuclei in Galaxy Groups"
    author: Eckert, Gaspari, Gastaldello, Le Brun, O'Sullivan
    url: https://arxiv.org/abs/2106.13259
    license: CC-BY-4.0
    note: Checked the hot gas fraction of massive clusters (equation 11) and their stellar fraction of 1 to 1.5 percent.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Nobody can put a cluster of galaxies on a scale, but its gravity leaves three separate traces. It sets the speed at which the galaxies swarm about, it holds a hot atmosphere in place, and it bends the light of whatever lies behind. Each trace gives a mass. The three methods look at different things and rest on different assumptions, so they fail in different ways. Where they agree, the mass deserves more trust. Where they disagree, the disagreement says something about the cluster.

## Which mass?

A cluster has no edge, so a mass means nothing without a radius. The usual convention is $M_{200}$, the mass inside the radius $r_{200}$ within which the mean density is 200 times the critical density $\rho_\text{c} = 3H^2/8\pi G$. Here $H$ is the expansion rate at the cluster's redshift and $G$ the gravitational constant. Therefore

$$
M_{200} = \frac{4\pi}{3}r_{200}^3\,\frac{200\times3H^2}{8\pi G} = \frac{100\,H^2r_{200}^3}{G} .
$$

X-ray astronomers often quote $M_{500}$ instead, defined in the same way at 500 times the critical density. It refers to a smaller, brighter region, and is a smaller number for the same cluster. Before two published masses are compared, their radii must be made to match.

## Weighing with galaxy velocities

The redshifts of member galaxies give their velocities along the line of sight, and the spread of these is the velocity dispersion $\sigma$. Treat the galaxies as a gas of number density $n$ whose random motion acts as a pressure $n\sigma^2$ per unit galaxy mass. In a steady state with motions equal in all directions, this pressure balances gravity:

$$
\frac{\dd(n\sigma^2)}{\dd r} = -n\,\frac{GM(<r)}{r^2} .
$$

This is a [Jeans equation](../../astrophysics/galaxies/galactic-dynamics.md). If $\sigma$ is constant and $n\propto r^{-2}$, the left side is $-2n\sigma^2/r$, and

$$
M(<r) = \frac{2\sigma^2r}{G} .
$$

Setting this equal to $100H^2r_{200}^3/G$ gives $r_{200} = \sigma/(\sqrt{50}\,H)$, and so

$$
M_{200} = \frac{2\sigma^3}{\sqrt{50}\,GH} .
$$

Mass grows as the cube of the dispersion. For $\sigma = 1000\unit{km/s}$ and $H = 70\unit{km\,s^{-1}\,Mpc^{-1}}$ the formula gives $r_{200} = 2.0\unit{Mpc}$ and $M_{200} = 9.4\times10^{14}\,M_\odot$. This crude model can be tested. A relation fitted to simulated clusters in 2021 has $\sigma\propto(HM_{200})^{0.357}$, close to the power $1/3$ derived here, and assigns $9.1\times10^{14}\,M_\odot$ to the same dispersion.

The cube also amplifies errors. With $N$ galaxies the dispersion has a relative error of about $1/\sqrt{2N}$: 10% for 50 galaxies, hence about 30% in mass. Foreground galaxies mistaken for members, orbits that are more radial than circular, and a cluster that is still forming add systematic errors.

A variant, the **caustic method**, uses the fastest galaxies at each distance from the centre. Their speeds trace the escape velocity, so equilibrium is not required, and the method reaches beyond $r_{200}$. The price is a factor linking escape speed to mass, usually taken as constant. For the cluster Abell 2029, setting it to $0.50$ or $0.65$ changes the mass from $7.9$ to $10.3\times10^{14}\,M_\odot$.

## Weighing with hot gas

The [intracluster medium](intracluster-medium.md) is held up by its pressure $P = \rho kT/\mu m_\text{p}$, where $\rho$ is the gas density, $T$ the temperature, $k$ Boltzmann's constant, $m_\text{p}$ the proton mass and $\mu\approx0.59$ the mean particle mass in units of $m_\text{p}$. Hydrostatic equilibrium, $\dd P/\dd r = -\rho\,GM/r^2$, can be solved for the mass. Dividing by $P$ and using $\dd P/P = \dd\ln\rho+\dd\ln T$,

$$
M(<r) = -\frac{kT\,r}{G\mu m_\text{p}}\left(\frac{\dd\ln\rho}{\dd\ln r}+\frac{\dd\ln T}{\dd\ln r}\right).
$$

The X-ray brightness gives the density profile, and the spectrum gives the temperature. The amount of gas does not matter, only how fast its density falls. The mass is, however, directly proportional to the temperature, and different X-ray telescopes can disagree on that by up to 30% in hot clusters.

Gas that is stirred by infalling matter is also supported by its motion, which the formula leaves out. If a fraction $\alpha$ of the total pressure is not thermal, and the same at all radii, the thermal gradient balances only $1-\alpha$ of the gravity, and the result is low by that factor. In the FLAMINGO simulations the typical shortfall in $M_{500}$ is 10% for groups, rising to 20% for massive clusters. It is called the **hydrostatic mass bias**.

## Weighing with light

[Gravitational lensing](../../cosmology/large-scale-structure/gravitational-lensing.md) asks nothing about equilibrium. In the core, arcs and multiple images fix the mass inside them. Farther out, the average tangential shear $\gamma_t$ of background galaxies at projected radius $R$ measures

$$
\gamma_t\,\Sigma_\text{cr} = \bar\Sigma(<R)-\Sigma(R),
$$

the mean surface density inside $R$ minus that at $R$, with $\Sigma_\text{cr}$ the critical surface density. For the model used above, with $\rho_\text{tot} = \sigma^2/(2\pi Gr^2)$, the surface density is $\Sigma = \sigma^2/(2GR)$ and its mean inside $R$ is twice that. So $\gamma_t\Sigma_\text{cr} = \sigma^2/(2GR)$, and the mass in a sphere of radius $R$ is

$$
M(<R) = \frac{2\sigma^2R}{G} = 4R^2\,\gamma_t\,\Sigma_\text{cr} .
$$

Lensing really sees a cylinder. In this model the mass projected inside $R$ is $\pi\sigma^2R/G$, larger than the sphere's by $\pi/2$. Turning one into the other needs a model of the shape. A cluster elongated towards us looks too heavy, and one lying across the sky too light: one study cited by the FLAMINGO team finds errors of about 25% either way.

## One cluster, three scales

Take an invented cluster at redshift $0.3$ and weigh the inner sphere of radius $1\unit{Mpc} = 3.09\times10^{22}\unit m$ with each method.

**Galaxies.** With $\sigma = 1000\unit{km/s}$,

$$
M = \frac{2\,(10^6)^2\times3.09\times10^{22}}{6.67\times10^{-11}} = 9.3\times10^{44}\unit{kg} = 4.7\times10^{14}\,M_\odot .
$$

**Gas.** At $1\unit{Mpc}$ let $kT = 4.0\unit{keV} = 6.4\times10^{-16}\unit J$, with logarithmic slopes $-2.2$ for density and $-0.4$ for temperature. Then

$$
M = \frac{6.4\times10^{-16}\times3.09\times10^{22}\times2.6}{6.67\times10^{-11}\times0.59\times1.67\times10^{-27}} = 7.8\times10^{44}\unit{kg} = 3.9\times10^{14}\,M_\odot .
$$

**Light.** For sources at redshift 2, $\Sigma_\text{cr} = 4.9\unit{kg/m^2}$. A shear of $0.049$ gives $4\,(3.09\times10^{22})^2\times0.049\times4.9 = 9.2\times10^{44}\unit{kg}$, or $4.6\times10^{14}\,M_\odot$.

Two results agree to within the rounding and the gas is about 16% low. If gas motions explain that, their pressure is 16% of the total. Since pressure is $\rho$ times the mean square speed in one direction, that speed is $\sqrt{(0.16/0.84)\,kT/\mu m_\text{p}}\approx350\unit{km/s}$, well below the sound speed.

## What real comparisons show

![Published masses with error bars. (a) Total mass of the Bullet Cluster from galaxy velocities (circles) and from lensing (square). (b) Ratio of the hydrostatic mass to the weak-lensing mass in five samples of clusters, labelled by first author and year. All five lie below the dashed line of equality, by 5 to 28 per cent.](../../../figures/extragalactic-astronomy/groups-and-clusters/cluster-mass-methods-compared.svg)

In panel (b), X-ray masses come out lower than lensing masses, as expected from the bias, but the samples do not agree on how much. The question matters beyond clusters, because the number of clusters above a given mass is a sensitive measure of how much structure the universe has formed.

Whichever method is used, the mass far exceeds what is seen. In a massive cluster hot gas supplies some 11 to 14% of $M_{500}$ and the stars of galaxies only one or two per cent. The rest is dark.

## The Bullet Cluster

In 1E 0657-56, at redshift $0.296$, a smaller cluster has passed through a larger one. Equilibrium is out of the question there, and lensing becomes the natural tool. An analysis from 2025 finds $15.1\times10^{14}\,M_\odot$ for the main cluster and $1.5\times10^{14}\,M_\odot$ for the smaller one, a ratio of about ten to one. An older study based on velocity dispersions had obtained 103 to one. Lensing has its own model dependence: when the same team forced the haloes to have the central concentration typical of undisturbed ones, the ratio dropped to two to one.

The more famous result is about *where* the mass lies.

![Schematic of the Bullet Cluster after the collision. Crosses mark peaks of the mass found by lensing, dashed outlines the dark haloes, small dark ovals the galaxies, and shaded areas the X-ray gas. The gas lags behind the mass by the measured distances shown. The separation of the two halves, the sizes and the alignment are only indicative.](../../../figures/extragalactic-astronomy/groups-and-clusters/bullet-cluster-gas-and-mass.svg)

The gas clouds ran into each other and were slowed. The galaxies, tiny compared with the gaps between them, passed through. If the gas, which in massive clusters outweighs the stars several times over, were most of the mass, the lensing peaks would lie on it. They lie on the galaxies, 150 to 400 kpc from the gas. Most of the mass is therefore neither gas nor stars, and it crossed the collision almost without friction.

## Common misconceptions

- **"Lensing gives the true mass."** It needs no equilibrium, but it does need source redshifts, a correction for projection and a mass profile.
- **"The Bullet Cluster has no gas where the dark matter is."** The peaks are displaced. Gas and dark matter still overlap over a large region.
- **"X-ray masses measure the gas."** The hydrostatic equation gives the *total* mass that confines the gas. The gas mass is a separate measurement, from the brightness.
- **"Agreement proves equilibrium."** Errors of opposite sign can cancel in a single cluster. Samples are needed.

## Connections

The page applies the lens equation and the hydrostatic atmosphere of its prerequisites to one object. The [Sunyaev-Zeldovich effect](sunyaev-zeldovich-effect.md) adds a fourth signal, proportional to the pressure of the gas along the line of sight, which is calibrated with the masses described here. The part played by clusters in the case for unseen matter is told in [evidence for dark matter](../../cosmology/dark-matter-and-dark-energy/dark-matter-evidence.md).
