---
id: meteorology/applied-meteorology/air-pollution-meteorology
title: "Air pollution meteorology"
summary: "How inversions, mixing height and wind control pollutant dispersion, Gaussian plume models and smog episodes."
prerequisites: [meteorology/atmosphere/atmospheric-boundary-layer, environmental-chemistry/atmosphere-and-climate/photochemical-smog]
tags: [air-pollution, temperature-inversion, mixing-height, gaussian-plume, smog]
aliases: ["meteorologia dell'inquinamento atmosferico", "dispersione degli inquinanti", "inversione termica"]
references:
  - title: "Atmospheric dispersion modeling"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Atmospheric_dispersion_modeling
    license: CC-BY-SA-4.0
    note: "Checked: mixing layer, Gaussian plume equation with reflections, coefficients of sigma_y and sigma_z for classes A-F, plume rise, Sutton 1947."
  - title: "Inversion (meteorology)"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Inversion_(meteorology)
    license: CC-BY-SA-4.0
    note: "Checked: radiation, marine and subsidence inversions, role of valleys, London 1952 with an estimated 10,000 to 12,000 deaths."
  - title: "Smog"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Smog
    license: CC-BY-SA-4.0
    note: "Checked: winter and summer smog, setting of Los Angeles, London 1952 (about 4,000 deaths in four days, 8,000 later), Donora 1948."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A city emits much the same amount of exhaust on a clean day as on a filthy one. What changes from day to day is mostly the volume of air into which the exhaust is mixed. Think of a drop of ink stirred into a glass or into a bathtub. The bottom of the tub is the ground, its depth is set by how high the air can mix, and the wind keeps changing the water. Air pollution meteorology studies the depth, the stirring and the wind.

## What limits the mixing: stability and inversions

Turbulence near the ground carries pollutants upwards through the [atmospheric boundary layer](../atmosphere/atmospheric-boundary-layer.md). Whether it can depends on how temperature varies with height. A dry parcel that rises cools by $9.8\unit{K/km}$. If the air around it cools more slowly with height, the parcel becomes colder and heavier than its surroundings and sinks back: the layer is stable, and vertical mixing is weak ([stability and convection](../clouds-and-precipitation/atmospheric-stability-and-convection.md)).

A **temperature inversion** is a layer in which temperature *increases* with height. It is strongly stable and acts as a lid. The main ways to form one are:

- **Radiation inversion.** On clear, calm nights the ground loses heat by infrared radiation and cools the air from below. The inversion begins at the ground, and is common over land in winter.
- **Subsidence inversion.** In [anticyclones](../weather-systems/anticyclones-and-blocking.md) air sinks slowly over a wide area and warms by compression. Turbulent air near the ground does not take part, so a warm layer lies above it.
- **Advection.** Warm air flows over cold air, as near a warm front, or over cold water.

The **mixing height** $h$ is the depth of the layer, starting at the ground, through which pollutants are stirred. On a sunny day it is typically 1 to $2\unit{km}$, limited by an inversion aloft. On a clear night it may be a few hundred metres or less.

**How the sun raises the lid.** Suppose that at dawn potential temperature increases with height at the rate $\gamma$. A heat flux $F$ from the ground, acting for a time $t$, warms a layer until it is well mixed up to $h$. The heat needed is that of the triangle between the old profile and the new one:

$$
Ft = \tfrac12\rho c_p\gamma h^2 \quad\Rightarrow\quad h = \sqrt{\frac{2Ft}{\rho c_p\gamma}} .
$$

With $F = 200\unit{W/m^2}$, $\gamma = 0.01\unit{K/m}$, $\rho = 1.2\unit{kg/m^3}$ and $c_p = 1005\unit{J/(kg\,K)}$, $h$ is about $490\unit{m}$ after two hours and $690\unit{m}$ after four. The square root says that growth is fast at first and then slows. In winter, or under fog, $F$ is small and the lid may stay low all day.

## The box model of a city

Treat a city as a box of length $W$ along the wind and height $h$, with clean wind of speed $u$ entering on one side. Let $q$ be the emission per unit area and time, and $C$ the concentration, assumed uniform in the box. For each metre of width,

$$
Wh\frac{\dd C}{\dd t} = qW - uhC .
$$

The solution starting from clean air is

$$
C = \frac{qW}{uh}\left(1 - e^{-t/\tau}\right),\qquad \tau = \frac Wu .
$$

The product $uh$, in $\mathrm{m^2/s}$, is the **ventilation**. The steady concentration is inversely proportional to it. *Check:* $qW/(uh)$ has units $\mathrm{(kg\,m^{-2}s^{-1})(m)/(m^2s^{-1}) = kg/m^3}$.

**Example.** A city $20\unit{km}$ long emits $q = 2\unit{\mu g/(m^2\,s)}$, that is $2\unit{g/s}$ from each square kilometre.

- Windy afternoon, $u = 5\unit{m/s}$, $h = 1000\unit{m}$: $C = 8\unit{\mu g/m^3}$, reached with $\tau = 1.1\unit{h}$.
- Stagnant winter night, $u = 1.5\unit{m/s}$, $h = 150\unit{m}$: $C = 178\unit{\mu g/m^3}$, with $\tau = 3.7\unit{h}$.

The same emission gives a concentration 22 times higher. The model fails when the wind is so weak or variable that the air leaving the city comes back.

## One chimney: the Gaussian plume

Smoke from a stack spreads sideways and vertically while the wind carries it downwind. Averaged over many eddies, the profile across the plume is close to a Gaussian, with standard deviations $\sigma_y$ (crosswind) and $\sigma_z$ (vertical) that grow with the distance $x$.

Let the source emit $Q$ (in $\mathrm{g/s}$) at effective height $H$: the height of the stack plus the rise of the hot plume. If no material is lost, the flux through any plane across the wind must be $Q$, so $\iint uC\,\dd y\,\dd z = Q$. A normalised Gaussian in $y$ times one in $z$, multiplied by $Q/u$, satisfies this. The ground does not absorb the pollutant, and an equal "image" source at height $-H$ represents the reflection:

$$
C = \frac{Q}{2\pi u\sigma_y\sigma_z}\,e^{-y^2/2\sigma_y^2}\left[e^{-(z-H)^2/2\sigma_z^2} + e^{-(z+H)^2/2\sigma_z^2}\right].
$$

Further images represent reflection from an inversion above. On the ground under the axis ($y = z = 0$) the two exponentials are equal:

$$
C_0(x) = \frac{Q}{\pi u\sigma_y\sigma_z}\,e^{-H^2/2\sigma_z^2} .
$$

Close to the stack the plume is still overhead and $C_0$ is nearly zero; far away it is diluted. If the ratio $\sigma_z/\sigma_y$ is constant, setting the derivative with respect to $\sigma_z$ to zero gives a maximum where $\sigma_z = H/\sqrt2$, of size

$$
C_\text{max} = \frac{2Q}{\pi e\,uH^2}\,\frac{\sigma_z}{\sigma_y} .
$$

Hence the interest in tall chimneys: the maximum falls roughly as $1/H^2$. They reduce local pollution, not the amount emitted, and carry it farther.

The widths come from field measurements, sorted by Pasquill's **stability classes** from A (extremely unstable) to F (moderately stable). For $Q = 100\unit{g/s}$, $u = 5\unit{m/s}$ and $H = 100\unit{m}$, one widely used set gives:

- class B: maximum $307\unit{\mu g/m^3}$ at $0.7\unit{km}$;
- class D (neutral): maximum $163\unit{\mu g/m^3}$ at $3.0\unit{km}$;
- class F: maximum $56\unit{\mu g/m^3}$ at $15\unit{km}$.

![Left: idealised temperature profiles. At night (dashed) the lowest 150 m form an inversion on the ground; by day (solid) air mixes up to an inversion at 1000 m. Right: ground concentration under the plume axis for a source of 100 g/s at 100 m height in a 5 m/s wind, computed with the Gaussian formula for unstable (B), neutral (D) and stable (F) air. Low cloud, terrain and an upper lid are ignored. Class F in practice goes with lighter winds, which would raise its curve](../../../figures/meteorology/applied-meteorology/inversions-and-plume-concentration.svg)

Notice the reversal. For a *tall* source, stable air protects the ground nearby, and unstable air brings the smoke down. For sources at ground level, such as traffic and home heating, stable air is the worst case because nothing dilutes them. In the morning, heating from below can stir down a plume that travelled aloft all night, and concentrations rise suddenly (**fumigation**).

## Smog episodes

A severe episode needs emissions, a low lid and weak wind lasting for days, often helped by hills that block sideways escape.

**London, December 1952.** Cold, stagnant air under an inversion filled with the smoke and sulfur dioxide of coal burning. About 4,000 deaths were attributed to the few days of smog, and estimates that include the following weeks and months reach 10,000 to 12,000. The totals depend on how later deaths are attributed.

**Donora, Pennsylvania, October 1948.** Industrial fumes caused 20 deaths in a small town.

**Los Angeles.** Cool air from the ocean lies under warmer air, in a basin with mountains on three sides. The trapped exhaust reacts in sunlight and gives [photochemical smog](../../environmental-chemistry/atmosphere-and-climate/photochemical-smog.md). Here the pollutant is made in the box, so ozone depends on sunlight and chemistry as well as on ventilation.

The temperature profile is measured by [radiosondes](../observation-and-forecasting/radiosondes-and-upper-air-observations.md) and masts. A flat, sharp top to a layer of haze shows the lid to the naked eye.

## Common mistakes and limits

- **"An inversion causes pollution."** It traps what is emitted. With no sources, air under an inversion can be clean.
- **Reading the Gaussian plume as a snapshot.** It is an average over many eddies. An instant view is ragged, with higher peaks.
- **Using it in calm air or complex terrain.** The formula diverges as $u \to 0$ and assumes steady, uniform wind over flat ground, and no chemistry. Modern models obtain the spread from boundary-layer theory or follow particles through a computed wind field.
- **Assuming wind always cleans.** It dilutes local emissions, but can also bring dust, smoke and ozone from elsewhere.

## Connections

The mixing height is a property of the [boundary layer](../atmosphere/atmospheric-boundary-layer.md), and the lid is an example of [stratification](../../fluid-dynamics/geophysical-and-astrophysical-fluid-dynamics/stratification.md). Cities also change their own ventilation and temperature, as the page on [urban climate](urban-climate-and-microclimates.md) explains. Pollutants that escape the box can return as [acid rain](../../environmental-chemistry/atmosphere-and-climate/acid-rain.md).
