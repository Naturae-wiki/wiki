---
id: planetary-science/solar-system-overview/giant-planet-migration-and-the-nice-model
title: Giant planet migration and the Nice model
summary: How the giant planets moved after they formed, by exchanging energy and angular momentum with gas and with leftover planetesimals; the Grand Tack and Nice scenarios, and what they explain about the asteroid belt, the Kuiper belt and the bombardment record.
prerequisites: [astrophysics/planetary-systems-and-exoplanets/planet-formation, astrophysics/planetary-systems-and-exoplanets/solar-system-dynamics]
tags: [planetary-science, solar-system, planet-migration, celestial-mechanics, kuiper-belt]
aliases: [modello di Nizza, migrazione planetaria, Grand Tack]
references:
  - title: "The Solar System could have formed in a low-viscosity disc: A dynamical study from giant planet migration to the Nice model"
    author: Griveaud, Crida, Petit, Lega, Morbidelli
    url: https://arxiv.org/abs/2406.20075
    license: CC-BY-4.0
    note: Checked the Grand Tack (inward to about 1.5 au, 3:2 resonance), the original Nice model trigger at the 2:1 resonance, the constraints it explains and the revised lunar bombardment chronology.
  - title: "New Perspectives on Planet Formation"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m62187/index.cnxml
    license: CC-BY-4.0
    note: Checked disc-driven migration by angular momentum exchange and the argument that Uranus and Neptune formed closer in because accretion at their present distances would be too slow.
  - title: "Physical and Orbital Data for the Planets"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59998/index.cnxml
    license: CC-BY-4.0
    note: Masses and semi-major axes of Jupiter and Neptune used in the energy budget.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

The giant planets are probably not where they were born. Orbits look permanent on human timescales, but a planet's orbit is set by its energy and angular momentum, and both can be traded with surrounding material. While the gas disc was present, the planets exchanged angular momentum with it; after the gas cleared, they traded with the swarm of leftover planetesimals, scattering them one by one. A planet that throws a small body inward moves slightly outward, and one that throws it outward, or out of the solar system, moves slightly inward. Summed over many Earth masses of planetesimals, those small shifts add up to migrations of several astronomical units. The **Nice model**, named after the city where it was developed, describes how such a phase, including a short episode of instability, could turn a compact early arrangement into today's spread-out orbits.

## Two eras of migration

In the [planet formation](../../astrophysics/planetary-systems-and-exoplanets/planet-formation.md) picture, giant planets form while gas is still abundant. A massive planet raises spiral density waves in the gas disc, and the gravitational torques from these waves transfer angular momentum between the planet and the disc. A planet losing angular momentum spirals inward, which is one explanation for hot Jupiters around other stars; another is that encounters between planets threw a giant onto an eccentric orbit reaching close to its star.

The **Grand Tack** scenario applies this to Jupiter and Saturn. Jupiter migrates inward, reaching about $1.5\unit{AU}$; Saturn, following behind, is captured into the 3:2 mean-motion resonance with it, three orbits of Jupiter for every two of Saturn. With the two planets sharing a common gap in the gas, the torques reverse and the pair moves back outward, so Jupiter "tacks" like a sailing boat. The inward excursion would have removed rocky material from the region where Mars formed, offering an explanation of why Mars is so much smaller than Earth, and would have mixed bodies of different composition in the asteroid belt. Its appeal has faded: other mechanisms now account for the small Mars and the depleted belt, and hydrodynamic models of low-viscosity discs find Jupiter and Saturn locking into the 2:1 resonance without reversing.

Whatever happened in the gas phase, most models end it with the giant planets in a compact chain of resonances, closer together than today. The second era begins once the gas has gone.

## How scattering moves a planet

Consider a planet of mass $M$ on a near-circular orbit of semi-major axis $a$ around the Sun, mass $M_\odot$, interacting with a planetesimal of mass $m\ll M$. The orbital energy of each body is $E = -GM_\odot M/(2a)$. If an encounter moves the planetesimal from semi-major axis $a_1$ to $a_2$, energy conservation (neglecting the small interaction energy once the bodies separate) requires

$$
M\,\Delta\!\left(\frac1a\right) = -\,m\left(\frac1{a_2}-\frac1{a_1}\right).
$$

Scattering the planetesimal inward ($a_2<a_1$) makes the right side negative, so $1/a$ of the planet falls and the planet moves out. Ejecting a planetesimal, so that its energy goes from $-GM_\odot m/(2a_1)$ to about zero, makes the planet move in.

This is the engine of the Nice model. Planetesimals at the outer edge are scattered inward by Neptune, which moves out; Uranus and Saturn hand them further inward and also move out; Jupiter, far more massive and strong enough to eject them, absorbs the energy bill and moves slightly inward. Because Jupiter and Saturn migrate in opposite directions, the ratio of their periods changes. In the original Nice model the trigger was the crossing of their 2:1 resonance: as the period ratio passed through $2$, their eccentricities were pumped up, the ice giants' orbits became unstable, and Uranus and Neptune were thrown outward into the planetesimal disc. The remaining planetesimals then damped the planets' eccentricities to modest values, and Neptune, moving through the disc, swept the survivors into the Kuiper belt.

Later versions start from the resonant chains produced in the gas phase rather than from arbitrary positions, and some include an extra ice giant that was ejected by Jupiter during the instability.

## A worked energy budget

How much material does it take to move Neptune, and what does it cost Jupiter? Take an illustrative start with Neptune at $20\unit{AU}$, moving to today's $30.06\unit{AU}$, with mass $M_\text N = 17.2$ Earth masses; Jupiter has $318$ Earth masses and ends at $5.2\unit{AU}$. Suppose, as a simplification, that every planetesimal Neptune meets starts near Neptune's own orbit and is passed all the way down to Jupiter's, then ejected. For a small step of Neptune's orbit, the mass handed inward is

$$
\dd m = \frac{M_\text N\,|\dd(1/a_\text N)|}{1/a_\text J - 1/a_\text N}.
$$

At the start, $1/a_\text J - 1/a_\text N = 0.192 - 0.050 = 0.142\unit{AU^{-1}}$; at the end, $0.192 - 0.033 = 0.159\unit{AU^{-1}}$. The total change in Neptune's $1/a$ is $0.0500 - 0.0333 = 0.0167\unit{AU^{-1}}$, so, with a mean denominator of about $0.15\unit{AU^{-1}}$, the mass needed is $17.2\times0.0167/0.15\approx1.9$ Earth masses. Jupiter must then eject this mass from $5.2\unit{AU}$, which changes its own $1/a$ by $m/(a_\text J M_\text J) = 1.9/(5.2\times318) = 1.15\times10^{-3}\unit{AU^{-1}}$. The integral done numerically:

```python
import numpy as np
MN, MJ, aJ = 17.2, 318.0, 5.2          # Earth masses, AU (aJ is the final value)
a = np.linspace(20.0, 30.06, 2001)     # Neptune's path; the start is illustrative
x = 1 / a                              # Neptune's 1/a falls as it moves out
dm = MN * -np.diff(x) / (1 / aJ - x[:-1])   # mass handed inward to Jupiter
m = dm.sum()
aJ0 = 1 / (1 / aJ - m / aJ / MJ)       # Jupiter loses energy ejecting it
print(f"mass passed inward: {m:.2f} Earth masses")
print(f"Jupiter: {aJ0:.3f} AU -> {aJ:.3f} AU")
```

```output
mass passed inward: 1.91 Earth masses
Jupiter: 5.231 AU -> 5.200 AU
```

Two Earth masses of planetesimals move Neptune by ten astronomical units while Jupiter shifts by only $0.03\unit{AU}$. The asymmetry comes from the masses and from the depth of the potential: Jupiter is eighteen times heavier than Neptune and sits deep in the Sun's well. This is a lower bound on the disc mass, because in reality a large share of planetesimals are scattered outward rather than inward, and many are passed back and forth before being removed; simulations therefore need considerably more material, and Saturn and Uranus take their share of the energy too.

![Two number lines of distance from the Sun compare an illustrative compact arrangement of Jupiter, Saturn, Uranus and Neptune, with a planetesimal disc beyond Neptune, with today's orbits; dashed arrows show Saturn, Uranus and Neptune moving outward by several astronomical units while Jupiter moves inward only slightly.](../../../figures/planetary-science/solar-system-overview/giant-planet-migration.svg)

## Evidence and checks

The case for migration is circumstantial but broad. Building Uranus and Neptune at their present distances would take far longer than a gas disc lasts, because the material there is so sparse; forming closer in and migrating outward removes the problem. The original Nice model also reproduced the modest but non-zero eccentricities of Jupiter and Saturn, Jupiter's Trojan asteroids (captured during the instability), the irregular satellites of the giant planets, the excited orbits in the asteroid belt and the structure of the Kuiper belt, including the many objects caught in resonance with Neptune, like Pluto.

A check on the energy argument: in the limit $m\to0$ nothing moves, and a planetesimal scattered from $a_1$ to $a_2 = a_1$ transfers no energy, as it should. The sign is also right: the planets that move outward are those that mostly pass material inward.

## Timing and the bombardment

Early versions put the instability several hundred million years after the planets formed, to produce a sudden spike in impacts recorded by lunar samples about $3.9$ billion years ago, the so-called late heavy bombardment. That motivation has weakened. Newer analyses of impact ages in lunar samples and meteorites find no clear quiet period before that time, and a smoothly declining impact rate fits the record, so the instability need not be late. Many recent models therefore place it early, soon after the gas disc dispersed, but its timing is still debated.

## Common misconceptions

Migration does not mean that planets drift continually today; the planetesimal disc is gone and the present orbits are stable over billions of years. Nor did every planet move outward: Jupiter moved inward in the post-gas phase. The Nice model is a family of scenarios, not a single fixed history, and its starting positions are inferred, not observed. Finally, the Grand Tack and the Nice model address different eras, the gas phase and the planetesimal phase, so they are not rivals in the sense that one must replace the other.

## Connections

The resonances and stability arguments used here come from [solar system dynamics](../../astrophysics/planetary-systems-and-exoplanets/solar-system-dynamics.md), and the formation of the planets themselves from [planet formation](../../astrophysics/planetary-systems-and-exoplanets/planet-formation.md). Migration mixes material across the [snow line](snow-line-and-composition-gradient.md) and helps explain the populations described in [planets, dwarf planets and small bodies](classification-of-solar-system-bodies.md). The cratering record that constrains the timing is the subject of *crater counting and the dating of planetary surfaces*.
