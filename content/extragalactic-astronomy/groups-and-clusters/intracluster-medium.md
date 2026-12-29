---
id: extragalactic-astronomy/groups-and-clusters/intracluster-medium
title: The intracluster medium
summary: "The hot, thin gas that fills galaxy clusters and shines in X-rays: how its temperature, density and metal content are measured, how hydrostatic equilibrium turns them into a mass, and how it dominates the baryon budget."
prerequisites: [extragalactic-astronomy/groups-and-clusters/galaxy-clusters, astrophysics/radiative-processes/thermal-bremsstrahlung]
tags: [extragalactic-astronomy, galaxy-clusters, x-ray-astronomy, hydrostatic-equilibrium, baryons]
aliases: [mezzo intracluster, gas intracluster]
references:
  - title: "Scaling Properties of Galaxy Groups"
    author: Lovisari, Ettori, Gaspari, Giles
    url: https://arxiv.org/abs/2106.13256
    license: CC-BY-4.0
    note: Checked shock heating, hydrostatic equilibrium, emissivity as density squared times a cooling function, the 3 keV limit for bremsstrahlung, and the mean molecular weight of about 0.6.
  - title: "Feedback from Active Galactic Nuclei in Galaxy Groups"
    author: Eckert, Gaspari, Gastaldello, Le Brun, O'Sullivan
    url: https://arxiv.org/abs/2106.13259
    license: CC-BY-4.0
    note: Checked the fit of hot gas fraction against mass (equation 11), the stellar fraction of 1 to 1.5 percent in massive clusters and the baryon deficit of groups.
  - title: "The metal content of the hot atmospheres of galaxy groups"
    author: Gastaldello, Simionescu, Mernier et al.
    url: https://arxiv.org/abs/2106.13258
    license: CC-BY-4.0
    note: Checked the iron line at 6.7 keV, the abundance of about 0.3 solar in cluster outskirts, richer cool cores and the early-enrichment argument.
  - title: "Intracluster medium"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Intracluster_medium
    license: CC-BY-SA-4.0
    note: Checked the temperature range of 10 to 100 million kelvin and the central rise of density and metallicity. Its mean free path was not used.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Look at a rich [cluster of galaxies](galaxy-clusters.md) in visible light and you see galaxies with darkness between them. Look in X-rays and the picture inverts: the galaxies almost vanish, and one smooth glow fills the whole cluster. The glow comes from the **intracluster medium** (ICM), a plasma of electrons and nuclei at $10^7$ to $10^8\unit K$ that belongs to the cluster as a whole and not to any galaxy. It is extremely thin, typically a few thousand particles per cubic metre and up to about a hundred thousand in the densest centres, but it fills so much space that in a massive cluster it outweighs all the stars several times over. Because it sits in the cluster's gravitational well like an atmosphere, it can also be used to weigh the cluster, dark matter included.

## Why the gas is so hot

The gas was not heated by stars. It fell in together with the dark matter as the cluster assembled, and falling matter gains speed. Dark matter particles pass through one another and keep that energy as orbital motion. Gas streams collide, and shock waves turn the ordered motion into heat.

Gas and galaxies therefore move in the same well with similar random speeds. If one component of a galaxy's velocity has dispersion $\sigma$, the gas temperature satisfies roughly

$$
k_BT\approx\mu m_p\sigma^2 ,
$$

where $m_p$ is the proton mass and $\mu\approx0.6$ is the mean mass per particle in units of $m_p$. It is below 1 because the free electrons count as particles but add almost no mass. For $k_BT = 7\unit{keV}$, or $8.1\times10^7\unit K$, this gives $\sigma\approx1060\unit{km/s}$, typical of a rich cluster. The temperature measures the depth of the well, and more massive clusters are hotter.

A gas so thin might seem unable to behave as a fluid. The standard kinetic result for Coulomb collisions gives a mean free path $\lambda\approx0.73\,(k_BT/\kappa)^2/(n_e\ln\Lambda)$, with $\kappa = e^2/4\pi\varepsilon_0 = 2.31\times10^{-28}\unit{J\,m}$ and $\ln\Lambda\approx38$. At $7\unit{keV}$ and $n_e = 4\times10^3\unit{m^{-3}}$ it is about $4\unit{kpc}$: long, but small beside a cluster of over a megaparsec. In the thinner outskirts the margin is narrower.

## What the X-rays reveal

Above about $3\unit{keV}$ most of the radiation is [thermal bremsstrahlung](../../astrophysics/radiative-processes/thermal-bremsstrahlung.md). The gas is transparent, so we receive the light of the whole depth. Three quantities follow.

**Temperature** comes from the shape of the spectrum. The continuum per unit energy varies as $n_e^2T^{-1/2}e^{-E/k_BT}$: nearly flat, then cut off at photon energies around $k_BT$, as panel (a) shows.

**Density** comes from the brightness, which goes as $n_e^2$. A useful description of the profile, called the *beta model*, is in its simplest form

$$
n_e(r) = \frac{n_0}{1+r^2/r_c^2},
$$

with $r_c$ the *core radius*. For constant temperature the brightness at projected distance $R$ is the integral of $n_e^2$ along the line of sight $\ell$. Put $r^2 = R^2+\ell^2$ and use $\int_{-\infty}^{\infty}\dd\ell/(a^2+\ell^2)^2 = \pi/2a^3$ with $a^2 = r_c^2+R^2$:

$$
S(R)\propto n_0^2r_c^4\int_{-\infty}^{\infty}\frac{\dd\ell}{(r_c^2+R^2+\ell^2)^2} = \frac{\pi n_0^2r_c}{2}\left(1+\frac{R^2}{r_c^2}\right)^{-3/2}.
$$

Fitting the observed image with this curve gives $r_c$ and $n_0$. Real clusters need more flexible formulas, but the method is the same.

**Metallicity** comes from spectral lines. The gas is mostly hydrogen and helium, fully ionized, but heavier nuclei keep some electrons and emit lines, among them the line of helium-like iron at $6.7\unit{keV}$. Its strength relative to the continuum gives the iron abundance. Outside the core clusters settle at about $0.3$ of the solar value, and many have more in the centre. Iron is made by stars, so a large mass of star-processed material has left the galaxies. That the outskirts of different clusters are so alike suggests that much of the enrichment took place early, before the gas fell in.

## Hydrostatic equilibrium weighs the cluster

A disturbance crosses the gas at the sound speed $c_s = \sqrt{5k_BT/3\mu m_p}$, which is $1360\unit{km/s}$ at $7\unit{keV}$. It covers $1.3\unit{Mpc}$ in $0.9$ billion years. A cluster left alone for several times that long settles until pressure balances gravity. For spherical symmetry,

$$
\frac{\dd P}{\dd r} = -\frac{GM(r)\rho}{r^2},\qquad P = \frac{\rho k_BT}{\mu m_p},
$$

where $\rho$ is the gas density but $M(r)$ is *all* the mass inside $r$. Differentiate $P$ and multiply by $r/P$, which leaves $\dd\ln P/\dd\ln r = -GM\mu m_p/(rk_BT)$. Since $\ln P = \ln\rho+\ln T+\text{constant}$,

$$
M(r) = -\frac{k_BT\,r}{G\mu m_p}\left(\frac{\dd\ln\rho}{\dd\ln r}+\frac{\dd\ln T}{\dd\ln r}\right).
$$

Only slopes and the temperature enter. The normalisation of the density cancels, because heavier gas needs more support but also supplies more pressure. **Dimensional check:** $k_BT\,r/(Gm_p)$ is $\mathrm{J\,m/(N\,m^2\,kg^{-2}\,kg)} = \mathrm{kg}$.

## Worked example: a model cluster

Take illustrative values for a rich cluster: $k_BT = 7\unit{keV} = 1.12\times10^{-15}\unit J$ everywhere, $n_0 = 4\times10^3\unit{m^{-3}}$, $r_c = 0.25\unit{Mpc} = 7.7\times10^{21}\unit m$, and $r = 1.3\unit{Mpc}$, so $x = r/r_c = 5.2$.

**Total mass.** The beta model has $\dd\ln\rho/\dd\ln r = -2x^2/(1+x^2) = -1.93$. Then

$$
M = \frac{1.12\times10^{-15}\times4.01\times10^{22}}{6.67\times10^{-11}\times0.6\times1.67\times10^{-27}}\times1.93 = 1.3\times10^{45}\unit{kg} = 6.5\times10^{14}\,M_\odot .
$$

The mean density inside $r$ is about 500 times the critical density of the universe (for a Hubble constant of $70\unit{km\,s^{-1}\,Mpc^{-1}}$), so this radius is close to the one called $R_{500}$.

**Gas mass.** Each electron comes with about $1.14\,m_p$ of gas, so $\rho_0 = 7.6\times10^{-24}\unit{kg/m^3}$. Integrating over shells,

$$
M_\text{gas} = 4\pi\rho_0r_c^3\left(x-\arctan x\right) = 4\pi\rho_0r_c^3\times3.82 = 8.5\times10^{13}\,M_\odot .
$$

The gas is $13\%$ of the total. Panel (b) shows both masses at all radii.

![(a) Bremsstrahlung continuum computed for equal densities and three temperatures, with a constant Gaunt factor: hotter gas is slightly fainter at low photon energy but its cut-off lies higher. (b) Total mass and gas mass inside radius r for the model cluster of the worked example. The gas share, written at three radii, rises outwards.](../../../figures/extragalactic-astronomy/groups-and-clusters/icm-spectrum-and-enclosed-mass.svg)

**Luminosity.** With the prerequisite's formula, a factor $1.14$ for helium and a Gaunt factor $1.2$, the central emissivity is $2.8\times10^{-29}\unit{W/m^3}$. Integrating $n_e^2$ over the model multiplies it by $\pi^2r_c^3$, which gives $1.3\times10^{38}\unit W$, over $10^{11}$ Suns in X-rays. Half of this light comes from within $0.57\unit{Mpc}$, a sphere that holds only $29\%$ of the gas found inside $1.3\unit{Mpc}$. X-ray images favour the centre.

## The baryon budget

Clusters are assembled from regions so large that they should hold a nearly fair sample of the matter in the universe. Baryons, meaning ordinary matter, make up about $16\%$ of all matter according to the [cosmological parameters](../../cosmology/homogeneous-universe/cosmological-parameters.md).

A compilation of measurements gives the hot gas share within $R_{500}$ as $f_\text{gas}\approx0.079\,(M_{500}/10^{14}M_\odot)^{0.22}$, with an uncertainty of about a third in the prefactor. For our cluster this is $0.12$, close to the model's $0.13$. Stars add only 1 to 1.5 percent in the most massive clusters. The sum lies a little below $16\%$; much of the remainder is found further out, since the gas is more extended than the dark matter. In groups of $10^{13}\,M_\odot$ the formula gives $0.05$. Their shallow wells could not hold on to all the gas, and heating by [active nuclei](../supermassive-black-holes-and-active-galaxies/agn-feedback.md) is the favoured reason.

The argument also runs backwards. If the baryon share of clusters is measured, and the mean density of baryons in the universe is known independently, dividing the density by the share yields the mean density of all matter.

## Where the method can fail

The mass formula assumes that only thermal pressure holds the gas up. Suppose the gas also has turbulent motions of $300\unit{km/s}$ along each axis, everywhere. They add a pressure $\rho\sigma_\text{t}^2$, which is $(300/1060)^2 = 8\%$ of the thermal one. The true mass is then $8\%$ higher than the thermal estimate. Mergers cause larger errors, because the gas has not settled at all. This is why hydrostatic masses are compared with lensing, as described in *measuring galaxy cluster masses*.

Clumps are a second trap. Since $\langle n_e^2\rangle\ge\langle n_e\rangle^2$, uneven gas shines more than smooth gas of the same mass, and its mass is overestimated.

## Common misconceptions

**"Something so hot must be cooking the galaxies."** Temperature is energy per particle. The model's central gas has a thermal pressure of only about $10^{-11}\unit{Pa}$. What the gas mainly does to a galaxy is press on it as it moves through, and this ram pressure can strip its own gas.

**"The hot gas is the missing mass."** It was missing from Zwicky's count in 1933 and it does outweigh the stars, but it supplies less than a fifth of what gravity requires.

**"The gas must be reheated constantly."** At the centre of our model the cooling time is about $1.5\times10^{10}$ years, longer than the age of the universe. Only denser cores are in trouble.

## Connections

Those dense centres are the subject of *cool cores and the cooling-flow problem*. The same electrons also scatter the microwave background, which gives the *Sunyaev-Zeldovich effect*, a measure of pressure that does not fade with distance as X-rays do. The motion of galaxies through the gas is treated in *environmental effects on galaxies*.
