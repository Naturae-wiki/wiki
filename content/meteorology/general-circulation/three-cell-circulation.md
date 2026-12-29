---
id: meteorology/general-circulation/three-cell-circulation
title: "Hadley, Ferrel and polar cells"
summary: "The three-cell model of the mean meridional circulation, subtropical highs, the westerlies and its limits."
prerequisites: [meteorology/general-circulation/poleward-energy-transport, meteorology/winds/forces-on-air-parcels]
tags: [general-circulation, hadley-cell, ferrel-cell, westerlies, angular-momentum]
aliases: ["circolazione a tre celle", "cella di Hadley", "cella di Ferrel"]
references:
  - title: "Hadley cell"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Hadley_cell
    license: CC-BY-SA-4.0
    note: "Checked: stream function, 134 m/s at 30 degrees, Held-Hou scaling and 2500 km, cooling of 60-100 W/m2, 198 TW, seasonal single cell, history from 1735 to radiosondes, widening since the 1980s."
  - title: "Atmospheric circulation"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Atmospheric_circulation
    license: CC-BY-SA-4.0
    note: "Checked: positions and wind belts of the three cells, horse latitudes at 30-35 degrees, tropopause near 8 km at 60 degrees, Ferrel cell consuming about 275 TW."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Imagine averaging the wind over all longitudes and over many years, so that storms cancel out and only the steady part remains. What survives in the north-south and vertical directions is slow and simple: in each hemisphere, three great loops lie side by side between the equator and the pole. Air rises near the equator and sinks near $30^\circ$ in the **Hadley cell**. A weaker loop turning the opposite way, the **Ferrel cell**, fills the middle latitudes, and a small **polar cell** covers the cap. The loops are driven, directly or indirectly, by the [surplus of energy in the tropics](poleward-energy-transport.md), and the rotation of the Earth decides why there are several of them and not one.

## The three cells and their winds

A cell is called **thermally direct** if warm air rises in it and cooler air sinks, so that heat is turned into motion, as in an engine. It is **thermally indirect** if cooler air rises and warmer air sinks, which costs mechanical energy, as in a refrigerator.

- **Hadley cell** (direct). Moist air rises near the equator to $12$ to $15\unit{km}$, moves poleward below the tropopause, sinks in the subtropics and returns near the surface.
- **Ferrel cell** (indirect). Air sinks near $30^\circ$, flows poleward near the ground, rises near $60^\circ$ and returns towards the equator aloft.
- **Polar cell** (direct). Air rises near $60^\circ$, moves poleward under a tropopause that is only about $8\unit{km}$ high, sinks over the cold pole and flows back along the ground.

The [Coriolis force](../winds/forces-on-air-parcels.md) turns each surface branch to the right in the northern hemisphere and to the left in the southern. Equatorward flow therefore becomes an easterly wind (from the east): the *trade winds* below the Hadley cell and the *polar easterlies* below the polar cell. Poleward flow becomes a westerly: the *westerlies* of the middle latitudes.

![Left: sketch of the three cells of one hemisphere, with the belts of low (L) and high (H) surface pressure and the surface winds. Heights and widths are indicative, and the vertical scale is stretched several hundred times. Right: eastward wind that air starting at rest on the equator would have at each latitude, if it kept its angular momentum (solid) or, as Hadley assumed, its linear velocity (dashed)](../../../figures/meteorology/general-circulation/three-cells-and-angular-momentum.svg)

Where the Hadley and Ferrel cells both sink, near $30^\circ$ to $35^\circ$, surface pressure is high, winds are light and the sky is usually clear: sailors called this belt the *horse latitudes*. Sinking air is compressed and warms, so its relative humidity falls. That is why many of the world's [deserts](../../geology/geomorphology/deserts-and-dunes.md) lie under this branch. The **subtropical highs** are not a continuous ring. They are large separate cells of high pressure, mostly over the oceans between $20^\circ$ and $40^\circ$.

To measure the overturning, meteorologists use the **mass stream function**

$$
\psi(\phi, p) = \frac{2\pi a\cos\phi}{g}\int_0^p [v]\,\dd p',
$$

where $\phi$ is latitude, $a = 6.37\times10^6\unit{m}$ the Earth's radius, $g$ gravity and $[v]$ the northward wind averaged around the latitude circle. It gives the northward mass flow, in $\mathrm{kg/s}$, between pressure level $p$ and the top of the atmosphere. (Dimensions: $\mathrm{m\cdot(m/s)\cdot Pa/(m/s^2) = kg/s}$.)

## Why one cell does not reach the pole

In 1735 George Hadley imagined a single loop from equator to pole. Rotation forbids it. A ring of air of unit mass, at latitude $\phi$ and with eastward wind $u$, has [angular momentum](../../mechanics/angular-momentum/conservation-of-angular-momentum.md) about the Earth's axis

$$
M = (\Omega a\cos\phi + u)\,a\cos\phi, \qquad \Omega a = 465\unit{m/s}.
$$

If the ring leaves the equator with $u = 0$ and no force around the circle acts on it, $M$ keeps the value $\Omega a^2$, and

$$
u(\phi) = \Omega a\,\frac{\sin^2\phi}{\cos\phi} .
$$

This gives $14\unit{m/s}$ at $10^\circ$, $58\unit{m/s}$ at $20^\circ$ and $134\unit{m/s}$ at $30^\circ$. Towards the pole it grows without limit. Hadley himself used conservation of *linear* velocity, which gives $\Omega a(1 - \cos\phi) = 62\unit{m/s}$ at $30^\circ$: too small by a factor of two at low latitudes.

Strong westerlies aloft need, by [thermal wind balance](../winds/thermal-wind.md), a strong temperature fall towards the pole. The Sun supplies only a limited one. Isaac Held and Arthur Hou turned this into an estimate of the width of the cell.

1. For small $\phi$ (in radians), $u \approx \Omega a\phi^2$ at the top, at height $H$, and nearly zero at the ground.
2. Thermal wind balance with Coriolis parameter $f = 2\Omega\phi$ reads $\frac{fu}{H} = -\frac{g}{a\theta_0}\frac{\dd\theta}{\dd\phi}$, where $\theta$ is potential temperature and $\theta_0$ its typical value. Integrating, $\theta = \theta(0) - A\phi^4$ with $A = \theta_0\Omega^2a^2/(2gH)$.
3. Without motion, radiation would impose $\theta_E = \theta_E(0) - \Delta\theta\,\phi^2$, where $\Delta\theta$ measures the contrast between equator and pole.
4. The cell ends at $\phi_H$, where $\theta = \theta_E$. Inside it heating and cooling must cancel, so $\int_0^{\phi_H}(\theta - \theta_E)\,\dd\phi = 0$. These two conditions give $\frac45A\phi_H^4 = \frac23\Delta\theta\,\phi_H^2$.

Hence

$$
\phi_H = \sqrt{\frac{5}{3}\,\frac{gH\,\Delta\theta}{\Omega^2a^2\theta_0}} .
$$

With $H = 15\unit{km}$, $\Delta\theta = 40\unit{K}$ and $\theta_0 = 300\unit{K}$, $\phi_H = 0.39$ radians, or $22^\circ$: about $2500\unit{km}$. This is the right size, though short of the observed $30^\circ$, and other theories put the edge where the flow becomes unstable to eddies. In this model a planet turning half as fast would have a cell twice as wide. The slowly rotating Venus may indeed have Hadley cells reaching about $60^\circ$.

## What drives the Ferrel cell

A direct loop cannot explain the middle latitudes, where air rises on the cold side. The agents there are the travelling highs and lows of [baroclinic instability](../weather-systems/baroclinic-instability.md). These eddies carry heat poleward, more than the mean cell carries the other way, and they carry eastward momentum from the subtropics into the middle latitudes.

The second effect explains both branches. Aloft, eddies push the air eastward, and a slow equatorward drift provides the balancing westward Coriolis force. Near the ground, friction slows the westerlies, and a poleward drift provides the balancing eastward force. The Ferrel cell is thus a by-product of the eddies. It consumes mechanical energy, at an estimated $275\unit{TW}$, while the Hadley circulation generates about $200\unit{TW}$.

Momentum also ties the wind belts together. The easterly trades are slowed by the surface, which gives the air eastward angular momentum. The westerlies return it to the surface. If the surface winds blew the same way everywhere, friction would steadily change the planet's rotation.

## Worked example: how fast is the overturning?

Sinking air in the subtropics warms by compression. In a steady state radiative cooling must remove that heat. The observed cooling is at least $60\unit{W/m^2}$ and can exceed $100\unit{W/m^2}$ in winter. Take $100\unit{W/m^2}$ over a layer $\Delta p = 800\unit{hPa}$ thick, with $c_p = 1004\unit{J/(kg\,K)}$:

$$
\frac{Q\,g}{c_p\,\Delta p} = \frac{100\times9.81}{1004\times8\times10^4} = 1.2\times10^{-5}\unit{K/s} = 1.1\unit{K/day}.
$$

Dry sinking warms air by $9.8\unit{K/km}$, but the surroundings are $6.5\unit{K}$ warmer per kilometre of descent. The excess, $3.3\unit{K/km}$, is what cooling must remove. So air sinks at $1.06/3.3 = 0.32\unit{km/day}$, or $4\unit{mm/s}$, and takes more than five weeks to descend $12\unit{km}$.

Between $10^\circ$ and $30^\circ$ the area of one hemisphere is $2\pi a^2(\sin30^\circ - \sin10^\circ) = 8.3\times10^{13}\unit{m^2}$. With a mid-level density of $0.7\unit{kg/m^3}$, about $2\times10^{11}\unit{kg/s}$ goes down. Carrying this mass poleward across $10^\circ$ in a layer $300\unit{hPa}$ thick needs a mean wind of only $1.8\unit{m/s}$. The meridional cells are feeble compared with the zonal winds they maintain. The ascent, by contrast, is concentrated in thunderstorms that cover around one per cent of the tropics.

## Evidence, mistakes and limits

William Ferrel proposed three cells around 1860, because surface maps showed high pressure in the subtropics and low pressure near $60^\circ$. The upper branches were confirmed only in the middle of the twentieth century, by regular [radiosonde soundings](../observation-and-forecasting/radiosondes-and-upper-air-observations.md).

- **"The atmosphere has three cells per hemisphere, day after day."** The cells are averages. On a given day the middle latitudes show waves and storms, not a Ferrel cell.
- **"The picture is symmetric about the equator."** That holds roughly for the yearly mean. For most of the year one strong Hadley cell dominates, rising in the summer hemisphere and sinking in the winter one.
- **"The Ferrel cell is a gear turned by its two neighbours."** The image is common, but friction between cells is not what moves it. The eddies do.
- **"Hadley cells conserve angular momentum."** Eddies and turbulence remove a good part: the mean subtropical jet is far weaker than $134\unit{m/s}$.
- **Fixed boundaries.** The edges move with the seasons and with climate. The Hadley circulation has likely widened since the 1980s, by $0.1^\circ$ to $0.5^\circ$ per decade. How much of this is natural variability is still debated, above all in the northern hemisphere.

The lower branch of the Hadley cell is the subject of [trade winds and the ITCZ](trade-winds-and-the-itcz.md). Its poleward edge carries one of the [jet streams](jet-streams.md), and its seasonal shift over land produces the [monsoons](monsoons.md).
