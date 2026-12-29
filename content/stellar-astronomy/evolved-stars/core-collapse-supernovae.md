---
id: stellar-astronomy/evolved-stars/core-collapse-supernovae
title: Core-collapse supernovae
summary: How the iron core of a massive star collapses to a neutron star in under a second, why the bounce alone cannot blow the star apart, how neutrinos revive the shock, and what SN 1987A confirmed.
prerequisites: [stellar-astronomy/evolved-stars/supernova-classification, astrophysics/compact-objects/neutron-stars]
tags: [stellar-astronomy, supernovae, neutrinos, stellar-evolution]
aliases: [supernova a collasso del nucleo, supernova di tipo II]
references:
  - title: "Evolution of Massive Stars: An Explosive Finish"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59933/index.cnxml
    license: CC-BY-4.0
    note: Checked the onion structure, electron capture near 4e11 g/cm3, collapse speed and size, neutrino power of 1e46 W, and the fates by initial mass.
  - title: "Supernova Observations"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59934/index.cnxml
    license: CC-BY-4.0
    note: Checked SN 1987A facts (blue supergiant, 20 solar masses, 160,000 ly, 19 neutrinos, 1e58 neutrinos), the burning-stage table and the energy budget.
  - title: "Type II supernova"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Type_II_supernova
    license: CC-BY-SA-4.0
    note: Checked photodisintegration of iron during collapse, the stalled shock, about 1 percent of the neutrino energy reabsorbed, the role of convection, and types Ib and Ic as stripped stars.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

A massive star spends millions of years burning hydrogen and then runs through heavier fuels ever faster, until its centre is a ball of iron that can release no more nuclear energy. That ball is held up by degenerate electrons, like a white dwarf, and like a white dwarf it has a maximum mass. When the iron core crosses it, the core falls in on itself in a fraction of a second and becomes a [neutron star](../../astrophysics/compact-objects/neutron-stars.md). The explosion that follows, a **core-collapse supernova**, is not powered by nuclear burning but by gravity: the energy released in shrinking a solar mass from the size of the Earth to the size of a city. Almost all of that energy leaves as neutrinos, and the visible supernova is the small part that couples to the star's outer layers.

## The star before the collapse

After core helium burning, a star born with more than about $10\,M_\odot$ contracts and ignites carbon, then neon, oxygen and silicon, each in the core and then in a shell. The result is a layered structure: an iron core surrounded by shells rich in silicon and sulfur, oxygen, neon and magnesium, carbon, helium and finally the hydrogen envelope, if the star still has one. Each stage is shorter than the one before. For the star that became SN 1987A, the OpenStax text quotes models giving about $8\times10^6$ years of hydrogen burning, $10^6$ years of helium burning, $2000$ years of carbon burning, about a year of oxygen burning, and only days of silicon burning.

Iron sits at the peak of the binding energy per nucleon, to a close approximation, so fusing it absorbs energy instead of releasing it. Silicon burning keeps adding iron to the core until its mass reaches the limit that electron degeneracy pressure can support, of order the Chandrasekhar mass of about $1.4\,M_\odot$.

![Four stages of a core-collapse supernova, not to scale. First, a layered star with an iron core inside shells of silicon, oxygen and neon, carbon and oxygen, helium and hydrogen. Second, the iron core collapses as electrons are captured. Third, the core bounces on nuclear matter and launches a shock, which stalls under infalling gas. Fourth, neutrinos streaming from the hot proto-neutron star heat the gas behind the shock and drive it outwards.](../../../figures/stellar-astronomy/evolved-stars/core-collapse-sequence.svg)

## Collapse and bounce

Two processes remove the support. Near a density of $4\times10^{14}\unit{kg/m^3}$ electrons are squeezed onto protons in nuclei, $e^-+p\to n+\nu_e$; every capture removes an electron and its pressure and sends a neutrino out. At the same time the very hot core photodisintegrates iron nuclei into helium nuclei and free nucleons, which costs thermal energy that would otherwise resist gravity. Pressure falls, the core contracts, density rises, and captures speed up: a runaway. The outer part of the iron core falls in at up to a quarter of the speed of light, and the core shrinks from roughly the size of the Earth to a diameter of less than $20\unit{km}$ in under a second.

The fall stops when the density passes that of an atomic nucleus. Nuclear matter is very stiff, so the inner core overshoots slightly and rebounds, and the outer core, still falling, slams into it. This launches a shock wave outwards. For decades it was hoped that the shock alone would eject the star, but simulations showed that it spends its energy breaking up the iron nuclei it passes through into free nucleons, and that it stalls while matter keeps raining onto it.

## Neutrinos revive the shock

The newly born neutron star is hot, and it cools by radiating neutrinos of all flavours. In the first second, the OpenStax text notes, their power is about $10^{46}\unit{W}$. Neutrinos interact so weakly that most escape, but the gas just behind the stalled shock is dense enough to absorb a small percentage of them. That deposited heat raises the pressure behind the shock until it pushes outwards again, helped by convection in the heated gas, which keeps material in the heating region longer. Once revived, the shock takes hours to cross a large star; when it reaches the surface the star brightens as a supernova.

This *delayed neutrino-heating mechanism* is the accepted framework, but whether a given star explodes, and how strongly, depends on multidimensional details that are still being worked out in simulations. Some stars may fail to explode and collapse to black holes; the OpenStax summary assigns neutron stars to initial masses of about 10 to $40\,M_\odot$ and black holes above that, with the caveat that these limits are uncertain.

## Worked example: the energy budget

Take a neutron star of $M = 1.4\,M_\odot = 2.78\times10^{30}\unit{kg}$ and radius $R = 10\unit{km}$. A uniform sphere has gravitational binding energy

$$
E_\text{b} = \frac35\frac{GM^2}{R} = \frac{3}{5}\,\frac{(6.674\times10^{-11})(2.78\times10^{30})^2}{1.0\times10^{4}}\unit{J} \approx 3.1\times10^{46}\unit{J}.
$$

The core started as an object about the size of the Earth, some 600 times larger in radius, so its binding energy was several hundred times smaller and essentially all of $E_\text{b}$ is released. If, as estimated for SN 1987A, the explosion emitted $10^{58}$ neutrinos, each carried on average

$$
\frac{3.1\times10^{46}\unit{J}}{10^{58}} = 3.1\times10^{-12}\unit{J}\approx 19\unit{MeV},
$$

which is the scale of energies seen in the detectors. The OpenStax text puts about $1$ percent of the energy into the kinetic energy of the ejecta, a few times $10^{44}\unit{J}$, and less than $0.1$ percent into light. A check: at the distance of the Large Magellanic Cloud, $160\,000$ light-years or $1.51\times10^{21}\unit{m}$, $10^{58}$ neutrinos spread over a sphere give $10^{58}/(4\pi d^2)\approx3.5\times10^{14}$ per square metre, or about $3.5\times10^{10}$ per square centimetre, matching the figure of about 30 billion quoted for SN 1987A.

## What SN 1987A showed

SN 1987A, discovered on 24 February 1987 in the Large Magellanic Cloud, was the first supernova close enough to be studied in detail with modern instruments, and the first whose progenitor star had been catalogued beforehand. The progenitor was a blue supergiant of about $20\,M_\odot$ at birth. Two underground water detectors recorded 19 neutrinos in total, arriving before the optical brightening was noticed. That burst is the direct evidence that a core collapsed and that neutrinos carry away most of the energy. Its later light curve was powered by the decay of radioactive nickel and cobalt made in the explosion, the subject of the page on *supernova light curves*.

## The observed types

The core-collapse mechanism is the same whatever the star looks like outside; the spectral type records what the outer layers contain. A star that keeps its hydrogen envelope gives a [type II supernova](supernova-classification.md), with hydrogen lines. A star that has lost its hydrogen, through strong winds or to a binary companion, gives type Ib, with helium but no hydrogen; one that has also lost most of its helium gives type Ic. The progenitor of SN 1987A shows that a type II need not come from a red supergiant: it exploded as a blue supergiant.

## Common misconceptions

The explosion is not a thermonuclear detonation of the core; type Ia supernovae are thermonuclear, core-collapse ones are gravitational. The visible light is not most of the energy, but a tiny fraction of it. The neutron star is not what ejects the envelope by bouncing alone; the bounce shock fails without neutrino heating in current models. And type II, Ib and Ic are not different mechanisms, but the same collapse inside stars stripped to different degrees.

## Connections

This page builds on supernova classification and on the physics of neutron stars, which are the remnants it produces. It leads to the pages on *supernova light curves*, *supernova remnants*, *red supergiants* and *Wolf-Rayet stars* (the likely progenitors of types II and Ib or Ic), and to [astrophysical neutrinos](../../astrophysics/high-energy-astrophysics/astrophysical-neutrinos.md).
