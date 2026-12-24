---
id: geophysics/solid-earth/earths-internal-structure
title: "Earth's internal structure"
summary: "The layered division of Earth into crust, mantle, outer core and inner core, inferred from geophysical data."
prerequisites: []
tags: [geophysics, solid-earth, earth-structure, seismology, density]
aliases: [struttura interna della Terra]
references:
  - title: "Internal structure of Earth"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Internal_structure_of_Earth"
    license: "CC-BY-SA-4.0"
    note: "Mean radius 6371 km, crust 5-70 km, mantle to 2890 km, inner core radius about 1220 km, mean density 5.515 g/cm3, Lehmann 1936, volume shares."
  - title: "Shadow zone"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Shadow_zone"
    license: "CC-BY-SA-4.0"
    note: "P-wave shadow 104-140 degrees, no direct S waves beyond 104 degrees, Oldham 1906 and Gutenberg 1913."
  - title: "Moment of inertia factor"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Moment_of_inertia_factor"
    license: "CC-BY-SA-4.0"
    note: "Earth's value 0.3307, uniform sphere 0.4, values below 0.4 mean density rising with depth."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Nobody has ever seen the inside of the Earth. The deepest hole ever drilled reaches about $12\unit{km}$, less than $0.2\,\%$ of the way to the centre. Almost everything we know about the interior below that comes from indirect evidence: how much the planet weighs, how it spins, and above all how the waves from earthquakes travel through it. Put together, these measurements give a clear picture of a planet built in shells, like an onion: a thin rocky **crust**, a thick solid but slowly flowing **mantle**, a liquid iron **outer core**, and a solid iron **inner core**. This page describes those layers and shows how physics, starting from a few numbers anyone can check, forces this structure on us.

## The layers

The Earth's mean radius is $R = 6371\unit{km}$. Measured as depth below the surface, the main boundaries are:

| Layer | Depth range | State | Typical density |
|---|---|---|---|
| crust | surface to $5$–$70\unit{km}$ | solid rock | about $2.7$–$3.0\unit{g/cm^3}$ |
| mantle | crust to $2890\unit{km}$ | solid rock, creeping slowly | about $3.4$ rising to $5.6\unit{g/cm^3}$ |
| outer core | $2890$ to $5150\unit{km}$ | liquid, mostly iron and nickel | about $9.9$ to $12.2\unit{g/cm^3}$ |
| inner core | $5150\unit{km}$ to the centre | solid, mostly iron and nickel | about $12.8$ to $13.1\unit{g/cm^3}$ |

The crust is thin under the oceans (about $5$ to $10\unit{km}$) and thick under continents, up to about $70\unit{km}$ beneath high mountains. Its base is the **Mohorovičić discontinuity**, or Moho, where seismic waves suddenly speed up. The boundary between mantle and core is called the core–mantle boundary, and the one between outer and inner core the inner-core boundary. By volume the mantle is by far the largest part, about $84\,\%$ of the planet, while the outer core is about $16\,\%$ and the inner core under $1\,\%$.

![Left: half of a cross-section through the Earth, to scale, with boundary depths in kilometres; the crust is too thin to show except as the outline. Right: approximate density against depth, after the Preliminary Reference Earth Model, with the mean density $5.51\unit{g/cm^3}$ dashed.](../../../figures/geophysics/solid-earth/earth-layers-density.svg)

The density values in the table and figure are rounded from the standard one-dimensional reference model of the Earth, built in 1981 from thousands of seismic observations. They are averages around the globe at each depth; the real Earth varies a little from place to place.

## Evidence one: the planet is denser than its rocks

[Newton's law of gravitation](../../mechanics/gravitation-and-central-forces/universal-gravitation.md) relates the acceleration of free fall at the surface to the Earth's mass $M$. By the [shell theorem](../../mechanics/gravitation-and-central-forces/shell-theorem.md), a spherically layered Earth attracts an outside body as if all its mass sat at the centre, so

$$
g = \frac{GM}{R^2} \quad\Rightarrow\quad M = \frac{gR^2}{G}
$$

where $G = 6.674\times10^{-11}\unit{m^3\,kg^{-1}\,s^{-2}}$ is the gravitational constant. Dividing by the volume $\tfrac43\pi R^3$ gives the mean density

$$
\bar\rho = \frac{M}{\tfrac43\pi R^3} = \frac{3g}{4\pi G R}
$$

With $g = 9.82\unit{m/s^2}$ (gravity alone, without the small effect of rotation) and $R = 6.371\times10^6\unit{m}$, this gives $M = 5.97\times10^{24}\unit{kg}$ and $\bar\rho = 5.51\times10^3\unit{kg/m^3}$. Dimensional check: $(\mathrm{m/s^2}) / (\mathrm{m^3\,kg^{-1}\,s^{-2}}\cdot\mathrm{m}) = \mathrm{kg/m^3}$, as a density must be.

Surface rocks have densities of only $2.7$ to $3.0\unit{g/cm^3}$, half the mean. So the interior must contain much denser material. Pressure makes deep rock denser, but not enough: even at the base of the mantle it reaches only about $5.6\unit{g/cm^3}$, barely the mean. So something heavier, and iron is the obvious candidate, must sit at depth. Iron meteorites, thought to be fragments of the cores of broken small planets, support the idea.

## Evidence two: how the Earth spins

Mass concentrated near the centre makes a body easier to spin. This is measured by the **moment of inertia factor** $C/(MR^2)$, where $C$ is the [moment of inertia](../../mechanics/rigid-body/moment-of-inertia.md) about the rotation axis. A uniform sphere has $C/(MR^2) = 2/5 = 0.4$. The Earth's value, found from the slow wobble of its axis (precession) and satellite orbits, is $0.3307$. A value below $0.4$ means density increases towards the centre.

**Worked example: a two-layer Earth.** Model the Earth as a core of radius $r_c = 3480\unit{km}$ and uniform density $\rho_c$, inside a mantle of uniform density $\rho_m = 4.5\unit{g/cm^3}$. Write $x = r_c/R = 0.546$, so $x^3 = 0.163$ and $x^5 = 0.0486$. The mass must give the right mean density:

$$
\bar\rho = \rho_c x^3 + \rho_m (1 - x^3)
\quad\Rightarrow\quad
\rho_c = \frac{\bar\rho - \rho_m(1-x^3)}{x^3} = \frac{5.51 - 4.5\times0.837}{0.163} \approx 10.7\unit{g/cm^3}
$$

The core needed is about $2.4$ times as dense as the mantle, close to the reference model. It holds about $32\,\%$ of the Earth's mass in $16\,\%$ of its volume. Now test this model against the spin. A uniform sphere of density $\rho$ and radius $r$ has moment of inertia $\tfrac{8\pi}{15}\rho r^5$, so for two layers

$$
\frac{C}{MR^2} = \frac25\,\frac{\rho_c x^5 + \rho_m(1-x^5)}{\bar\rho} = 0.4\times\frac{10.7\times0.0486 + 4.5\times0.951}{5.51} \approx 0.348
$$

## Checks and what they tell us

The two-layer answer, $0.348$, lies between the uniform sphere ($0.4$) and the measured $0.3307$. Two limits make sense: if $\rho_c = \rho_m$ the formula gives back $0.4$, and the more mass is pushed into the core, the smaller the factor. Since $4.5\unit{g/cm^3}$ is close to the mantle's true average, the fact that the real Earth sits lower still says that density also rises *within* the mantle and core, because the enormous pressure at depth compresses the rock and iron. The figure shows exactly this: steady increases inside each layer, plus jumps at the boundaries.

## Evidence three: earthquake waves

Earthquakes send out two kinds of body waves: compressional P waves, which travel through solids and liquids, and shear S waves, which travel only through solids because a liquid cannot resist shear. Their speeds depend on the material, so their paths bend and reflect at every boundary.

Stations more than about $104°$ of arc from an earthquake receive no direct S waves. Richard Oldham inferred a central core in 1906 from waves that arrived late at distant stations, and Beno Gutenberg placed its boundary near $2900\unit{km}$ depth in 1913. The simplest explanation is a liquid outer core that blocks S waves. P waves do cross the core, but they slow down sharply on entering it and are bent so strongly that there is a P-wave shadow between about $104°$ and $140°$. In 1936 Inge Lehmann found weak P waves arriving inside this shadow and explained them by reflection from a distinct inner core, which was later recognised to be solid.

A liquid, electrically conducting outer core also explains the Earth's magnetic field, which is generated by the flow of molten iron.

## Common mistakes

- **Thinking the mantle is molten.** It is solid rock. Over millions of years it creeps like very stiff putty, which is what drives plate motion, but S waves cross it, so it is not liquid. Magma forms only in small pockets near the surface.
- **Imagining the inner core is solid because it is cold.** It is the hottest part of the planet. It is solid because the pressure there raises the melting point of iron above the actual temperature.
- **Confusing composition with mechanics.** Crust, mantle and core are layers of different material. Geologists also divide the outer Earth by strength: the rigid **lithosphere** (crust plus uppermost mantle, about $100\unit{km}$) rides on the weaker **asthenosphere**. These two schemes do not share boundaries.
- **Taking the layers as perfectly sharp and uniform.** The boundaries have structure, and the crust and upper mantle vary strongly from place to place. The table is a one-dimensional average.

## Connections

This page needs no prerequisites; it borrows the law of gravitation and the moment of inertia from mechanics. Later pages build on it: *seismic waves* develops the wave physics behind the shadow zones and the Moho, *gravimetry* turns small variations of $g$ into maps of density below the surface, and *geomagnetism* explains how the liquid outer core generates the magnetic field.
