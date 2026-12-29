---
id: geology/tectonics-and-mountain-building/continental-crust-and-cratons
title: "Continental crust and cratons"
summary: "Composition and growth of continental crust, ancient stable cratons and shields, and their deep lithospheric keels."
prerequisites: [geology/tectonics-and-mountain-building/isostasy]
tags: [tectonics, continental-crust, cratons, lithosphere, geotherm]
aliases: [crosta continentale, cratoni, scudi continentali]
references:
  - title: "Continental crust"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Continental_crust
    license: CC-BY-SA-4.0
    note: "Checked: silica content, density, thickness, 41% of surface, 7 billion cubic km, growth estimates, steady-state view, oldest rocks, Zealandia."
  - title: "Craton"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Craton
    license: CC-BY-SA-4.0
    note: "Checked: definitions, shield and platform, Kober 1921, root depths, Jordan's 1978 model of melt extraction, dry olivine, rival models, diamond ages."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The rocks of the ocean floor are almost all younger than 200 million years. On land one can stand on rock twenty times older. The oceans renew their floor and the continents keep theirs, because continental crust is light and floats. In the middle of most continents lie regions that have hardly been deformed for a billion years or more: the **cratons**, from a Greek word for strength. Being light explains why the crust is not swallowed. It does not explain why cratons are not torn apart. For that one must look below the crust, at a cold root that reaches far into the mantle.

## What continental crust is made of

Continental crust underlies the continents and their shallow shelves. It covers about $41\%$ of the Earth's surface, more than the dry land; the continent of Zealandia is $94\%$ under water. It is $25$ to $70\unit{km}$ thick, against $7$ to $10\unit{km}$ under the oceans.

Its average composition is intermediate, with about $60.6\%$ of $\mathrm{SiO_2}$ by weight. That is close to andesite and between granite and basalt. The upper part is richer in silica (*felsic*), the lower part richer in magnesium and iron (*mafic*), and much of the deep crust is metamorphic. Its mean density is about $2830\unit{kg/m^3}$, against about $2900$ for oceanic crust and $3300$ for the mantle. By [isostasy](isostasy.md) the thick, light crust stands high.

**How much is there?** The surface of the Earth is $5.1\times10^8\unit{km^2}$, so the crust covers $0.41\times5.1\times10^8 = 2.1\times10^8\unit{km^2}$. With a mean thickness of $35\unit{km}$ this gives $7.3\times10^9\unit{km^3}$, in agreement with the usual figure of about 7 billion. Its mass is about $2.0\times10^{22}\unit{kg}$, a third of one per cent of the mass of the Earth.

## Making crust, and how fast

Melting the mantle gives basalt, not andesite. Continental crust therefore needs further steps. Basaltic magma [differentiates](../igneous-rocks-and-volcanism/magmatic-differentiation.md) by leaving crystals behind, or older crust is melted again and mixed in. Today most of this happens in [volcanic arcs](volcanic-arcs-and-back-arc-basins.md). Arcs and oceanic plateaus can also be welded onto a continent's edge.

Crust is lost too. Erosion sends sediment to the trenches, subduction scrapes the overriding plate from below, and dense lower crust can peel off and sink. The *net* growth is the difference, and its history is disputed. Three views, in per cent of the present volume:

| Age / Ga | View A | View B | Steady state |
|---|---|---|---|
| 3.7 | | below 10 | about 100 |
| 3.0 | 20 | 25 | about 100 |
| 2.6 | | 60 | about 100 |
| 2.5 | 80 | | about 100 |

In view A, $60\%$ of $7\times10^9\unit{km^3}$ was added in 500 million years, a net rate of $8.4\unit{km^3}$ per year. The last $20\%$ took 2500 million years, or $0.56\unit{km^3}$ per year, 15 times less. View B gives $6.1\unit{km^3}$ per year between $3.0$ and $2.6\ \mathrm{Ga}$ and $1.1$ since.

The steady-state view holds that the volume was reached early and that recycling has balanced production ever since. The ages of surviving rocks would then show what was *preserved*, not what was made. It is a minority view, but its warning applies to every curve: an age distribution mixes production with survival.

![Left: three published views of the volume of continental crust through time. Points are the quoted values and straight lines only join them; the first point of A means little evidence of older crust, and the first point of B is an upper limit. Right: calculated steady temperatures for a craton (solid) and a younger belt (dashed), with the values assumed in the text. Dots mark where 1300 °C is reached, taken as the base of the lithosphere](../../../figures/geology/tectonics-and-mountain-building/crust-growth-and-craton-geotherm.svg)

## Cratons, shields and platforms

A craton is a large, coherent piece of continent that has been stable for a very long time and is little deformed except perhaps at its margins. Leopold Kober introduced the idea in 1921, with *Kratogen* for stable regions and *orogen* for mountain belts.

- Where the old igneous and metamorphic basement is exposed, the region is a **shield**, such as the Baltic Shield.
- Where a thin cover of younger, nearly flat sediment hides the basement, it is a **platform**.

Both words describe the surface. A craton can include both. Examples are the Superior craton in Canada, Kaapvaal in South Africa and Dharwar in India. Most cratons formed in the [Archean](../earth-history/archean-eon.md) and some in the Proterozoic. The oldest intact crustal rock known, the Acasta Gneiss of Canada, is about $4.0\ \mathrm{Ga}$ old. Archean rocks make up only about $3\%$ of the whole surface, which is $3/41 = 7\%$ of the area of continental crust.

Long stability lets erosion finish its work. Parts of the Yilgarn craton in Australia and of the Baltic Shield were already low and flat in the Proterozoic.

## Cold roots

Earthquake waves travel unusually fast through the mantle beneath cratons, which indicates cold rock. The lithosphere there is about $150$ to $300\unit{km}$ thick, against less than $100\unit{km}$ for most mature ocean floor.

**A model.** Let heat flow upwards by [conduction](../../thermodynamics/temperature-and-heat/thermal-conduction.md), with conductivity $k = 3\unit{W/(m\,K)}$. Let radioactive elements produce $A = 1.25\unit{\mu W/m^3}$ in the upper $D = 20\unit{km}$, and let a flux $q_m$ enter from the mantle. In a steady state the temperature below $D$, for a surface at $0\unit{^\circ C}$, is

$$
T(z) = \frac{q_m z}{k} + \frac{AD^2}{2k}.
$$

The second term is $83\unit{K}$. Take the base of the lithosphere at $1300\unit{^\circ C}$. For a craton assume $q_m = 15\unit{mW/m^2}$, so that $40\unit{mW/m^2}$ leaves the surface. The base lies at $z = (1300-83)\times3/0.015 = 2.43\times10^5\unit{m}$, or $243\unit{km}$. For a younger belt with $q_m = 40\unit{mW/m^2}$ it lies at $91\unit{km}$. A small difference in deep heat flux makes a large difference in thickness.

**The puzzle.** Between $40$ and $243\unit{km}$ this craton is on average $420\unit{K}$ colder than the rock at the same depth beneath the younger belt. With a thermal expansion coefficient of $3\times10^{-5}\unit{K^{-1}}$ it should be $1.3\%$ denser, about $40\unit{kg/m^3}$. Such a root ought to drag the continent down or drip off.

**The usual answer** goes back to Thomas Jordan in 1978. The root is not ordinary mantle. A large share of it, perhaps $30$ to $40\%$, was once extracted as magma. The melt took iron and other heavy components with it. The solid left behind is richer in magnesium and lighter, and this roughly cancels the effect of the cold. Melting also removed water, which makes the mineral olivine much stiffer. The root is thus light enough not to sink and stiff enough not to be swept away.

How the roots became so thick is not settled. Proposals include repeated squeezing in collisions, the residue of a hot mantle plume, slabs of ocean plate stacked beneath the continent, and giant meteorite impacts. Seismic images and mantle fragments favour the first and third over a plume, other chemical evidence points to plumes, and several processes may have worked together.

## How we know

*Xenoliths* are pieces of mantle torn off and carried up by magma. Their minerals record pressure and temperature, which give points on the real geotherm, and their composition shows the loss of melt. Diamonds come from craton roots and are mostly more than 2 billion years old, often more than 3, so thick cold roots existed then. Seismic waves map the present shape of the roots.

## Common mistakes and limits

- **"Craton" is not a synonym for "shield".** A shield is a craton's exposed part.
- **Old does not mean unchanged.** Cratons have been heated, intruded by magma and flooded by shallow seas.
- **A root is not a mountain root.** Under mountains the *crust* is thick. Under a craton it is the cold *mantle* part of the lithosphere.
- **The geotherm is a steady one.** Heat needs a time of order $z^2/\kappa$ to cross the plate. For $243\unit{km}$ and $\kappa = 10^{-6}\unit{m^2/s}$ this is 1.9 billion years, so roots may still remember an older state.
- **The heat fluxes are assumed.** They are plausible round values, not data for one craton.

## Connections

Cratons are the old cores around which belts of [continental collision](continental-collision.md) are added, and the [supercontinent cycle](supercontinent-cycle.md) moves them about. The first crust-forming magmas are described in the [Archean eon](../earth-history/archean-eon.md).
