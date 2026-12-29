---
id: extragalactic-astronomy/groups-and-clusters/galaxy-groups
title: Galaxy groups and compact groups
summary: Small gravitationally bound systems of galaxies, how they are found and weighed, why compact groups such as Stephan's Quintet should merge quickly, and what they turn into.
prerequisites: [extragalactic-astronomy/local-group/local-group]
tags: [extragalactic-astronomy, galaxy-groups, mergers, intragroup-medium]
aliases: [gruppi di galassie, gruppi compatti di galassie, quintetto di Stephan]
references:
  - title: "Simulating Groups and the Intragroup Medium"
    author: Oppenheimer et al.
    url: https://arxiv.org/abs/2106.13257
    license: CC-BY-4.0
    note: "Checked the mass range of groups, radius and velocity spread of a typical one, gas temperature and line cooling, gas fractions in simulations, number relative to clusters, quenching and mergers."
  - title: "WEAVE First Light Observations: Origin and Dynamics of the Shock Front in Stephan's Quintet"
    author: Arnaudova et al.
    url: https://arxiv.org/abs/2411.13635
    license: CC-BY-4.0
    note: "Checked the members, the intruder at 5774 km/s, the 45 kpc shock, 0.6 keV gas, the oblique shock and the infrared hydrogen emission."
  - title: "A 0.6 Mpc H I structure associated with Stephan's Quintet"
    author: Xu et al.
    url: https://doi.org/10.1038/s41586-022-05206-x
    license: CC-BY-4.0
    note: "Read in PubMed Central (PMC9581777). Checked the distance, the core velocity of 6680 km/s with spread 85 km/s, the old and new intruders and the atomic gas."
  - title: "Star-forming compact groups: tracing the early evolutionary stages of compact group environments"
    author: Ortiz-Gómez et al.
    url: https://arxiv.org/abs/2601.11399
    license: CC-BY-4.0
    note: "Checked velocity dispersions of 100 to 300 km/s in groups and the 43% of distorted galaxies in Hickson groups."
  - title: "Astronomy 2e: The Distribution of Galaxies in Space"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59972/index.cnxml
    license: CC-BY-4.0
    note: "Checked the size and mass of the Local Group (it counts 60 or so members, fewer than newer lists) and the comparison with rich clusters."
  - title: "Scaling Properties of Galaxy Groups"
    author: Lovisari et al.
    url: https://arxiv.org/abs/2106.13256
    license: CC-BY-4.0
    note: "Checked the rule of thumb of 50 members, the mass border of about 1e14 solar masses, the number of groups per cluster (about 30), and compact and fossil groups."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Galaxies like company. Many of them, our own included, belong to a **group**: a few large galaxies with their dwarfs, held together by a common halo of dark matter. The [Local Group](../local-group/local-group.md) is one example, with about a hundred known members spread over about a megaparsec and a mass of a few $10^{12}\,M_\odot$. Groups are the middle step of a ladder that leads from single galaxies to rich clusters, and they are ten to thirty times more numerous than clusters, depending on where the limits are drawn.

What makes them interesting is that their galaxies move slowly. The relative speeds are close to the speeds of the stars inside each galaxy, and that is the condition under which an encounter turns into a merger. A group is a place where galaxies change each other, and in the densest ones, the **compact groups**, one can watch it happen.

## What counts as a group

There is no sharp border. Observers count bright members, and call a system with fewer than about 50 a group. Theorists prefer the mass, because the number of members depends on how faint one looks. A common convention uses $M_{500}$, the mass inside the radius $r_{500}$ where the mean density is $500$ times the critical density $\rho_\text c = 3H^2/8\pi G$ of the universe. Groups then have $M_{500}$ between $10^{13}$ and $10^{14}\,M_\odot$ and radii of about $340$ to $720\unit{kpc}$. Heavier systems are clusters, and lighter ones are the haloes of single large galaxies with satellites. By this definition the Local Group is too light, although everybody calls it a group.

Finding groups is a problem of statistics. The sky shows positions, and redshifts give a velocity, which mixes distance with motion. The usual method joins any two galaxies that are close on the sky and also close in velocity, then joins their neighbours, and so on: a chain of *friends of friends*. With four or five members it is easy to include an outsider or to cut a group in two, so the properties of a single small group are uncertain, and averages over many are more trustworthy.

## Weighing a group and timing it

Let $\sigma$ be the spread of the velocities along the line of sight. If the motions have no preferred direction, the mean square speed is $3\sigma^2$. A bound system in a steady state obeys the virial theorem, $2K+U=0$. With $K=\tfrac32M\sigma^2$ and, for a uniform sphere, $U=-\tfrac35GM^2/R$,

$$
M\simeq\frac{5\sigma^2R}{G}.
$$

The coefficient depends on how mass is distributed. The time a galaxy needs to cross the system is $t_\text{cr} = 2R/\sqrt3\,\sigma$.

A useful result follows for all systems defined by the same density contrast. In a halo with density falling as $1/r^2$ the circular speed $V=\sqrt{GM/R}$ is constant and $\sigma = V/\sqrt2$. Inside $r_{500}$ the mean density is $500\rho_\text c$, so $M=\tfrac43\pi R^3\times500\times3H^2/8\pi G$, that is $GM/R^3 = 250H^2$. Then

$$
t_\text{cr} = \frac{2\sqrt2}{\sqrt3}\sqrt{\frac{R^3}{GM}} = \frac{1.63}{\sqrt{250}\,H} = \frac{0.10}{H}.
$$

The mass has dropped out. With the present $H_0=67.4\unit{km\,s^{-1}\,Mpc^{-1}}$ this is $1.5\unit{Gyr}$ for a group and for a cluster alike. Galaxies in the inner part have had time for several crossings, while those further out are still falling in. The virial mass of a loose group should therefore be read with caution.

## Compact groups

In 1982 Paul Hickson searched the photographic plates of the Palomar survey for groups that are rich in bright members (at least four within three magnitudes), isolated, and so tight that the galaxies are separated by about their own diameters. Similar searches in digital surveys have since found many more. They are special places. In one study of 92 Hickson groups, $43\%$ of the galaxies had distorted shapes or other signs of interaction.

They also pose a puzzle: they should not last. A massive galaxy moving through the dark matter of the group feels [dynamical friction](../interactions-and-mergers/dynamical-friction.md), loses angular momentum and spirals inwards. For a halo with constant circular speed $V$, Chandrasekhar's formula gives a sinking time from radius $r$

$$
t_\text{sink}\simeq\frac{1.17}{\ln\Lambda}\,\frac{M(<r)}{m}\,\frac rV ,
$$

where $m$ is the mass of the galaxy with its own remaining dark matter, and we take $\Lambda\approx M/m$ as an estimate. The important factor is $M/m$. In a small group each galaxy is a sizeable part of the whole.

**Worked example.** Compare two systems, each with galaxies of $m=3\times10^{11}\,M_\odot$ (an assumed value). The compact one has round, invented numbers of the usual size: $r=75\unit{kpc}$, $\sigma=200\unit{km/s}$. The other is a halo of $M_{500}=10^{13.5}\,M_\odot$ with $R$ and $\sigma$ computed from the formulas above.

| | Compact group | Typical group |
|---|---|---|
| radius | $75\unit{kpc}$ | $493\unit{kpc}$ |
| $\sigma$ | $200\unit{km/s}$ | $371\unit{km/s}$ |
| $V=\sqrt2\,\sigma$ | $283\unit{km/s}$ | $525\unit{km/s}$ |
| $M=V^2r/G$ | $1.4\times10^{12}\,M_\odot$ | $3.2\times10^{13}\,M_\odot$ |
| $M/m$ | $4.7$ | $105$ |
| $r/V$ | $0.26\unit{Gyr}$ | $0.92\unit{Gyr}$ |
| $t_\text{sink}$ | $0.9\unit{Gyr}$ | $24\unit{Gyr}$ |

For the first column, $1.17/\ln4.7 = 0.76$, and $0.76\times4.7\times0.26\unit{Gyr} = 0.92\unit{Gyr}$. For the second column, a published review quotes $480\unit{kpc}$ and a larger $\sigma$, about $440\unit{km/s}$; the $1/r^2$ halo is only a rough model. The compact group should collapse into one galaxy in a small part of the age of the universe. In the typical group a galaxy at the edge stays on its orbit, and only those that pass deep inside, or the heaviest, sink. The formula is crude for the compact case, where $M/m$ is small and nothing is a small body in a large halo, but simulations of such systems agree that mergers are fast.

![(a) Recession velocities in Stephan's Quintet. The shaded band shows the mean and spread of the three core galaxies; NGC 7318b has a much smaller velocity, so relative to the group it moves towards us. (b) Time for a galaxy of 300 billion solar masses to sink to the centre by dynamical friction, for two values of the velocity dispersion. The dots are the two columns of the worked example.](../../../figures/extragalactic-astronomy/groups-and-clusters/group-velocities-and-merging-time.svg)

Why then do we still see any? Partly because they keep forming. A compact group is usually a dense knot inside a larger, looser group, and new galaxies fall in from the surroundings. And partly because some are not what they seem: in simulated surveys an important share are chance alignments, long structures seen end-on.

## Stephan's Quintet

Stephan's Quintet, found by Édouard Stephan in 1877, shows both effects. One of the five, NGC 7320, is a foreground galaxy with a much smaller redshift. Three others, NGC 7317, 7318a and 7319, form the core at about $85\unit{Mpc}$ (some authors use $94$), with velocities of $6680\pm85\unit{km/s}$. An "old intruder", NGC 7320c, passed through earlier and helped to pull out long tails of stars and gas. Atomic hydrogen is now spread over $0.6\unit{Mpc}$, much of it outside the galaxies.

The fifth, NGC 7318b, is arriving for the first time. At $5774\unit{km/s}$ it moves $900\unit{km/s}$ towards us relative to the core, and it strikes the gas left between the galaxies. The result is a shock front $45\unit{kpc}$ long. A strong shock of speed $v$ in ionised gas of mean particle mass $\mu m_\text p$ heats it to

$$
kT=\tfrac3{16}\,\mu m_\text pv^2 .
$$

With $\mu=0.6$ and $v=1000\unit{km/s}$ this is $1.2\unit{keV}$, or $1.4\times10^7\unit K$. X-rays show about $0.6\unit{keV}$ in the front. Read backwards, that corresponds to $v\approx700\unit{km/s}$, which makes sense if the gas is struck at an angle, so that only part of the motion is stopped. Much of the energy leaves in another way: warm molecular hydrogen in the front radiates about three times more than the X-ray gas.

## Gas and evolution

Massive groups are filled with an *intragroup medium* at about $10^7\unit K$. It is cooler than the gas of clusters, so ions keep some electrons and spectral lines carry away much of the energy. The potential wells are also shallower. Outflows driven by the central black hole can push gas out of the inner halo, and simulations disagree on how much is left: gas makes up between $1\%$ and $11\%$ of the mass inside $r_{500}$ at $M_{500}=10^{13.5}\,M_\odot$. If groups were fair samples of the universe, ordinary matter would be about $16\%$ of it.

Galaxies in groups lose their gas more slowly than in clusters, and a smaller share of them has stopped forming stars. Mergers with the central galaxy, on the other hand, are more common. A group left alone may end as a single giant elliptical in a halo of hot gas, called a *fossil group*. More often it falls into something larger: clusters are built from groups, and part of what we see in cluster galaxies was done to them before they arrived.

## Common misconceptions

- **"Galaxies close together on the sky are a group."** Stephan's Quintet itself contains an outsider. Redshifts are needed.
- **"Faster encounters do more damage."** A fast passage gives stars little time to respond. Slow ones, as in groups, lead to mergers.
- **"The mass of a group is that of its galaxies."** In the compact example, four galaxies with $5\times10^{10}\,M_\odot$ of stars each would supply about $14\%$ of the $1.4\times10^{12}\,M_\odot$, and in larger groups the share is a few per cent.

## Connections

What an encounter does to each galaxy is the subject of [galaxy interactions and tidal tails](../interactions-and-mergers/galaxy-interactions-and-tidal-tails.md) and [galaxy mergers](../interactions-and-mergers/galaxy-mergers.md). The next step up in mass is the page *galaxy clusters*.
