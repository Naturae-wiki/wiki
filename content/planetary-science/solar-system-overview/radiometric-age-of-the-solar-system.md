---
id: planetary-science/solar-system-overview/radiometric-age-of-the-solar-system
title: Radiometric dating and the age of the solar system
summary: How the decay of long-lived radioactive isotopes in meteorites dates the solar system at about 4.56 billion years, how isochrons remove the unknown starting composition, and how extinct isotopes order the earliest events.
prerequisites: [nuclear-physics/decays/radioactive-decay-law]
tags: [planetary-science, geochronology, meteorites, radioactivity]
aliases: [datazione radiometrica, età del sistema solare, datazione radioattiva]
references:
  - title: "Meteorites: Stones from Heaven (Astronomy 2e, 14.2)"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59872/index.cnxml
    license: CC-BY-4.0
    note: Checked that almost all meteorites date to 4.50 to 4.56 billion years and that primitive meteorites give 4.56 billion years with under 0.01 billion years uncertainty.
  - title: "Dating Planetary Surfaces (Astronomy 2e, 7.4)"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59820/index.cnxml
    license: CC-BY-4.0
    note: Took the parent and daughter pairs and half-lives for samarium-147, rubidium-87, thorium-232, uranium-238 and potassium-40.
  - title: "Formation of the Solar System (Astronomy 2e, 14.3)"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59873/index.cnxml
    license: CC-BY-4.0
    note: Checked that Earth rocks reach at least 3.8 billion years, lunar samples 4.4 billion, and that planets formed within a few tens of millions of years.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

Every rock that formed with a little uranium, rubidium or potassium in it carries a clock. The radioactive atoms decay at a rate that the temperatures and pressures inside rocks do not measurably change, and their products pile up inside the crystals. If we can count both the parents that remain and the daughters that have accumulated, the ratio tells us how long the clock has been running. Applied to the oldest meteorites, these clocks agree on one number: the first solids of the solar system formed about $4.56$ billion years ago. This page explains how the clock is read, why the unknown starting amount of daughter atoms is not a problem, and why the answer is taken as the age of the whole system.

## The parent–daughter clock

Let $P$ be the number of parent atoms in a sample today and $D^*$ the number of daughter atoms produced by their decay since the clock started at time $t$ ago. The [decay law](../../nuclear-physics/decays/radioactive-decay-law.md) gives $P = P_0\,e^{-\lambda t}$, where $\lambda = \ln 2/t_{1/2}$ is the decay constant. Every parent that decayed became one daughter (after any short-lived intermediate steps, as in the [decay chains](../../nuclear-physics/decays/decay-chains.md) of uranium), so

$$
D^* = P_0 - P = P\left(e^{\lambda t}-1\right) .
$$

Solving for the time,

$$
t = \frac1\lambda\,\ln\!\left(1+\frac{D^*}{P}\right) .
$$

Only the present ratio $D^*/P$ appears, not the starting amount. Atoms are counted as ratios in a mass spectrometer, which is far more precise than measuring absolute amounts. The pairs most used for old rocks are

| Parent | Daughter | Half-life (billion years) |
|---|---|---|
| samarium-147 | neodymium-143 | 106 |
| rubidium-87 | strontium-87 | 48.8 |
| thorium-232 | lead-208 | 14.0 |
| uranium-238 | lead-206 | 4.47 |
| potassium-40 | argon-40 | 1.31 |

A clock is useful only when its half-life is not too far from the age being measured. After $4.56$ billion years, $97\%$ of the samarium-147 is still there, so the daughter excess is small and hard to measure; only $9\%$ of the potassium-40 is left, which is still measurable. Uranium-238 has done about one half-life, and that is one reason uranium–lead dating gives the sharpest ages of the oldest material.

## The isochron: removing the starting daughter

The weak point of the formula is the asterisk. A crystal usually contains some daughter atoms from the start, and these are indistinguishable from the radiogenic ones. The **isochron method** removes them using a third isotope of the daughter element that is neither radioactive nor produced by decay. For rubidium–strontium this is strontium-86.

Divide the total daughter count, initial plus radiogenic, by the stable reference isotope:

$$
\frac{{}^{87}\mathrm{Sr}}{{}^{86}\mathrm{Sr}} = \left(\frac{{}^{87}\mathrm{Sr}}{{}^{86}\mathrm{Sr}}\right)_0 + \frac{{}^{87}\mathrm{Rb}}{{}^{86}\mathrm{Sr}}\left(e^{\lambda t}-1\right) .
$$

When a rock crystallises from a well-mixed melt, all its minerals start with the same isotope ratio of strontium, because chemistry cannot tell the isotopes apart, but with different amounts of rubidium, because different minerals take up rubidium differently. Plot each mineral's present ${}^{87}\mathrm{Sr}/{}^{86}\mathrm{Sr}$ against its present ${}^{87}\mathrm{Rb}/{}^{86}\mathrm{Sr}$. The equation is a straight line, $y = y_0 + m\,x$, with intercept equal to the common initial ratio and slope $m = e^{\lambda t}-1$. The age follows from the slope alone, $t = \ln(1+m)/\lambda$, and the initial daughter content comes out as a bonus. If the points do not lie on a line, the rock has gained or lost atoms since it formed, and the method itself warns that the clock was disturbed.

![Rubidium-strontium isochron for four invented minerals of one rock. At formation all four sit on the dashed horizontal line at the same strontium ratio but with different rubidium contents; over 4.56 billion years each moves up and to the left as rubidium-87 turns into strontium-87, and today they lie on a straight line whose slope gives the age and whose intercept gives the initial ratio.](../../../figures/planetary-science/solar-system-overview/rubidium-strontium-isochron.svg)

## Worked example

Suppose (invented numbers, chosen to be realistic) that a crystal from a primitive meteorite has $1.03$ atoms of lead-206 made by decay for every atom of uranium-238 left. A separate rubidium–strontium isochron on another meteorite has slope $0.0669$. What ages do they give?

```python
import numpy as np
lam_U  = np.log(2) / 4.47      # per billion years
lam_Rb = np.log(2) / 48.8
print(f"U-Pb age:  {np.log(1 + 1.03) / lam_U:.2f} billion years")
print(f"Rb-Sr age: {np.log(1 + 0.0669) / lam_Rb:.2f} billion years")
print(f"Rb-Sr age if the slope were 0.0657: {np.log(1 + 0.0657) / lam_Rb:.2f}")
```

```output
U-Pb age:  4.57 billion years
Rb-Sr age: 4.56 billion years
Rb-Sr age if the slope were 0.0657: 4.48
```

By hand: $\ln(2.03) = 0.708$ and $1/\lambda_\text{U} = 4.47/0.693 = 6.45$ billion years, so $t = 0.708\times6.45 = 4.57$ billion years. The last line shows the precision problem. A slope only $1.8\%$ lower shifts the age by $80$ million years, because a slowly decaying parent produces little daughter. This is why uranium–lead, with its shorter half-life and two independent uranium isotopes decaying to two lead isotopes, dominates the precise dating of meteorites.

## From meteorites to the solar system

Rocks on the Earth are poor witnesses of the beginning. Plate tectonics, erosion and melting have recycled the crust, and the oldest terrestrial rocks reach only about $3.8$ billion years or a little more. The oldest lunar samples are about $4.4$ billion years old. Primitive meteorites, fragments of small bodies that never melted, preserve the first solids. Almost all meteorites give ages between $4.50$ and $4.56$ billion years, and the most primitive average $4.56$ billion years with an uncertainty below $0.01$ billion years. That figure is taken as the age of the solar system, in the specific sense of the time since the first solids condensed from the gas around the young Sun. The planets themselves finished forming somewhat later, within a few tens of millions of years.

## Extinct radionuclides and the first few million years

Long-lived clocks cannot separate events a million years apart at an age of $4.56$ billion years. For the earliest events, a different kind of clock is used: isotopes whose half-lives are short compared with the age of the solar system and which have long since decayed away completely. They cannot be counted directly, but their former presence shows up as an excess of their daughter isotope that rises in step with the amount of the parent element in each mineral. The construction is the same isochron as above, with the stable isotope of the parent element standing in for the vanished parent. The slope then measures how much of the short-lived parent was present when the mineral formed, and comparing slopes between objects gives their *relative* ages: an object that formed later had less of the parent left. Anchored to a precise uranium–lead age of one object, these relative ages become absolute. The page on *chondrites, chondrules and calcium-aluminium-rich inclusions* applies this to the oldest components of meteorites.

## Checks and limits

Two limiting cases test the formula. At $t = 0$, $D^*/P = 0$ and the logarithm gives zero age. After one half-life, $D^*/P = 1$ and $t = \ln 2/\lambda = t_{1/2}$, as it should. The method assumes a closed system: no parent or daughter entered or left since the clock started. Heating can reset a clock, which is useful for dating impacts but misleading if unrecognised, and argon, a gas, escapes easily. Agreement between independent pairs with very different chemistry is the strongest check that a closed system held.

## Common misconceptions

Radiometric dating does not rely on knowing how much parent there was to begin with; the isochron handles even the unknown initial daughter. Carbon-14, with a half-life of thousands of years, plays no part in dating the solar system. A rock's age is the time since its clock was last set, normally when it crystallised, not the age of its atoms, which were made in earlier generations of stars. And the age of the solar system is not the age of the Earth's surface, which has been renewed many times.

## Connections

The page builds on the [radioactive decay law](../../nuclear-physics/decays/radioactive-decay-law.md) and on [decay chains](../../nuclear-physics/decays/decay-chains.md). It dates the structure laid out in [the architecture of the solar system](architecture-of-the-solar-system.md) and the processes in [planet formation](../../astrophysics/planetary-systems-and-exoplanets/planet-formation.md). Later pages on meteorite classification and on chondrites use these clocks to order the formation of the first solids and the melting of planetesimals.
