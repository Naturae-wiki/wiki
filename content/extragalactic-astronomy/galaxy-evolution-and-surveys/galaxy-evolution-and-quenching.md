---
id: extragalactic-astronomy/galaxy-evolution-and-surveys/galaxy-evolution-and-quenching
title: Galaxy evolution and quenching
summary: How galaxies grow by gas accretion and mergers, why star formation stops in massive galaxies and in satellites, what downsizing means, and how the red sequence was built up.
prerequisites: [extragalactic-astronomy/galaxy-evolution-and-surveys/cosmic-star-formation-history, extragalactic-astronomy/galaxy-types/red-sequence-and-blue-cloud, extragalactic-astronomy/supermassive-black-holes-and-active-galaxies/agn-feedback]
tags: [extragalactic-astronomy, galaxy-evolution, quenching, star-formation]
aliases: [evoluzione delle galassie, spegnimento della formazione stellare, quenching delle galassie]
references:
  - title: "A Review of Galaxy Quenching, Part I: Defining the Problem and Observational Results"
    author: Asa F. L. Bluck
    url: https://arxiv.org/abs/2608.07221
    license: CC-BY-4.0
    note: Checked the definition of quenching, the baryon share in stars, the stellar-to-halo mass fit, mass and environment as separable routes, returned fractions and the quiescent galaxy at z = 7.3.
  - title: "A Review of Galaxy Quenching, Part II: Theoretical Solutions and Direct Observational Tests"
    author: Asa F. L. Bluck
    url: https://arxiv.org/abs/2608.07247
    license: CC-BY-4.0
    note: Checked the cold and hot accretion threshold, the gas balance equation, metallicity evidence for starvation over about 4 Gyr, green valley timescales, accretion scaling and downsizing.
  - title: "Astronomy 2e, section 28.5: The Formation and Evolution of Galaxies and Structure in the Universe"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59974/index.cnxml
    license: CC-BY-4.0
    note: Checked that ellipticals made most of their stars within about 3 billion years and that mature giant ellipticals were rare before an age of about 6 billion years.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A galaxy is less like a finished object than like a lake with rivers. Gas flows in from outside, some of it turns into stars, some is blown back out, and now and then a neighbour falls in whole. As long as the inflow lasts, new stars appear. In many galaxies, above all the most massive ones, it no longer works like this: they contain old stars and make almost no new ones. The passage from the first state to the second is called **quenching**.

Quenching means a large and lasting drop of star formation below what is normal for active galaxies of the same mass at the same epoch. The last clause matters. The rate of *all* star-forming galaxies has declined over the past ten billion years, as the [cosmic star formation history](cosmic-star-formation-history.md) shows. A galaxy that follows this general decline is ageing, not quenched.

## How galaxies grow

Galaxies sit in haloes of dark matter, and haloes grow by pulling in matter from their surroundings, both smoothly and in lumps. Ordinary matter comes along. Simulations find that gas falls into a halo of given mass at a rate that scales roughly as $(1+z)^{2.5}$, so at $z=2$ it arrives about $3^{2.5}\approx16$ times faster than today. This is the main reason why young galaxies were so active.

What happens next depends on the mass of the halo. Infalling gas has kinetic energy, and if a shock stops it, that energy becomes heat. The gas reaches the **virial temperature**, at which the thermal speed is comparable with the orbital speed $V$ in the halo:

$$
T_\text{vir} = \frac{\mu m_p V^2}{2k_B},\qquad V = \left(10\,G\,H_0\,M\right)^{1/3}.
$$

Here $\mu\approx0.59$ is the mean particle mass of ionised gas in units of the proton mass. The formula for $V$ takes the edge of the halo to be the radius $R$ inside which the mean density is $200$ times critical, today. Then $M = \frac43\pi R^3\cdot200\cdot3H_0^2/8\pi G = 100H_0^2R^3/G$, and inserting $R$ in $V^2 = GM/R$ gives the result. For $M = 10^{12}\,M_\odot$ and $H_0 = 2.27\times10^{-18}\unit{s^{-1}}$ we find $V = 144\unit{km/s}$ and $T_\text{vir} = 7\times10^5\unit{K}$.

This is close to the temperature, about $10^6\unit{K}$, above which heavy elements have lost most of the electrons whose spectral lines cool the gas efficiently. In smaller haloes shocked gas cools at once, the shock collapses, and streams of cold gas can feed the galaxy. In larger ones the shock survives and a hot atmosphere builds up. The threshold is near $10^{12}\,M_\odot$, higher at early times. Beyond it, apart from what mergers bring, a galaxy receives new fuel only as fast as its hot atmosphere cools.

The second channel is [mergers](../interactions-and-mergers/galaxy-mergers.md). A merger rich in gas can feed a burst of star formation. A merger between gas-poor galaxies, called *dry*, adds stars that already exist. That is how a quenched galaxy can go on growing.

## An inefficient process

If each halo turned its fair share of ordinary matter into stars, the stellar mass would be $f_b = \Omega_b/\Omega_m = 0.157$ of the total mass. A fit for galaxies of the present epoch gives instead

$$
\frac{M_*}{M_\text h} = \frac{2\times0.027}{x^{-1}+x^{0.56}},\qquad x = \frac{M_\text h}{10^{11.93}\,M_\odot} .
$$

For haloes of $10^{11}$, $10^{12}$ and $10^{14}\,M_\odot$ the ratio is $0.0061$, $0.028$ and $0.0037$. Divided by $f_b$, these are efficiencies of $4$, $18$ and $2.4$ percent for the galaxy at the centre. Averaged over their whole history, galaxies have used little of their ordinary matter, and star formation is suppressed on both sides of a peak close to $10^{12}\,M_\odot$. Below the peak, supernovae can drive gas out of the shallow potential well. Above it, supernovae are too weak, and something else must act.

## Supply, ejection or starvation

A one-equation model shows what stopping means. Let $M_g$ be the cold gas in a galaxy, $\Phi$ the inflow and $\psi = M_g/t_\text{dep}$ the star formation rate, with $t_\text{dep}$ the depletion time. A fraction $R$ of the mass made into stars soon returns as gas, and winds expel $\lambda\psi$. Then

$$
\frac{\dd M_g}{\dd t} = \Phi-(1-R+\lambda)\,\psi .
$$

With steady supply the gas settles where the right side vanishes, $\psi = \Phi/(1-R+\lambda)$: star formation is set by the inflow. Now cut the supply, $\Phi=0$. Since $\psi$ is proportional to $M_g$,

$$
\psi(t) = \psi_0\,e^{-t/\tau},\qquad \tau = \frac{t_\text{dep}}{1-R+\lambda}.
$$

**Worked example** (round illustrative values). Take $M_g = 10^{10}\,M_\odot$, $t_\text{dep} = 2$ billion years (Gyr), $R = 0.4$ and $\lambda = 1$. The galaxy forms $\psi_0 = 5\,M_\odot$ of stars a year and needs an inflow of $1.6\times5 = 8\,M_\odot$ a year to keep going. Without it, $\tau = 2/1.6 = 1.25\unit{Gyr}$, and star formation is ten times lower after $\tau\ln10 = 2.9\unit{Gyr}$. Meanwhile the galaxy adds $(1-R)\psi_0\tau = 3.75\times10^9\,M_\odot$ of lasting stars. A check: with no wind $\tau$ would be $3.3\unit{Gyr}$ and the whole $10^{10}\,M_\odot$ would end up in stars, as mass conservation requires.

So there are two extreme ways to quench. In **starvation** the inflow stops and the galaxy uses up what it has over billions of years. In **ejection** the gas is thrown out and star formation collapses quickly. A third possibility is that gas stays but becomes less able to collapse.

![Left: the gas model of this page. With continued supply the star formation rate is constant, without supply it decays over a few billion years, and if 95 percent of the gas is also ejected it falls at once. Right: a simple probability model in which the quenched fraction rises with stellar mass, and dense surroundings add quenched galaxies mainly at low mass.](../../../figures/extragalactic-astronomy/galaxy-evolution-and-surveys/galaxy-quenching-models.svg)

The two leave different traces in the stars. While inflow lasts, nearly pristine gas dilutes the heavy elements made by supernovae. During starvation nothing dilutes them, so the last generations are rich in metals. Ejection leaves no time for this. Local quenched galaxies do have more metals than star-forming ones of the same stellar mass, and the excess is well matched by starvation lasting about $4\unit{Gyr}$. Slow quenching thus seems the common route, though not the only one: low-mass galaxies appear to need outflows as well.

## Two routes: mass and environment

Surveys show that the quenched fraction rises with stellar mass and with the density of galaxies around, and the two effects are nearly independent. A probability argument explains the shape of the first. Suppose that a star-forming galaxy runs the same risk of quenching, $\dd M/M_q$, for each step $\dd M$ of growth. The number still active obeys $\dd N = -N\,\dd M/M_q$, so the surviving fraction is $e^{-M/M_q}$. This is the exponential cutoff of the [Schechter function](galaxy-luminosity-function.md): star-forming galaxies much heavier than $M_q$ are rare because few reach that mass before they stop.

If surroundings independently quench a fraction $\varepsilon$, a galaxy remains active only by escaping both risks, and

$$
f_\text{quenched} = 1-(1-\varepsilon)\,e^{-M/M_q}.
$$

With $M_q = 5\times10^{10}\,M_\odot$ and $\varepsilon = 0.4$, for illustration, the fraction goes from $0.18$ to $0.51$ at $10^{10}\,M_\odot$ and only from $0.86$ to $0.92$ at $10^{11}\,M_\odot$. Environment shows most among small galaxies, as observed.

**Massive galaxies.** Stellar mass is only a proxy. At the centres of haloes, bulge mass and still more the central velocity dispersion predict quenching better. Both are linked to the mass of the central black hole. The favoured explanation is that [feedback from the black hole](../supermassive-black-holes-and-active-galaxies/agn-feedback.md), probably through jets at low accretion rates, keeps the hot atmosphere from cooling. A hot halo alone is not enough, because dense gas would eventually cool and restart star formation. How well this works outside groups and clusters is still being tested.

**Satellites.** A small galaxy falling into a group or cluster loses its access to fresh gas. Hot gas around it is stripped by the pressure of the medium it ploughs through, and sometimes its cold gas too. These processes are described under *environmental effects*.

## Downsizing and the growth of the red sequence

The ages of stars in local early-type galaxies show a trend called **downsizing**: the more massive the galaxy, the earlier and the more briefly it formed its stars. It seems to contradict the growth of structure, in which small haloes come first and merge into large ones. The contradiction disappears once we separate two dates, when the stars formed and when the galaxy was assembled. Large haloes of today grew from regions that were ahead of the rest. Their parts were supplied quickly at early times, crossed the quenching threshold first, and could merge later without new stars.

Quenched galaxies move to the [red sequence](../galaxy-types/red-sequence-and-blue-cloud.md) as their hot blue stars die. Few galaxies lie in the *green valley* between the two groups. Modelled as an exponential decline, early-type galaxies there have $\tau$ below about $0.5\unit{Gyr}$, while discs fade with $\tau$ above $1\unit{Gyr}$.

The red sequence has therefore filled up over time, but it started early. Ellipticals made most of their stars in the first three billion years or so, though mature giant ones were rare before the universe was about six billion years old. The James Webb Space Telescope has found a massive quiescent galaxy already at $z = 7.3$, some $700$ million years after the Big Bang.

## Common mistakes and limits

- **"Quenched galaxies ran out of gas."** Often only of *cold* gas. The haloes of massive ones hold large amounts of hot gas, and the question is why it does not cool.
- **Taking correlation for cause.** Mass, bulge, velocity dispersion and black hole mass all rise together.
- **Calling every green galaxy a quenching one.** Some have an old bulge and a normal disc, and others may be restarting.
- **The model's constants.** $t_\text{dep}$, $\lambda$ and $R$ vary with mass and time. The exponential is a guide, not a fit.

## Connections

The page links the global curve of the [cosmic star formation history](cosmic-star-formation-history.md) with individual galaxies. The end products are described in [elliptical galaxies](../galaxy-types/elliptical-galaxies.md) and [lenticular galaxies](../galaxy-types/lenticular-galaxies.md), and the most rapid consumption of gas in [starburst galaxies](../interactions-and-mergers/starburst-galaxies.md).
