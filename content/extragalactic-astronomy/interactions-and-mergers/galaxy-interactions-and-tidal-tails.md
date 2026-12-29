---
id: extragalactic-astronomy/interactions-and-mergers/galaxy-interactions-and-tidal-tails
title: Galaxy interactions and tidal tails
summary: How the tidal pull of a passing galaxy draws stars and gas into long tails, bridges and rings, why slow prograde encounters do it best, and what systems such as the Antennae reveal about the encounter.
prerequisites: [astrophysics/galaxies/galactic-dynamics, mechanics/gravitation-and-central-forces/tides]
tags: [astrophysics, extragalactic-astronomy, galaxy-interactions, tides, stellar-dynamics]
aliases: [galassie interagenti, code mareali, interazioni tra galassie]
references:
  - title: "Astronomy 2e, section 28.3: Galaxy mergers and active galactic nuclei"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59971/index.cnxml
    license: CC-BY-4.0
    note: Checked rare star collisions, the 100,000 ly disk, Andromeda at 2.4 million ly, the 280,000 ly Tadpole tail, the Arp 148 ring, the Mice, the shared gas around M82 and timescales.
  - title: "Astronomy 2e, chapter 28 introduction: The evolution and distribution of galaxies"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59969/index.cnxml
    license: CC-BY-4.0
    note: Checked that the Antennae are NGC 4038 and 4039, with tidal tails and a collision-triggered burst of star clusters.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

When two galaxies pass close to each other, their stars almost never touch, yet the galaxies can be transformed. Each galaxy pulls harder on its neighbour's near side than on its far side, exactly as the Moon raises two tides on the Earth. In a galaxy, nothing holds the stars together except their own orbits, so the stretched material is not restored. Stars and gas on the near side are drawn into a **bridge** towards the companion, those on the far side are flung out into a **tail**, and a companion that plunges through the centre can leave an expanding **ring**. The long, curved filaments of interacting galaxies are therefore not debris from a crash but stars on new orbits, drawn by gravity alone.

## Why galaxies collide while stars do not

The Sun is about $1.4\times10^6\unit{km}$ across and about four light-years from its nearest neighbour, some 27 million of its own diameters. The Milky Way's visible disk is about $100\,000$ light-years across and the Andromeda galaxy is about 2.4 million light-years away, only 24 Milky Way diameters. Galaxies are packed far more closely, relative to their size, than stars are, so encounters between them are frequent over cosmic time, while the stars inside pass each other like smoke through a screen. An interaction between galaxies is thus a problem of collisionless dynamics, the subject of [galactic dynamics](../../astrophysics/galaxies/galactic-dynamics.md): each star moves in the smooth combined field of both galaxies, with gas the one component that can collide, shock and form new stars.

## The tidal field of a companion

Let a companion of mass $M$ be at distance $D$ from the centre of a disk galaxy of mass $m$ and radius $R$. A star at the edge of the disk, on the line joining the two galaxies, feels an extra acceleration relative to the galaxy's centre equal to the difference of the companion's pull at the two points. As derived on the [tides](../../mechanics/gravitation-and-central-forces/tides.md) page,

$$
a_\text{tid} = \frac{GM}{(D-R)^2}-\frac{GM}{D^2}\approx\frac{2GMR}{D^3},
$$

valid for $R\ll D$. On the far side the companion pulls the centre more than the star, so the star is left behind by the same amount: the field stretches the disk along the line in both directions. Perpendicular to the line it squeezes by half as much. Comparing with the galaxy's own pull $Gm/R^2$ on the star,

$$
\frac{a_\text{tid}}{a_\text{self}} = 2\,\frac{M}{m}\left(\frac{R}{D}\right)^3 .
$$

Both accelerations have units of $\mathrm{m/s^2}$, so the ratio is dimensionless. The cube makes the effect switch on abruptly: halving $D$ multiplies it by eight.

**Impulse estimate.** During a fast passage on a nearly straight path with speed $V$ and closest distance $b$, a body at distance $b$ from the companion's track receives a total velocity kick $\Delta v = 2GM/(bV)$ towards the track. It follows from integrating the component of the acceleration perpendicular to the track, $GMb/(b^2+V^2t^2)^{3/2}$, over all times, using $\int_{-\infty}^{\infty} \dd t/(b^2+V^2t^2)^{3/2} = 2/(b^2V)$. A star displaced by $x$ towards the track gets $2GM/((b-x)V)$, and the difference from the kick on the galaxy centre is, to first order in $x$,

$$
\Delta v_\text{tid}\approx\frac{2GM\,x}{b^2V}.
$$

The galaxy as a whole is accelerated, but its parts are accelerated differently, and that differential kick is what reshapes the disk.

## Bridges, tails and the role of rotation

The kick alone would produce a modest, symmetric stretching. What makes the long thin features is the disk's rotation. In a **prograde** encounter the companion moves around the galaxy in the same sense as the stars in its disk rotate. Near pericentre, stars on the side facing the companion move along with it for a while, so they feel the tidal pull in a nearly constant direction for a long time and absorb much more energy and angular momentum than in a fast or retrograde passage. Stars on the near side are pulled towards and past the companion, forming a bridge, and some are captured by it. Stars on the far side are thrown outwards and, because their angular speed falls as their orbits grow, they shear into a long curved tail that lags behind. In a **retrograde** encounter the stars sweep past the companion quickly, the pull averages out, and the disk is only mildly disturbed.

This picture comes from restricted three-body calculations, a classic tool for studying encounters. Each galaxy is replaced by a point mass, the stars by test particles that feel both masses but exert no force, and the particles are followed through a single passage. The figure is a small calculation of this kind.

![Three snapshots of a prograde, parabolic encounter between two equal point masses, computed in the script with massless test stars that start on circular orbits around the black dot; the square is the companion. Before pericentre the disk is circular; at pericentre the side facing the companion is drawn out towards it; later a stream of stars links the galaxy towards the companion, which has moved off the panel, while a few far-side stars are thrown out in the opposite direction.](../../../figures/extragalactic-astronomy/interactions-and-mergers/restricted-encounter.svg)

A **ring** arises differently. When a compact companion drops nearly head on through the centre of a disk, the disk's stars are first pulled inwards and then rebound as the companion leaves. Their orbits oscillate radially in step, and a crowded zone of stars and compressed gas moves outwards like a ripple on a pond. In the pair Arp 148 such a ring, bright with young blue stars, marks where the two galaxies have already passed through each other.

## A worked example: how strong, how long?

The following numbers are chosen for illustration. Take a disk of radius $R = 15\unit{kpc}$, roughly the Milky Way's visible radius of $50\,000$ light-years, and let it have mass $m = 10^{11}$ solar masses. An equal companion, $M = m$, passes at $b = 45\unit{kpc}$ with $V = 300\unit{km/s}$. Use $G = 4.30\times10^{-3}\unit{pc\,(km/s)^2}$ per solar mass.

The tidal to self-gravity ratio at the closest point is $2(R/b)^3 = 2/27 = 0.074$, a few percent of the binding pull. The differential kick at the disk edge is

$$
\Delta v_\text{tid}\approx\frac{2\times4.30\times10^{-3}\times10^{11}\times1.5\times10^4}{(4.5\times10^4)^2\times300}\unit{km/s} = 21\unit{km/s}.
$$

The circular speed at the edge, if all the mass were inside $R$, is $\sqrt{Gm/R} = \sqrt{4.30\times10^8/1.5\times10^4}\unit{km/s} = 169\unit{km/s}$, so the kick is about 12 percent of the orbital speed. That is enough to make the orbits eccentric and the disk lopsided, but not to unbind stars in a fast passage. Long tails need the prolonged, resonant pull of a slow prograde encounter.

**Age of a tail.** The tail of the Tadpole galaxy, UGC 10214, is about $280\,000$ light-years long, or $86\unit{kpc}$. If its stars stream outwards at a typical $150\unit{km/s}$ (an assumed value), the tail took

$$
t = \frac{86\times3.086\times10^{16}\unit{km}}{150\unit{km/s}} = 1.8\times10^{16}\unit s\approx 560\unit{Myr},
$$

consistent with the hundreds of millions of years over which interactions unfold.

**Check.** As $M\to0$ the tidal acceleration and the kick vanish and the disk is untouched. As $b\to\infty$ both fall, as $b^{-3}$ and $b^{-2}$ respectively, so distant passages hardly matter. As $V\to\infty$ the kick falls as $1/V$: a fast fly-by does little, because the companion does not stay long enough to pull.

## What observations show

Interacting galaxies are recognised by their shapes. The Antennae, NGC 4038 and NGC 4039, show two long luminous tails pulled out of the pair, while their inner regions are crossed by dust lanes and studded with bright young star clusters formed in a collision-triggered burst. Around M82 and its large spiral neighbour, radio maps of cold hydrogen show both galaxies wrapped in a common envelope of gas stretched by their mutual tides. The Mice, NGC 4676, show long narrow tails from two spirals. Comparing such images with models of many encounters, with different mass ratios, orbital inclinations and senses of rotation, lets astronomers infer the geometry and the time since pericentre.

## Misconceptions and limits

Stars in a tail were not ejected by collisions between stars; they were moved by gravity. Tails do not point away from the companion in a simple way: the near-side bridge and the far-side tail curve because of rotation and orbital motion, and projection on the sky can make a tail look like a bridge. The restricted model ignores the dark matter halos, which are far more massive and extended than the disks. Halos absorb orbital energy through *dynamical friction*, so the galaxies spiral together and usually merge instead of separating as in a one-pass calculation. Gas, unlike stars, shocks and loses energy, which is why interactions concentrate gas towards the centres and set off bursts of star formation.

## Connections

The tidal acceleration comes from [tides](../../mechanics/gravitation-and-central-forces/tides.md), and the collisionless treatment from [galactic dynamics](../../astrophysics/galaxies/galactic-dynamics.md). Gas driven inwards by encounters can feed central black holes, and many [quasars](../supermassive-black-holes-and-active-galaxies/quasars.md) live in disturbed hosts. The orbital decay that turns an encounter into a merger is treated under [dynamical friction](dynamical-friction.md); later pages describe *galaxy mergers*, which build elliptical galaxies, and *starburst galaxies*, whose star formation is often triggered by interactions.
