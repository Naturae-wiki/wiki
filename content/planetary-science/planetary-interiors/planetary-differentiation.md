---
id: planetary-science/planetary-interiors/planetary-differentiation
title: Planetary differentiation and core formation
summary: How heat from accretion, short-lived radioactive isotopes and impacts melted young planets and asteroids, letting dense iron sink to form cores, and how much energy that sinking itself released.
prerequisites: [planetary-science/planetary-interiors/bulk-density-and-planetary-composition]
tags: [planetary-science, planetary-interiors, geophysics]
aliases: [differenziazione planetaria, formazione del nucleo]
references:
  - title: "Earth as a Planet: The Global Perspective"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59825/index.cnxml
    license: CC-BY-4.0
    note: Checked the definition of differentiation, Earth's bulk density 5.5 and crust 3 g/cm3, mantle depth 2900 km and core diameter 7000 km.
  - title: "Formation of the Solar System"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59873/index.cnxml
    license: CC-BY-4.0
    note: Checked that impacts of accreting planetesimals heated protoplanets above the melting point of rock, so metals sank and silicates rose.
  - title: "Asteroids"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59866/index.cnxml
    license: CC-BY-4.0
    note: Checked that Vesta is about 500 km across with a basaltic crust whose lava ages are 4.4 to 4.5 billion years, and that M-type asteroids show early heating.
  - title: "Some Useful Constants for Astronomy"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59997/index.cnxml
    license: CC-BY-4.0
    note: Took G, the mass of the Earth and its equatorial radius for the energy calculations.
  - title: "Post-main sequence thermal evolution of planetesimals"
    author: Li, Bonsor, Shorttle
    url: https://arxiv.org/abs/2310.17057
    license: CC-BY-4.0
    note: Checked that melting and iron core formation in early planetesimals is attributed to short-lived radionuclides such as aluminium-26 and to impacts.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

A young rocky planet starts as a jumble of rock and metal grains glued together by gravity. If it gets hot enough for part of it to melt, the jumble can sort itself: dense liquid iron sinks towards the centre and lighter silicate rock floats above it. This sorting by density is differentiation, and its most important product is a metallic core. The picture to keep in mind is a pot of molten material in which heavy droplets rain downwards. Two questions follow: where the heat came from, and how we know that the sorting happened at all.

## What differentiation leaves behind

A differentiated body is layered by density: an iron-rich core, a silicate mantle and a crust of the lightest rocks. The Earth is the prototype. Seismic waves show a mantle that extends from the base of the crust to a depth of $2900\unit{km}$ and a metallic core about $7000\unit{km}$ across, liquid outside and solid in its innermost part. The simplest evidence for this does not need seismology at all. The Earth's bulk density, from its mass and radius, is $5.5\unit{g/cm^3}$, while the rocks at its surface have densities near $3\unit{g/cm^3}$. As the page on [bulk density and planetary composition](bulk-density-and-planetary-composition.md) explains, such a gap means denser material must be hidden at depth. Compression adds to the density at depth, but not enough by itself to close a gap that large.

Small bodies carry the same record. Iron meteorites are fragments of the metallic cores of asteroids that differentiated and were later broken apart. The asteroid Vesta, about $500\unit{km}$ across, has a basaltic surface, the product of melting its interior, and meteorites from it show lava ages of $4.4$ to $4.5$ billion years, very close to the age of the solar system described on the page on [radiometric dating](../solar-system-overview/radiometric-age-of-the-solar-system.md).

## Where the heat came from

Three sources can melt a young body: the energy of accretion, the energy of large impacts, and the decay of radioactive isotopes. Their importance depends strongly on size.

The energy of accretion is the gravitational binding energy released when the body is assembled from material that was initially far apart. For a uniform sphere of mass $M$ and radius $R$, bring in a shell of mass $\dd m = 4\pi r^2\rho\,\dd r$ onto a sphere of radius $r$ and mass $m = \tfrac43\pi r^3\rho$. The energy released is $Gm\,\dd m/r$, so

$$
E_\text{acc} = \int_0^R \frac{G}{r}\,\frac{4\pi r^3\rho}{3}\,4\pi r^2\rho\,\dd r = \frac{16\pi^2 G\rho^2}{3}\,\frac{R^5}{5} = \frac{3}{5}\frac{GM^2}{R}.
$$

Per unit mass this is $\tfrac35 GM/R = \tfrac{4\pi}{5}G\rho R^2$, which has units of $\mathrm{m^3\,kg^{-1}\,s^{-2}\cdot kg/m} = \mathrm{m^2/s^2} = \mathrm{J/kg}$. If all of it were kept as heat in material of specific heat capacity $c_p$, the mean temperature would rise by

$$
\Delta T_\text{acc} = \frac{4\pi G\rho R^2}{5\,c_p}.
$$

The key feature is the factor $R^2$. Accretion heat is overwhelming for a planet and negligible for a small asteroid, as the figure shows. Much of it is radiated away from the surface during growth, so the formula is an upper bound; heat is retained best when large impactors bury their energy deep inside, which is why giant impacts late in growth matter so much for melting planets.

![Upper bound on the mean warming from accretion energy against radius on logarithmic axes, for densities of 3000 and 5500 kg per cubic metre: a Vesta-sized body warms by only about 30 K while an Earth-sized body could warm by tens of thousands of kelvin.](../../../figures/planetary-science/planetary-interiors/accretion-heating.svg)

For small bodies the heat must come from elsewhere. The early solar system contained short-lived radioactive isotopes, aluminium-26 being the most important, which decayed away early in the solar system's history. A body that assembled early enough trapped these isotopes inside, and their decay released heat throughout its volume, independent of size. Because heat escapes by conduction through the surface over a time that grows as $R^2$, a body tens of kilometres or more across could not lose this heat fast enough and melted from within. Bodies that formed later, after the isotopes had decayed, stayed cool, which is why some meteorites are primitive and unmelted while others come from differentiated parents. The early lava ages of Vesta fit this picture of an intense, short-lived heat source.

## How the iron sinks

Melting a fraction of the rock is enough to start separation. Mixtures of iron and iron sulphide melt at lower temperatures than most silicate rock, and once a connected network of metallic liquid forms, it can percolate downwards between solid grains. In a more extensive melt, a magma ocean, dense iron droplets settle through the liquid silicate like rain and collect at its base. The collected iron layer is denser than the solid material beneath it, an unstable arrangement that ends with large blobs of metal sinking to the centre.

The sinking itself is a heat source. Moving dense material inwards lowers the gravitational potential energy of the planet, and the difference appears as heat. This can become a runaway: core formation releases energy that melts more material, which allows more iron to sink.

## Worked example: the energy of forming the Earth's core

How much energy did core formation release in the Earth? Compare two spheres with the same mass and radius, one uniform and one made of two uniform layers: a core of radius $3500\unit{km}$ (half the $7000\unit{km}$ diameter) and a mantle of density $4500\unit{kg/m^3}$, an assumed round value within the range of the real mantle. The core density then follows from the total mass. The code integrates $U = -\int G m(r)\,\dd m/r$ for each structure.

```python
import numpy as np
G, M, R, Rc = 6.674e-11, 5.974e24, 6.378e6, 3.5e6
rho_m = 4500.0                                   # assumed mean mantle density, kg/m^3
Vc, V = 4/3*np.pi*Rc**3, 4/3*np.pi*R**3
rho_c = (M - rho_m*(V - Vc)) / Vc               # core density that keeps the total mass
def U(rho_of_r, n=200000):
    r = np.linspace(R/n, R, n); dr = r[1] - r[0]
    dm = 4*np.pi*r**2*rho_of_r(r)*dr
    m = np.cumsum(dm)
    return -np.sum(G*m*dm/r)
U_hom = U(lambda r: np.full_like(r, M/V))
U_dif = U(lambda r: np.where(r < Rc, rho_c, rho_m))
dE = U_hom - U_dif
print(f"core density {rho_c:.0f} kg/m^3")
print(f"U uniform {U_hom:.3e} J, formula {-0.6*G*M**2/R:.3e} J")
print(f"energy released {dE:.2e} J = {dE/M:.2e} J/kg")
print(f"warming at 1000 J/(kg K): {dE/M/1000:.0f} K")
```

```output
core density 10533 kg/m^3
U uniform -2.241e+32 J, formula -2.241e+32 J
energy released 1.77e+31 J = 2.96e+06 J/kg
warming at 1000 J/(kg K): 2960 K
```

The second line is a check of the integration: for the uniform sphere it reproduces $-\tfrac35 GM^2/R$. Separating the core releases about $1.8\times10^{31}\unit{J}$, or $3\times10^{6}\unit{J/kg}$. With a specific heat of $1000\unit{J/(kg\,K)}$, a round value assumed for rock, that is enough to warm the whole planet by roughly $3000\unit{K}$. The model is crude (real densities grow continuously with depth because of compression), but the scale is robust: forming the Earth's core released enough heat to melt a large part of the planet. It is about $8\,\%$ of the total accretion energy, $2.2\times10^{32}\unit{J}$.

## Limiting cases and checks

If the mantle density is raised until it equals the mean density, the core density falls to the same value and the energy released goes to zero, as it must when there is nothing to separate. In the size dependence, the $R^2$ law gives a Vesta-sized body with $R = 250\unit{km}$ and $\rho = 3000\unit{kg/m^3}$ an accretion warming of only about $30\unit{K}$, while the Earth's value is about $3.7\times10^{4}\unit{K}$. A process that melts both must therefore have different causes in the two cases, which is exactly the division between accretion and impacts for planets and radioactive decay for small early bodies.

## Common misconceptions

Differentiation does not require the whole planet to melt; partial melting and percolation can separate metal from rock. Nor is differentiation the same as having a hot interior today. A body can have differentiated early and cooled since, while a large body can stay hot without further sorting. Finally, a dense core is not proof of differentiation by itself: compression raises density at depth even in a body of uniform composition. The evidence that settles the question comes from comparing bulk and surface densities with what compression alone can produce, from the moment of inertia, and from meteorites.

## Connections

The amount of iron and its depth are measured from outside through gravity data, the subject of *The moment of inertia factor as a probe of interiors*, and by seismology, discussed in *Planetary seismology on the Moon and Mars*. The heat left over from accretion and core formation, added to long-lived radioactivity, starts the long cooling described in *Planetary heat budgets and thermal evolution*. Liquid iron cores that keep convecting can generate magnetic fields, and the timing of differentiation in small bodies ties into the broader story of [planet formation](../../astrophysics/planetary-systems-and-exoplanets/planet-formation.md).
