---
id: planetary-science/small-bodies/comets
title: "Comets: nuclei, comae and tails"
summary: What a comet nucleus is made of, how sunlight drives sublimation that builds a coma, why dust and ion tails point in different directions, and what spacecraft found at comets such as Halley and 67P.
prerequisites: [planetary-science/solar-system-overview/snow-line-and-composition-gradient]
tags: [planetary-science, small-bodies, comets]
aliases: [comete, nucleo cometario, chioma]
references:
  - title: "The “Long-Haired” Comets"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59868/index.cnxml
    license: CC-BY-4.0
    note: Checked nucleus sizes, the dirty snowball model, 200 K onset, 1 km/s outflow, coma and tail sizes, and the Rosetta results for 67P (density 0.5 g/cm3, 99% inactive, 12 h rotation).
  - title: "Some Useful Constants for Astronomy"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59997/index.cnxml
    license: CC-BY-4.0
    note: Took the solar constant, solar luminosity and mass, G and c used in the sublimation and radiation pressure estimates.
  - title: "Phase Transitions"
    author: OpenStax
    url: https://github.com/openstax/osbooks-chemistry-bundle/blob/32c719622fbb7a0ca729cd645c1df4cf4e7d5b3a/modules/m68768/index.cnxml
    license: CC-BY-4.0
    note: Took the enthalpies of fusion (6.01 kJ/mol) and vaporisation (44.01 kJ/mol) of water used to estimate the enthalpy of sublimation.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

A comet is a small body of ice and dust, a few kilometres across, that spends most of its time frozen and inert in the outer solar system. When its orbit brings it close to the Sun, sunlight warms the surface enough for the ices to turn directly into gas. The gas streams away and carries dust with it, building a temporary atmosphere far larger than the solid body, and the solar wind and sunlight then sweep that material into tails millions of kilometres long. The picture to keep in mind is a dark, porous lump that is slowly evaporating: everything spectacular about a comet is material it is losing for good.

## The nucleus

The solid body at the centre is the nucleus, and it is the only permanent part of a comet. The model that has held up since the middle of the twentieth century, often called the dirty snowball, treats it as a mixture of ices, mainly water ice with other frozen volatiles, and grains of silicate and dark carbon-rich material. Spectra of the gas released near the Sun identify the molecules in the ice; dust detectors on spacecraft and dust returned to Earth show the solids to be primitive silicates and organic compounds, similar to the material of dark asteroids.

Nuclei are small and very dark, which makes them hard to study from Earth, because the glowing gas around them outshines them. The first close view came in 1986, when spacecraft flew past Comet Halley and showed a black, irregular body about $10\unit{km}$ long with bright jets on its sunlit side. The most detailed study was the European Rosetta mission, which orbited Comet 67P/Churyumov-Gerasimenko from 2014 through its perihelion in 2015 and dropped the small Philae lander on it. The nucleus of 67P is a two-lobed body about $5\unit{km}$ across that rotates every $12$ hours, with a rough surface of cliffs, pits and overhangs covered in dark organic compounds. Its mean density is only about $500\unit{kg/m^3}$, half that of water, so a large part of its volume must be empty pore space.

The nucleus is so small that its gravity is feeble. For a uniform sphere of density $\rho$ and radius $R$ the escape speed is

$$
v_\text{esc} = \sqrt{\frac{2GM}{R}} = R\sqrt{\frac{8\pi G\rho}{3}},
$$

using $M = \tfrac{4}{3}\pi R^3\rho$. With $\rho = 500\unit{kg/m^3}$ and $R = 2.5\unit{km}$ this gives about $1.3\unit{m/s}$, a walking pace. Gas leaving the surface at hundreds of metres per second is gone for good.

## Why comets switch on: sublimation

The [snow line](../solar-system-overview/snow-line-and-composition-gradient.md) explains why comets are icy: they formed where water could freeze. The same physics explains when they become active. Far from the Sun the surface is too cold for ice to sublime at any appreciable rate. As the comet approaches, water ice begins to sublime strongly once the surface rises above about $200\unit{K}$, which for a typical comet happens somewhat beyond the orbit of Mars.

An upper limit on the rate follows from energy conservation. A surface facing the Sun at distance $r$ absorbs a flux $S(1-A)(r_0/r)^2$, where $S$ is the solar constant at $r_0 = 1\unit{au}$ and $A$ is the albedo. If all of that energy went into breaking ice into vapour, the mass sublimed per unit area per unit time would be

$$
Z_\text{max} = \frac{S(1-A)}{\ell_\text{s}}\left(\frac{r_0}{r}\right)^2,
$$

where $\ell_\text{s}$ is the specific latent heat of sublimation in $\mathrm{J/kg}$. The units check: $\mathrm{W\,m^{-2}}$ divided by $\mathrm{J\,kg^{-1}}$ is $\mathrm{kg\,m^{-2}\,s^{-1}}$. Because enthalpy is a state function, the enthalpy of sublimation of water is the sum of the enthalpies of fusion and vaporisation, about $6.0 + 44.0 = 50.0\unit{kJ/mol}$, which divided by the molar mass $0.018\unit{kg/mol}$ gives $\ell_\text{s} \approx 2.8\times10^{6}\unit{J/kg}$. The values at room temperature and at $0\,^\circ\mathrm{C}$ are used here as an approximation for colder ice.

In reality part of the absorbed energy is reradiated as heat and part is conducted inwards, so $Z_\text{max}$ overestimates the rate. Far from the Sun reradiation wins almost completely, which is why activity switches on fairly abruptly as a comet moves inwards rather than growing smoothly with the $1/r^2$ law.

## A worked example: how much gas can a nucleus release?

Take a nucleus like that of 67P, radius $R = 2.5\unit{km}$, at $1\unit{au}$, and assume for illustration an albedo $A = 0.04$, suitable for a very dark surface. With $S = 1368\unit{W/m^2}$:

$$
Z_\text{max} = \frac{1368 \times 0.96}{2.78\times10^{6}} \approx 4.7\times10^{-4}\unit{kg\,m^{-2}\,s^{-1}}.
$$

Dividing by the mass of one water molecule, $0.018/(6.02\times10^{23}) = 3.0\times10^{-26}\unit{kg}$, gives about $1.6\times10^{22}$ molecules per square metre per second. The nucleus intercepts sunlight over its cross-section $\pi R^2 = 1.96\times10^{7}\unit{m^2}$, so if all of it were exposed ice the comet would lose at most

$$
Q_\text{max} = Z_\text{max}\,\pi R^2 \approx 9\times10^{3}\unit{kg/s}.
$$

Rosetta found that at any one time more than $99\,\%$ of the surface of 67P was inactive, with gas escaping from vents a few metres across in short-lived jets. If only $1\,\%$ of the area were active, the estimate would drop to roughly $90\unit{kg/s}$. The point of the calculation is not a precise production rate but the scale: a comet near the Sun can lose tonnes per second, which is why the coma can be enormous while the nucleus changes only slowly.

## The coma and the two tails

The escaping gas and the dust it drags out expand at speeds of the order of $1\unit{km/s}$ and form the coma, or head. Because the nucleus cannot hold this atmosphere, it must be continually resupplied, and it can grow as large as Jupiter or, at times, approach a million kilometres across.

Two forces then shape the tails, and they act on different material, as the figure shows. Ions in the coma are picked up by the magnetised solar wind, which flows radially outward at high speed, so the ion tail is narrow, straight and points almost exactly away from the Sun, reaching hundreds of millions of kilometres. Dust grains are pushed by the pressure of sunlight. A grain of radius $s$ and density $\rho_\text{g}$ at distance $r$ intercepts a radiative force $L Q_\text{pr}\pi s^2/(4\pi r^2 c)$, where $L$ is the solar luminosity and $Q_\text{pr}$ a radiation pressure efficiency of order one. Dividing by the gravitational force $GM\,\tfrac43\pi s^3\rho_\text{g}/r^2$ gives

$$
\beta = \frac{3 L Q_\text{pr}}{16\pi G M c\, \rho_\text{g}\, s}.
$$

The distance cancels, so a grain simply feels a weaker effective solar gravity, $(1-\beta)GM/r^2$, and follows a different orbit from the nucleus. With $L = 3.85\times10^{26}\unit{W}$, $M = 1.989\times10^{30}\unit{kg}$, $Q_\text{pr} = 1$ and an assumed $\rho_\text{g} = 1000\unit{kg/m^3}$, a grain with $s = 1\unit{\mu m}$ has $\beta \approx 0.58$, and one with $s = 100\unit{\mu m}$ has $\beta \approx 0.006$. Small grains drift away quickly and large ones stay near the orbit, so the dust tail is broad, curved and lags behind the direction of motion. It typically reaches up to about ten million kilometres.

![A comet at four points of its orbit: the straight ion tail always points directly away from the Sun, while the broader dust tail curves back towards the orbit the comet has already travelled, and both tails are longest near perihelion.](../../../figures/planetary-science/small-bodies/comet-tails.svg)

## Checks and limits

The radiation pressure formula behaves sensibly in its limits. As $s$ grows, $\beta \to 0$ and a boulder follows the nucleus, which matches the trails of large debris that comets leave along their orbits. As $s$ shrinks, $\beta$ grows as $1/s$; at $s = 0.1\unit{\mu m}$ the formula gives $\beta \approx 5.8$, but for grains smaller than the wavelength of sunlight $Q_\text{pr}$ falls well below one, so the simple estimate breaks down there. The sublimation estimate has its own check: with $1/r^2$ scaling, $Z_\text{max}$ at $5\unit{au}$ is $25$ times smaller than at $1\unit{au}$, and including reradiation would reduce it far more, consistent with comets being largely inactive near Jupiter's distance.

## Common misconceptions

A comet's tail does not stream behind it like smoke from a moving train. Both tails point broadly away from the Sun, so a comet leaving the Sun travels tail first. Comets also do not streak across the sky like meteors: a comet is far away and stays in nearly the same part of the sky for days, while a meteor is a grain burning up in our atmosphere within seconds. Finally, the bright coma is not the comet's size. The nucleus is a few kilometres across, too small to see inside a head that can be wider than a planet.

## Where this leads

Comets are leftovers of the icy planetesimals that formed beyond the snow line. Their orbits, divided into short-period comets often controlled by Jupiter and long-period comets that take thousands of years to return, and the reservoirs they come from, are the subject of *Short- and long-period comets and their reservoirs*, with the distant source described in *The Oort cloud*. The loss of volatiles described here limits how long a comet survives in the inner solar system, and dead or dormant comets blur into the asteroid populations described on the page on the [main asteroid belt](main-asteroid-belt.md) and in *Near-Earth objects and the impact hazard*.
