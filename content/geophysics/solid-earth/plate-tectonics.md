---
id: geophysics/solid-earth/plate-tectonics
title: "Plate tectonics"
summary: "The movement of lithospheric plates and the resulting earthquakes, volcanism and mountain building."
prerequisites: [geophysics/solid-earth/earthquake-seismology]
tags: [geophysics, solid-earth, plate-tectonics, lithosphere, subduction, seafloor-spreading]
aliases: [tettonica delle placche, tettonica a zolle]
references:
  - title: "Plate tectonics"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Plate_tectonics"
    license: "CC-BY-SA-4.0"
    note: "Seven or eight major plates, oceanic lithosphere about 100 km, speeds up to 10 cm/yr or more, Wegener 1912, Vine, Matthews and Morley 1963, slab pull as the greatest driving force."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---
Mark every earthquake of the last few decades on a world map and a striking pattern appears. The dots do not cover the globe. They line up in narrow belts that enclose large, quiet areas. The quiet areas are the **plates**: pieces of the Earth's stiff outer shell that move as nearly rigid bodies, a few centimetres a year, about as fast as fingernails grow. The belts are their edges, where the relative motion is taken up by faults, volcanoes and mountains.

This idea organizes almost all of geology. It explains why South America and Africa fit together, why the ocean floor is young while the continents are old, why deep earthquakes occur only near certain ocean trenches and volcanic arcs, and why the Himalaya are high. This page describes the plates, shows how to compute their motion, and explains what drives them.

## What a plate is

The layers called crust and mantle in [Earth's internal structure](earths-internal-structure.md) differ in composition. Plates are defined by something else: **strength**. Rock near the surface is cold and stiff. Deeper down, at around $1300\,°\mathrm C$, mantle rock is still solid but creeps under small stresses over long times. The strong outer shell is the **lithosphere**, which contains the crust and the coldest part of the mantle; the weaker layer beneath, over which it slides, is the **asthenosphere**. The lithosphere is about $100\unit{km}$ thick under old oceans, much less near ocean ridges, and thicker still under old continents.

It is broken into seven or eight large plates and many small ones. A plate can carry both ocean and continent: the South American plate reaches from the middle of the Atlantic to the Andes. Continents do not plough through the ocean floor; they ride on plates.

## Rigid motion on a sphere

A theorem of Euler says that any displacement of a rigid body with one point fixed is a rotation about an axis through that point. A plate moving over the surface keeps its distance from the Earth's centre, so its motion at any moment is a rotation about an axis through the centre. The axis meets the surface at two points, the **Euler poles**. If $\vec\omega$ is the angular velocity (its direction along the axis, by the right-hand rule) and $\vec r$ the position of a point relative to the Earth's centre, then, as for any [rigid body](../../mechanics/rigid-body/rigid-body-kinematics.md),

$$
\vec v = \vec\omega\times\vec r, \qquad v = \omega R\sin\Delta ,
$$

where $R = 6371\unit{km}$ is the Earth's radius and $\Delta$ the angle between the axis and $\vec r$, that is, the angular distance from the pole. Three consequences follow.

- The speed is not the same all along a boundary: it is zero at the pole and largest $90°$ away from it.
- Velocities are tangent to circles centred on the pole. Faults along which two plates slide past each other must follow such circles, and this is how poles were first located.
- Relative angular velocities add as vectors: $\vec\omega_{AC} = \vec\omega_{AB} + \vec\omega_{BC}$ for plates $A$, $B$, $C$, so motions round the whole globe must close.

**Example: California.** In a widely used global model the Pacific plate turns relative to the North American plate about a pole at $48.7°$ N, $78.2°$ W, at $0.75°$ per million years, clockwise seen from above the pole. Take a point on the San Andreas fault at $36°$ N, $120.5°$ W. The spherical law of cosines, with a longitude difference of $42.3°$, gives

$$
\cos\Delta = \sin48.7°\sin36° + \cos48.7°\cos36°\cos42.3° = 0.837, \qquad \Delta = 33.2° .
$$

With $\omega = 0.75°/\mathrm{Myr} = 0.0131\unit{rad/Myr}$,

$$
v = 0.0131\unit{Myr^{-1}}\times6371\unit{km}\times\sin33.2° = 46\unit{km/Myr} = 46\unit{mm/yr}.
$$

(One kilometre per million years is one millimetre per year.) The direction of $\vec\omega\times\vec r$ comes out $36°$ west of north, nearly along the fault there. The Pacific side slides north-westwards past the continent.

![Left: a plate rotating about its Euler pole; arrows show the velocity, tangent to circles around the pole and growing with distance from it. Right: schematic section, not to scale. At the ridge hot mantle rises and new plate forms; it cools and thickens as it moves away and finally sinks at a trench. Crosses are earthquakes: shallow at the ridge, along the top of the slab to great depth in the subduction zone.](../../../figures/geophysics/solid-earth/euler-pole-and-plate-boundaries.svg)

## Three kinds of boundary

The relative velocity across a boundary decides what happens there, and the [focal mechanisms](earthquake-seismology.md) of the earthquakes confirm it.

**Divergent.** Plates move apart, usually at a **mid-ocean ridge**. Hot mantle rises to fill the gap. As the pressure on it falls it begins to melt, although it is not heated: the melting temperature of rock decreases with decreasing pressure. The melt forms new oceanic crust. Earthquakes are shallow, on normal faults, and moderate in size.

**Convergent.** Plates approach each other. If one carries old, cold ocean floor, it bends down and sinks into the mantle: this is **subduction**, marked by a deep trench. Earthquakes follow the sinking slab in an inclined band, the **Wadati-Benioff zone**, down to almost $700\unit{km}$. Where the slab reaches roughly $100\unit{km}$ depth, water released from its minerals lowers the melting temperature of the mantle above it, and a line of volcanoes grows on the overriding plate. The locked contact between the plates produces the greatest earthquakes, by thrust faulting. If both plates carry continents, neither sinks easily, because continental crust is too light. The crust is squeezed and thickened instead, and mountains rise, as in the Himalaya, where India has been pushing into Asia for some $50$ million years.

**Transform.** Plates slide past each other on strike-slip faults, and plate is neither made nor destroyed. Examples are the San Andreas fault and the many faults that offset the ocean ridges.

**Example: how large an earthquake?** Suppose a subduction contact $1000\unit{km}$ long and $100\unit{km}$ wide is completely locked while the plates converge at $80\unit{mm/yr}$. After a century the missing slip is $8\unit{m}$. If one earthquake releases it all, with a shear modulus of $40\unit{GPa}$, the seismic moment is $M_0 = \mu AD = 4\times10^{10}\times10^{11}\times8 = 3.2\times10^{22}\unit{N\,m}$, so $M_w = \tfrac23(22.5 - 9.1) = 8.9$. Plate motion sets the average budget of slip. It does not say when, or in how many events, the budget will be spent.

## Evidence from the ocean floor

Alfred Wegener argued for the drift of the continents from 1912 on, using the fit of coastlines, rocks and fossils, but he had no convincing mechanism. The decisive evidence came from the sea floor in the 1960s. New crust at a ridge is magnetized along the Earth's field as it cools, and that field has reversed many times. Fred Vine and Drummond Matthews, and independently Lawrence Morley, realized in 1963 that the crust should therefore carry stripes of alternating magnetization, symmetric about the ridge. The stripes are there. Since the last reversal took place about $0.78$ million years ago, a stripe reaching $20\unit{km}$ from the ridge axis means that this side moves away at $20\unit{km}/0.78\unit{Myr} \approx 26\unit{mm/yr}$, and that the ridge opens at twice that rate if spreading is symmetric.

The global numbers agree. Ridges about $65\,000\unit{km}$ long, opening at $50\unit{mm/yr}$ on average, make $3.3\unit{km^2}$ of new floor a year. The oceanic floor covers about $3\times10^8\unit{km^2}$, so it is replaced in about $10^8$ years. Ocean floor older than $200$ million years is in fact extremely rare, whereas continental rocks can be billions of years old. Today satellite positioning measures the motion of the plates directly, with results close to the average over the last few million years.

## Cooling plates and what drives them

Away from the ridge the plate loses heat through the sea floor and thickens. In time $t$ heat diffuses over a distance of order $\sqrt{\kappa t}$, where $\kappa \approx 10^{-6}\unit{m^2/s}$ is the thermal diffusivity of rock (see the [heat equation](../../differential-equations/partial-differential-equations/heat-equation.md)). For a half-space at temperature $T_m$ whose surface is suddenly kept at $T_0$, the temperature at depth $z$ is

$$
T = T_m - (T_m - T_0)\,\operatorname{erfc}\!\left(\frac{z}{2\sqrt{\kappa t}}\right).
$$

Taking the base of the plate where $90\%$ of the temperature difference is reached ($\operatorname{erfc} = 0.1$) gives a thickness $2.32\sqrt{\kappa t}$: $41\unit{km}$ after $10$ million years and $92\unit{km}$ after $50$. Beyond about $80$ million years real plates thicken more slowly than this.

Cold rock is dense. With thermal expansion coefficient $\alpha$, the excess mass per unit area of the plate is

$$
m = \rho\alpha\int_0^\infty (T_m - T)\,\dd z = \rho\alpha(T_m - T_0)\,2\sqrt{\frac{\kappa t}{\pi}} ,
$$

because $\int_0^\infty\operatorname{erfc}(u)\,\dd u = 1/\sqrt\pi$. With $\rho = 3300\unit{kg/m^3}$, $\alpha = 3\times10^{-5}\unit{K^{-1}}$, $T_m - T_0 = 1300\unit{K}$ and $t = 80\unit{Myr}$, $m = 7.3\times10^6\unit{kg/m^2}$. A slab hanging to a vertical depth $H$ then pulls the plate along its own direction with a force per metre of trench

$$
F = m\,g\,H = 7.3\times10^6\times9.8\times6\times10^5 \approx 4\times10^{13}\unit{N/m}
$$

for $H = 600\unit{km}$. (The dip angle cancels: a gently dipping slab is longer, but a smaller part of its weight acts along it.) This is an upper estimate, since it neglects the warming of the slab, and most of the force is balanced by the resistance of the mantle. Even so, **slab pull** is about ten times larger than **ridge push**, the tendency of the plate to slide off the high ridge. This fits the observation that plates with long subducting edges, such as the Pacific plate, are the fastest. Plates are therefore not passive rafts on a flowing mantle: they are the cold upper layer of the convection itself.

## Checks

- **Dimensions.** $\rho\alpha\,\Delta T\sqrt{\kappa t}$ is $(\mathrm{kg/m^3})\,\mathrm m = \mathrm{kg/m^2}$, and $mgH$ is $\mathrm{N/m}$.
- **At the pole.** For $\Delta\to0$ the speed vanishes: the plate only turns on the spot.
- **New plate.** For $t\to0$ thickness and excess mass vanish; a plate just formed does not sink.

## Common mistakes

- **"Plates float on liquid magma."** The mantle is solid, as the S waves crossing it show. It creeps over millions of years; only small amounts melt.
- **Equating plates with continents, or lithosphere with crust.** A plate includes mantle rock and often ocean floor.
- **Quoting one speed for a plate.** Speeds are relative to another plate or a chosen frame, and vary with distance from the pole.
- **Expecting everything at the edges.** Hawaii's volcanoes lie in the middle of a plate, and wide regions such as Tibet deform internally. Rigid plates are a very good first approximation, not an exact law.

## Connections

The page combines the layers of [Earth's internal structure](earths-internal-structure.md) with the source physics of [earthquake seismology](earthquake-seismology.md). The magnetic stripes depend on the reversals studied in *geomagnetism*, and trenches and mountain roots leave clear signals in [gravimetry](gravimetry.md).
