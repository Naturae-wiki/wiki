---
id: stellar-astronomy/evolved-stars/type-ia-supernovae
title: Type Ia supernovae
summary: Thermonuclear explosions of carbon-oxygen white dwarfs in binary systems, the single- and double-degenerate routes that may lead to them, and the Phillips relation that turns them into standardisable distance indicators.
prerequisites: [stellar-astronomy/evolved-stars/supernova-classification, astrophysics/compact-objects/white-dwarfs]
tags: [astrophysics, supernovae, white-dwarfs, distance-ladder, nucleosynthesis]
aliases: [supernova di tipo Ia, supernovae termonucleari]
references:
  - title: "The Evolution of Binary Star Systems"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59936/index.cnxml
    license: CC-BY-4.0
    note: Checked the Chandrasekhar route, simmering before ignition, ejecta near 10,000 km/s, no remnant, silicon lines, the merger alternative and the missing companions.
  - title: "Type Ia supernova progenitors: a contemporary view of a long-standing puzzle"
    author: Ruiter, Seitenzahl
    url: https://arxiv.org/abs/2412.01766
    license: CC-BY-4.0
    note: Checked 10^51 erg, 10^43 erg/s, M_B near -19.3, deflagration-to-detonation, sub-Chandrasekhar models, Arnett's rule, Phillips 1993, Ia in ellipticals, nickel and ejecta mass spreads.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

A white dwarf on its own is one of the most stable objects in astronomy: it has no fuel burning, it simply cools. Put it in a close binary, though, and it can be made to explode. A type Ia supernova is what happens when a carbon-oxygen white dwarf is driven to ignite carbon in its degenerate interior. Degenerate matter does not expand when heated, so the burning cannot regulate itself; it runs through the star and unbinds it, leaving nothing behind. These explosions are bright and much alike, and their differences follow a rule, which makes them distance indicators. How the white dwarf is pushed over the edge is still unsettled.

## What makes a supernova type Ia

Observationally, as set out in [supernova classification](supernova-classification.md), a type Ia shows no hydrogen near peak light and a strong absorption feature of singly ionised silicon. Physically, it means a thermonuclear white dwarf explosion, not core collapse. The two fit together. A [white dwarf](../../astrophysics/compact-objects/white-dwarfs.md) near the Chandrasekhar mass is made of carbon and oxygen, so its spectrum has no hydrogen, and incomplete burning of carbon and oxygen makes intermediate-mass elements such as silicon, sulfur and calcium, which dominate the outer, faster ejecta. Deeper inside, burning goes on to the iron group, mostly radioactive nickel-56.

Three observations support this. No neutron star or pulsar has been found in the remnants of the historical events judged to be type Ia, such as SN 1006 and Tycho's supernova. Type Ia supernovae occur in elliptical galaxies, which have formed few stars for billions of years, so they cannot need a short-lived massive star. The ejecta speeds, about $10\,000\unit{km/s}$, match the energy that carbon and oxygen burning can release.

## Why the burning runs away

In an ordinary star extra fusion heats the gas, which raises the pressure, so the gas expands, cools and burns more slowly. In a degenerate gas the pressure is set by the density through the Pauli principle, and is almost independent of temperature. Heating therefore raises the temperature without raising the pressure, so there is no expansion and no cooling. The reaction rate of carbon fusion is very steeply dependent on temperature, so a higher temperature means faster burning, which means still higher temperature. The feedback continues until the electrons are no longer degenerate, and by then a burning front is moving through the star.

A burning front can be a deflagration, a subsonic flame carried by conduction and turbulence that lets the star expand ahead of it, or a detonation, a supersonic shock that ignites fuel as it compresses it. A pure detonation of a dense white dwarf would make almost only iron-group elements, and a pure deflagration tends to be too weak. The model favoured for explosions near the Chandrasekhar mass begins as a deflagration that expands the star and then turns into a detonation, which burns the now less dense outer layers only to silicon and similar elements. That layered composition is what the spectra show.

The energy available is of order $10^{44}\unit{J}$ ($10^{51}\unit{erg}$), larger than the gravitational binding energy of the white dwarf, so the star is disrupted entirely.

## Single-degenerate and double-degenerate progenitors

An isolated white dwarf below the Chandrasekhar mass is stable, so every proposed route needs a companion.

![Two routes to a type Ia supernova. On the left, the single-degenerate route: a non-degenerate donor star transfers hydrogen or helium to a carbon-oxygen white dwarf, which grows towards 1.4 solar masses and ignites carbon in its centre. On the right, the double-degenerate route: two white dwarfs spiral together by emitting gravitational waves and merge, collide or detonate. Both end in a thermonuclear explosion of about 10^44 joules that leaves no remnant, with iron-group elements inside and intermediate-mass elements outside.](../../../figures/stellar-astronomy/evolved-stars/type-ia-progenitors.svg)

In the **single-degenerate** scenario a non-degenerate companion transfers matter onto the white dwarf. The accretion rate must lie in a narrow window: too slow, and hydrogen ignites in surface flashes, the classical novae, which can throw off what was gained; too fast, and the matter swells into a giant envelope. In the window the white dwarf grows towards about $1.4$ solar masses until carbon ignites at its centre.

In the **double-degenerate** scenario two white dwarfs orbit each other closely enough that gravitational radiation drains angular momentum and shrinks the orbit until they merge. If the total mass is high enough, the merger can produce an explosion. A related family of models, the double detonation, has a thin helium layer on a white dwarf below the Chandrasekhar mass detonate first and drive a shock into the carbon-oxygen core. Such sub-Chandrasekhar explosions can give a range of nickel masses.

The single-degenerate route should leave a surviving companion and, in some cases, traces of hydrogen stripped from it; searches in the remnants of historical type Ia events have so far not found a companion. The double-degenerate route needs white dwarf pairs tight enough to merge within the age of the universe. Estimates of nickel and ejecta mass from light curves show that the ejecta mass varies by at least a factor of two between events, which argues against a single fixed mass for every explosion. Several channels may well contribute.

## The Phillips relation

The light curve of a type Ia is powered by the decay of nickel-56 to cobalt-56 and then to iron-56. The nickel mass therefore sets the peak luminosity, an idea known as Arnett's rule: at maximum light the luminosity is close to the instantaneous rate of radioactive energy input. A typical peak is about $10^{36}\unit{W}$ ($10^{43}\unit{erg/s}$), corresponding to an absolute blue magnitude near $M_B = -19.3$. The nickel masses inferred for different events differ by about a factor of ten.

The differences are not random: brighter type Ia supernovae fade more slowly after maximum. This peak luminosity and decline rate relation is named after Mark Phillips, who quantified it in 1993 using $\Delta m_{15}(B)$, the drop in blue magnitude during the first 15 days after peak. A physical reason is that more nickel also means hotter ejecta richer in iron-group elements, whose many lines keep the ejecta opaque longer, so the light escapes more slowly.

In practice the relation is written as a linear correction,

$$
M_B = M_B^{0} + b\,\left[\Delta m_{15}(B) - \Delta m_{15}^{0}\right],
$$

where $M_B^0$ is the absolute magnitude of a supernova with a reference decline rate $\Delta m_{15}^0$ and $b$ is a slope fitted to supernovae with known distances. A positive $b$ means faster decline, fainter supernova. Applying the correction, together with one for colour, reduces the scatter in peak magnitude greatly, which is what makes these explosions useful as distance indicators far beyond our own Galaxy.

## Worked example: a distance from a light curve

Take a type Ia supernova with peak apparent magnitude $m_B = 15.0$ and no dust extinction, both illustrative values. Using the uncorrected $M_B = -19.3$, the distance modulus is

$$
\mu = m_B - M_B = 15.0 + 19.3 = 34.3,
$$

and the distance is $d = 10^{\mu/5+1}\unit{pc} = 10^{7.86}\unit{pc} = 72\unit{Mpc}$.

Now suppose the light curve falls by $\Delta m_{15}(B) = 1.5$ in 15 days, faster than a reference value of $1.1$, and take an illustrative slope $b = 0.8$. The corrected absolute magnitude is $M_B = -19.3 + 0.8\times0.4 = -18.98$, so $\mu = 33.98$ and $d = 63\unit{Mpc}$. Ignoring the decline rate would have put this supernova about 15 per cent too far away, a large systematic error for any distance-based measurement.

## Checks on the energy budget

The kinetic energy of the ejecta can be compared with the nuclear energy. With $1.4$ solar masses, $2.8\times10^{30}\unit{kg}$, moving at $10^7\unit{m/s}$, the kinetic energy is $\tfrac12 Mv^2 = 1.4\times10^{44}\unit{J}$, consistent with the $10^{44}\unit{J}$ of nuclear energy. The light is a small share of this. At $10^{36}\unit{W}$ for about a month, roughly $2.6\times10^{6}\unit{s}$, the supernova radiates $2.6\times10^{42}\unit{J}$, under 3 per cent of the kinetic energy. The light is a radioactive afterglow, so the nickel mass, not the explosion energy, sets the brightness.

## Common misconceptions

Type Ia supernovae are often called standard candles, but they are only standardisable, after decline-rate and colour corrections. It is also wrong to think that every type Ia is a white dwarf reaching exactly $1.4$ solar masses by slow accretion: mergers and sub-Chandrasekhar double detonations are serious candidates. Nor is a type Ia a large nova: in a nova a surface layer burns and the white dwarf survives.

## Connections

This page builds on the observational types of [supernova classification](supernova-classification.md) and on the degeneracy and mass limit of [white dwarfs](../../astrophysics/compact-objects/white-dwarfs.md). The surface explosions in the slow-accretion regime are the subject of *classical novae*, the radioactive power source is treated in *supernova light curves and radioactive decay*, and the expanding debris in *supernova remnants*. Their use as distance indicators belongs to pages on the distance ladder and cosmic expansion.
