---
id: extragalactic-astronomy/groups-and-clusters/environmental-effects-on-galaxies
title: Environmental effects and the morphology-density relation
summary: Why clusters are rich in elliptical and lenticular galaxies, and how ram-pressure stripping, strangulation, harassment and tides transform the spirals that fall in.
prerequisites: [extragalactic-astronomy/groups-and-clusters/galaxy-clusters, extragalactic-astronomy/groups-and-clusters/intracluster-medium]
tags: [extragalactic-astronomy, galaxy-clusters, galaxy-evolution, ram-pressure, quenching]
aliases: [relazione morfologia-densità, effetti ambientali sulle galassie, spoliazione per pressione dinamica]
references:
  - title: "Euclid: Early Release Observations of ram-pressure stripping in the Perseus cluster. Detection of parsec scale star formation within the low surface brightness stripped tails of UGC 2665 and MCG +07-07-070"
    author: George, Boselli, Cuillandre et al.
    url: https://arxiv.org/abs/2505.23342
    license: CC-BY-4.0
    note: Checked the stripping criterion, the pressures, speeds, distances and truncation radius of UGC 2665, and the properties of the Perseus cluster.
  - title: "Euclid Quick Data Release (Q1): The evolution of the passive-density and morphology-density relations between z=0.25 and z=1"
    author: Euclid Collaboration, Cleland, Mei et al.
    url: https://arxiv.org/abs/2503.15313
    license: CC-BY-4.0
    note: Checked the density estimator, the trends at fixed stellar mass up to redshift 1, the mass limit and the caveat on colours.
  - title: "Cluster vs Field: Clear Evidence for a Morphology-Density Relation in All Environments at z~1.6"
    author: Brown, Muzzin, Matharu et al.
    url: https://arxiv.org/abs/2606.26252
    license: CC-BY-4.0
    note: Checked Dressler's 55 clusters and result, and that field and cluster relations are alike at redshift 1.6.
  - title: "From blue to red spirals: Slow galaxy transformation via ram pressure stripping in TNG-50"
    author: Lora, Gonzalez-Carbajal, Pasquali et al.
    url: https://arxiv.org/abs/2608.11336
    license: CC-BY-4.0
    note: Checked outside-in stripping, hydrogen left in Virgo core spirals (20%), quenching times and the red spirals formed in groups.
  - title: "The molecular gas of four ram pressure stripped galaxies in the core of the Hydra I cluster"
    author: de la Casa, Hess, Zabel et al.
    url: https://arxiv.org/abs/2609.26697
    license: CC-BY-4.0
    note: Checked the stripping times of 100 to 500 million years and why molecular gas resists.
  - title: "Astronomy 2e, The Distribution of Galaxies in Space"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59972/index.cnxml
    license: CC-BY-4.0
    note: Checked where ellipticals and spirals are found in rich clusters such as Coma.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Look at the middle of a rich cluster such as Coma and you see giant ellipticals and hardly a spiral. Look at the quiet space between clusters and spirals are everywhere. Galaxies seem to know where they live. Either the crowded places were always going to make different galaxies, or a spiral that wanders into a crowd is changed by it. Both are true to some extent. This page describes the pattern and then the ways in which a cluster can alter a galaxy, with estimates of how strong each one is.

## The morphology-density relation

In 1980 Alan Dressler classified by eye the galaxies of 55 nearby clusters and counted neighbours around each one. The more crowded the surroundings, the larger the share of ellipticals and lenticulars, and the smaller the share of spirals. This is the **morphology-density relation**.

"Density" here is what can be counted on the sky. Find the angular distance to the $N$th nearest neighbour at a similar redshift, convert it into a length $D_N$, and set

$$
\Sigma_N = \frac{N}{\pi D_N^2},
$$

in galaxies per square megaparsec, with $N$ between about 5 and 10. For example, if the seventh neighbour is $0.2\unit{Mpc}$ away, $\Sigma_7 = 7/(\pi\times0.04) = 56\unit{Mpc^{-2}}$.

A trap is hidden in the counts. Dense places also hold more massive galaxies, and massive galaxies are more often ellipticals wherever they are. The fair test compares galaxies of equal stellar mass. The Euclid space telescope's first survey data, published in 2025, did so for redshifts from $0.25$ to $1$. At fixed mass, the share of early types (ellipticals and lenticulars) and the share of galaxies that have stopped forming stars both rise with density. Above about $6\times10^{10}\,M_\odot$ nearly all galaxies are early types and the surroundings hardly matter. The authors warn that their classification uses colour as well as shape, so their two trends are not independent.

## Ram-pressure stripping

A galaxy falling into a cluster ploughs through the [intracluster medium](intracluster-medium.md). In the galaxy's frame a hot wind of density $\rho$ blows at speed $v$. In a time $\dd t$ an area $A$ meets a mass $\rho Av\,\dd t$ carrying momentum $\rho Av^2\,\dd t$. If the disc's gas stops it, the force per unit area is the **ram pressure**

$$
P_\text{ram} = \rho v^2 .
$$

What holds the gas? Treat the stars of the disc as a thin sheet with mass $\Sigma_\star$ per unit area. By Gauss's law its gravity just above the plane is $2\pi G\Sigma_\star$, where $G$ is the gravitational constant. Gas with mass $\Sigma_\text{g}$ per unit area is therefore pulled back with a force per unit area of at most $2\pi G\Sigma_\star\Sigma_\text{g}$. The gas is lost where

$$
\rho v^2 > 2\pi G\,\Sigma_\star\Sigma_\text{g} .
$$

This criterion was given by James Gunn and Richard Gott in 1972. Since both surface densities fall outwards, a galaxy is stripped from the outside in, down to a radius where the two sides balance. The stars are not touched, because the wind passes between them.

## Worked example: how much gas survives

Take a model spiral with $5\times10^{10}\,M_\odot$ of stars in an exponential disc, $\Sigma_\star = \Sigma_0e^{-R/R_\text{d}}$, with $R_\text{d} = 3\unit{kpc}$. Integrating over the disc gives the total mass $2\pi R_\text{d}^2\Sigma_0$, so $\Sigma_0 = 884\,M_\odot\unit{pc^{-2}}$. Let the gas have a uniform $10\,M_\odot\unit{pc^{-2}}$ out to $15\unit{kpc}$, which is $7\times10^9\,M_\odot$ in all. One solar mass per square parsec is $2.09\times10^{-3}\unit{kg/m^2}$, so at the centre

$$
2\pi G\Sigma_0\Sigma_\text{g} = 2\pi\times6.67\times10^{-11}\times1.85\times0.0209 = 1.6\times10^{-11}\unit{Pa}.
$$

For the wind take $10^3$ electrons per cubic metre, a value typical of the inner cluster but not of its core. Counting helium, the mass is about $1.15$ proton masses per electron, so $\rho = 1.9\times10^{-24}\unit{kg/m^3}$. At $v = 1500\unit{km/s}$ the ram pressure is $4.3\times10^{-12}\unit{Pa}$. The stripping radius follows from $e^{-R/R_\text{d}} = 4.3/16.2$:

$$
R = 3\unit{kpc}\times\ln\frac{16.2}{4.3} = 4.0\unit{kpc}.
$$

Only $(4/15)^2 = 7\%$ of the gas stays. The figure repeats the calculation for other places.

![Pressure needed to remove the gas from the model spiral of the text (solid line, logarithmic scale) against distance from its centre. Dashed lines show the ram pressure in four illustrative surroundings. Gas is lost wherever the dashed line lies above the solid one: beyond 13.3 kpc in the outskirts of a cluster, beyond 4.0 kpc further in, and everywhere in the core. In a small group this disc keeps all its gas.](../../../figures/extragalactic-astronomy/groups-and-clusters/ram-pressure-against-disc-gravity.svg)

**A real case.** UGC 2665 lies in projection only $183\unit{kpc}$ from the centre of the Perseus cluster and moves at $2441\unit{km/s}$ relative to it along the line of sight. With $10^4$ electrons per cubic metre, $\rho v^2 = 1.1\times10^{-10}\unit{Pa}$. The authors of the study estimate the restoring pressure at $1.9\times10^{-12}\unit{Pa}$, sixty times less. The ratio is uncertain in both directions: the true distance from the centre may be larger and the gas there thinner, while the true speed can only be higher than its line-of-sight part. Euclid's images show filaments with young stars streaming out of the disc, and radio observations show a tail aligned with them.

Such galaxies with long one-sided tails are nicknamed *jellyfish*. Before the gas is gone, the pressure can squeeze what remains and briefly raise the rate of star formation. The dense molecular clouds near the centre resist longest. Stripping takes some 100 to 500 million years, short compared with the $2\unit{Gyr}$ needed to cross $2\unit{Mpc}$ at $1000\unit{km/s}$. Spirals in the core of the Virgo cluster retain only about 20% of the atomic hydrogen of similar galaxies outside clusters.

## Strangulation: cutting the supply

A spiral uses up its cold gas. Our model galaxy, forming $2\,M_\odot$ of stars a year (an illustrative rate), would exhaust $7\times10^9\,M_\odot$ in $3.5\unit{Gyr}$. Isolated galaxies last longer because fresh gas keeps arriving from the thin halo around them. That halo is loosely bound, and a cluster or even a group removes it long before it touches the disc. The galaxy then lives on its savings and fades. This is **strangulation**, or starvation. It is gentle and slow, and it leaves the stars' orbits alone.

## Harassment and tides

Gravity acts on stars too. A galaxy of mass $M$ passing at distance $b$ with speed $V$ gives each star a sideways kick $2GM/(bV)$. A kick shared by the whole galaxy does no harm. What deforms it is the difference between two stars separated by $a$ along the direction to the intruder, which is the derivative with respect to $b$ times $a$:

$$
\Delta v\approx\frac{2GMa}{b^2V} .
$$

For $M = 10^{12}\,M_\odot$, $a = 10\unit{kpc}$, $b = 50\unit{kpc}$ and a cluster-like $V = 1500\unit{km/s}$, this is $23\unit{km/s}$, a nudge for a disc turning at $200\unit{km/s}$. Many such encounters add up, heat the disc and shake off its loose outer parts. That is **harassment**, and it matters most for small, fluffy galaxies.

The same formula shows why *mergers* are rare in the middle of clusters. At $V = 200\unit{km/s}$, normal in a group, the estimate gives $170\unit{km/s}$ and the galaxies are severely disturbed (the assumption of a quick passage is then failing). Slow meetings in groups build ellipticals, and clusters later swallow the groups. This is called *pre-processing*. The [galaxy mergers](../interactions-and-mergers/galaxy-mergers.md) page follows those encounters.

The cluster as a whole also pulls harder on the near side of a galaxy than on the far side, trimming whatever lies beyond a truncation radius. For UGC 2665 this is about $37\unit{kpc}$, well outside its visible disc of $14\unit{kpc}$. So its tail must be the work of gas pressure and not of tides, which would also have pulled out old stars.

## What each process can explain

Losing gas is not the same as changing shape. Stripping and strangulation turn a blue spiral into a red disc whose arms fade, which resembles a [lenticular galaxy](../galaxy-types/lenticular-galaxies.md). They do not make an elliptical, because the stars go on circling. In a simulation of spirals falling into groups, gas loss alone took more than 6 billion years to stop star formation and left mostly red spirals, not lenticulars. In clusters, quenching is estimated to take only 1 to 2 billion years.

Nor is the relation made entirely by clusters. A 2026 study of galaxies at redshift $1.6$ found, within the uncertainties of a sample with only three clusters, that structure depends on density in much the same way in clusters and in the general field. Processes that need a cluster cannot be the whole explanation. Regions that were denser from the start collapsed earlier, and their galaxies grew and merged sooner. How the credit is divided between birth and upbringing is still debated.

## Common misconceptions

- **"Ram pressure strips the stars."** It acts on gas. Stars seen in the tails formed there, from gas already removed.
- **"The wind is violent because the gas is dense."** It has about a thousand electrons per cubic metre. The speed, squared, does the work.
- **"Galaxies in clusters collide and merge all the time."** They pass near each other often but too fast to merge. The central galaxy, which swallows slowed satellites, is the main exception.
- **"A red galaxy is an elliptical."** Colour records star formation and shape records orbits. Red spirals exist.

## Connections

The wind and its density come from the [intracluster medium](intracluster-medium.md), and the speeds from the depth of the [cluster's](galaxy-clusters.md) gravitational well. The wider question of why galaxies stop forming stars, including causes inside the galaxy, belongs to [galaxy evolution and quenching](../galaxy-evolution-and-surveys/galaxy-evolution-and-quenching.md).
