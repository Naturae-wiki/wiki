---
id: geology/earth-history/formation-of-the-earth-and-the-hadean
title: "Formation of the Earth and the Hadean"
summary: "Accretion, core formation, the Moon-forming impact, the magma ocean and the oldest zircons of the Hadean eon."
prerequisites: [geology/stratigraphy-and-dating/age-of-the-earth]
tags: [hadean, accretion, magma-ocean, zircon, moon-formation]
aliases: ["formazione della Terra", "Adeano", "eone Adeano"]
references:
  - title: "Hadean"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Hadean
    license: CC-BY-SA-4.0
    note: "Checked: limits of the eon, Jack Hills zircon ages, magma ocean duration, early atmosphere of 27 atm and 230 C, oceans, crust models, tectonics debate."
  - title: "History of Earth"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/History_of_Earth
    license: CC-BY-SA-4.0
    note: "Checked: accretion times, core formation, Moon ages and densities, giant impact energy, Late Heavy Bombardment dates, sources of water."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The first half billion years of the Earth have left almost no rocks. The planet was assembled by collisions, melted at least in large part, separated a metal core from a rocky mantle and was struck by a body large enough to make the Moon. Its first crust was later destroyed. What we know comes from four indirect sources: meteorites, which kept the starting material; the Moon, which kept an old surface; the physics of heat; and crystals of zircon smaller than a grain of sand, which outlived the rocks in which they grew.

This interval is the **Hadean** eon, named after Hades, the Greek god of the underworld. It starts at $4567.3 \pm 0.2\unit{Ma}$, the age of the oldest solids formed in the Solar System, and ends at $4031 \pm 3\unit{Ma}$, the age of old rocks on the Acasta River in Canada. It therefore lasted $536$ million years, $12\%$ of the history of the planet. The methods behind the starting date are in [age of the Earth](../stratigraphy-and-dating/age-of-the-earth.md).

![The Hadean to scale, ages in millions of years. Bars show the quoted uncertainty where it is large enough to see. Two rival ages for the Moon are drawn. The Late Heavy Bombardment is an interpretation of lunar craters, and its existence as a separate episode is debated.](../../../figures/geology/earth-history/hadean-timeline.svg)

## Accretion: a planet built by collisions

Dust in the disc around the young Sun gathered into bodies of kilometres, then into bodies the size of the Moon and Mars, as explained in [planet formation](../../astrophysics/planetary-systems-and-exoplanets/planet-formation.md). The last stage was a small number of giant impacts. Estimates of the time needed for most of the Earth's growth have ranged from a few million to a hundred million years. There is thus no single day on which the Earth formed, and "the age of the Earth" depends on which stage is meant.

Falling material turns gravitational energy into heat. For a uniform sphere of mass $M$ and radius $R$, the energy released in assembling it from far away is found by adding shells. When the mass inside $r$ is $m = Mr^3/R^3$, bringing in $\dd m$ releases $Gm\,\dd m/r$, and

$$
E = \int_0^M\frac{Gm}{r}\,\dd m = \frac{GM^{1/3}}{R}\int_0^M m^{2/3}\,\dd m = \frac35\,\frac{GM^2}{R}.
$$

With $M = 5.97\times10^{24}\unit{kg}$ and $R = 6.37\times10^6\unit{m}$, $E = 2.2\times10^{32}\unit{J}$, or $3.8\times10^7\unit{J}$ per kilogram. Rock needs about $10^3\unit{J}$ per kilogram and kelvin, so if all the heat had stayed inside, the temperature would have risen by some $37\,000\unit{K}$. Most of it was radiated to space between impacts. Still, keeping a few per cent is enough to melt rock. Radioactive heating, stronger then than now, added to this.

## The core separates

Once parts of the interior melted, iron and rock could separate. Iron alloy is much denser than silicate, so droplets and larger pools sank and gathered at the centre, releasing more heat. Metals that dissolve easily in iron, such as nickel, gold and iridium, went with it and are scarce in the crust. A widely quoted estimate has the core separating about ten million years after growth began, though the process probably continued as long as large bodies arrived, many of which already had cores. The liquid core later made the [magnetic field](../../geophysics/solid-earth/geomagnetism.md) possible.

## The Moon-forming impact and the magma ocean

The Moon has a mean density $3.3$ times that of water, against $5.5$ for the Earth, and only a small metal core. Its oxygen isotopes match those of the Earth. In the widely accepted **giant impact hypothesis**, a body about the size of Mars, often called Theia, struck the young Earth a glancing blow. The debris thrown into orbit came mostly from rocky mantles, which explains the shortage of iron, and it soon gathered into the Moon. The isotopic match is harder to explain if much of the debris came from Theia, and variants of the hypothesis are still being tested. The date is also open: lunar rocks have been read as $4.53 \pm 0.01$ and as $4.48 \pm 0.02$ billion years.

**How violent was it?** Take a body with $0.1$ of the final mass meeting one with $0.9$ at their mutual escape speed. For equal densities the radii are $2960$ and $6150\unit{km}$, so

$$
v = \sqrt{\frac{2GM}{R_1 + R_2}} = 9.4\unit{km/s},\qquad
E = \tfrac12\,(0.1\times0.9\,M)\,v^2 = 2.4\times10^{31}\unit{J},
$$

where $0.09M$ is the reduced mass. This is about $10^8$ times the energy of the [end-Cretaceous impact](end-cretaceous-impact.md), and $3.9\times10^6\unit{J}$ for every kilogram of the Earth. Heating rock by $1500\unit{K}$ and melting it takes about $1.9\times10^6\unit{J/kg}$. There was thus enough energy to melt the planet, though it was spread unevenly and much was lost quickly. The Earth's composition suggests that melting and mixing were not complete.

The result was a **magma ocean**, a deep layer of molten rock. How long did it last? Suppose the whole mantle, $4.0\times10^{24}\unit{kg}$, had to lose $9\times10^5\unit{J/kg}$ to solidify, in total $3.6\times10^{30}\unit{J}$. A bare surface at $1800\unit{K}$ radiates $\sigma T^4 = 6\times10^5\unit{W/m^2}$ ([blackbody radiation](../../statistical-mechanics/quantum-statistics/blackbody-radiation.md)). Over the area of the Earth that would take only about $380$ years. A common estimate is up to 5 million years, which needs an average loss of only $45\unit{W/m^2}$. The difference shows the importance of a blanket: a dense atmosphere of steam and carbon dioxide, or a solid lid, controlled the cooling.

## The first oceans

When the surface had cooled enough, steam condensed. One estimate of the early atmosphere gives $230\unit{^\circ C}$ and a pressure above $27$ atmospheres. Water boils at $230\unit{^\circ C}$ under about $28$ atmospheres, so a hot ocean could exist near those conditions. The word "boiling" from everyday life, tied to one atmosphere, misleads here. Where the water came from is debated: from gas released by the mantle, from water-rich bodies of the outer asteroid belt during accretion, or both. Comets are usually given a minor share.

## Zircons: the oldest witnesses

Zircon ($\mathrm{ZrSiO_4}$) crystallises in granite-like melts, resists weathering and heating, and accepts uranium but almost no lead. It is therefore the ideal clock for [uranium-lead dating](../stratigraphy-and-dating/uranium-lead-dating.md). At Jack Hills in Western Australia, old zircons sit as recycled grains in a younger sedimentary rock, now metamorphosed. The oldest gives $4404 \pm 8\unit{Ma}$.

What does that mean in the laboratory? The ratio of daughter to parent after a time $t$ is $e^{\lambda t} - 1$ (see the [decay law](../../nuclear-physics/decays/radioactive-decay-law.md)). For $^{238}\mathrm U$, with $\lambda = 1.551\times10^{-10}\unit{yr^{-1}}$,

$$
\frac{^{206}\mathrm{Pb}}{^{238}\mathrm U} = e^{0.683} - 1 = 0.98 .
$$

Almost one atom of $^{206}\mathrm{Pb}$ is present for each remaining $^{238}\mathrm U$. For the faster $^{235}\mathrm U$ the ratio is about $75$. When two clocks with different rates agree, the crystal has probably lost no lead.

Two conclusions follow. Some crust able to produce zircon existed about $160$ million years after the first solids. And some of these zircons are rich in $^{18}\mathrm O$, which is how rock behaves after reacting with liquid water at low temperature and then melting. Liquid water probably existed between $4.4$ and $4.0\unit{Ga}$.

## Open questions

- **Tectonics.** Did plates already move, or did convection work under one rigid lid? Zircon data have been read both ways.
- **Continents.** Some models give about a quarter of today's continental area by the end of the Hadean, others nearly the present volume.
- **Bombardment.** Lunar craters were taken to show a burst of impacts between about $4.1$ and $3.8\unit{Ga}$. It may instead be the tail of a steady decline.
- **Life.** Carbon in a zircon of $4.1\unit{Ga}$ has been proposed as biological. This is not confirmed.

## Common mistakes

- **"The Hadean was molten throughout."** Magma oceans were brief compared with $536$ million years, and water appeared early.
- **"The oldest rock gives the age of the Earth."** It gives a minimum. The age comes from meteorites and lead isotopes.
- **Confusing mineral and rock.** The $4404\unit{Ma}$ zircon is a crystal inside a much younger rock.
- **Generalising from one place.** Most Hadean zircons come from a single locality.

## Connections

The record of real rocks opens with [the Archean eon](archean-eon.md). The layered planet produced here is described in [Earth's internal structure](../../geophysics/solid-earth/earths-internal-structure.md), and the evidence from lunar samples in *origin of the Moon*.
