---
id: oceanography/circulation/antarctic-circumpolar-current
title: "The Antarctic Circumpolar Current"
summary: "The strongest current on Earth, its unique zonal channel, fronts, and its role in connecting ocean basins."
prerequisites: [oceanography/circulation/geostrophic-currents, oceanography/circulation/ekman-transport]
tags: [southern-ocean, thermal-wind, ocean-fronts, form-stress, drake-passage]
aliases: [corrente circumpolare antartica, corrente dei venti occidentali]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Antarctic Circumpolar Current"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Antarctic_Circumpolar_Current"
    license: "CC-BY-SA-4.0"
    note: "137 ± 7 Sv, or higher; 147 Sv south of Tasmania; fronts and their definitions; Ekman flow, deep return and eddies; 4 km/h over Macquarie Ridge; opening of the passages; 2024 report on weakening."
---

Everywhere else a current that sets off eastwards sooner or later meets a continent. Around Antarctica there is a ring of ocean, squeezed at its narrowest between South America and the Antarctic Peninsula but never closed, where water can flow east and come back to where it started. The westerly winds of the Southern Ocean blow over this ring all year. The result is the **Antarctic Circumpolar Current** (ACC), the largest current in the world.

Its mean transport is estimated at $137\pm7\unit{Sv}$, or possibly even higher ($1\unit{Sv}=10^6\unit{m^3/s}$). That is well over a hundred times the flow of all the world's rivers together. It is not especially fast: its size comes from being deep and wide.

## A channel without walls

In a basin closed by coasts, wind piles water up against the land, and the pressure of this slope balances the wind. A [gyre](ocean-gyres.md) forms, and its interior transport follows from integrating the [Sverdrup balance](sverdrup-balance.md) westwards from an eastern coast. At the latitudes of Drake Passage there is no eastern coast to start from, and no wall for the water to lean on, at least above the undersea ridges.

This has a precise consequence. Take $x$ east, $y$ north, and a circle of latitude that meets no land. At a depth above the highest ridge, the geostrophic northward velocity is $v=(1/\rho f)\,\partial p/\partial x$, with $f$ the Coriolis parameter (negative in the southern hemisphere). Its integral around the whole circle is

$$
\oint v\,\dd x=\frac{1}{\rho f}\oint\frac{\partial p}{\partial x}\,\dd x=0 ,
$$

because the pressure returns to its initial value. *No net geostrophic flow can cross such a circle.* Warm surface water cannot simply be carried south across it by a mean current, as the Gulf Stream carries heat north. Eddies, together with the standing meanders of the current, must do most of that work. This partial isolation helps to keep Antarctica cold.

The path is not a circle, however. Ridges and plateaus steer the current: it turns north after Drake Passage, is split by the Kerguelen Plateau, and bends again over the ridge of the southeast Pacific.

## Tilted layers and the transport

Dense cold water lies near the surface in the south and sinks to great depth towards the north. As shown for [geostrophic currents](geostrophic-currents.md), a horizontal density gradient makes the current change with depth (the [thermal wind](../../meteorology/winds/thermal-wind.md)):

$$
\frac{\partial u}{\partial z}=\frac{g}{\rho f}\frac{\partial\rho}{\partial y}.
$$

Here $f<0$, and density falls towards the north, $\partial\rho/\partial y<0$, so the eastward speed increases upwards.

Suppose that the density contrast between the south and north sides, a distance $W$ apart, fades with depth as $\Delta\rho\,e^{z/h}$, with $z$ negative downwards and $z=-H$ at the bottom. Averaged across the current, and with no flow at the bottom,

$$
u(z)=\frac{g\,\Delta\rho\,h}{\rho|f|W}\left(e^{z/h}-e^{-H/h}\right).
$$

Integrate over the depth and multiply by $W$. The width cancels:

$$
T=\frac{g\,\Delta\rho}{\rho|f|}\left[h^2\left(1-e^{-H/h}\right)-hH\,e^{-H/h}\right].
$$

The transport depends on the contrast across the current, not on how it is distributed. This is why it can be measured with density profiles on the two sides of Drake Passage. What they cannot give is the speed at the bottom, which needs current meters or bottom pressure.

**Worked example.** Take round values: $\Delta\rho=1.0\unit{kg/m^3}$ at the surface, $h=1300\unit{m}$, $H=4000\unit{m}$, latitude $57^\circ$ south, where $|f|=1.22\times10^{-4}\unit{s^{-1}}$, and $\rho=1025\unit{kg/m^3}$. Then $T=1.07\times10^8\unit{m^3/s}=107\unit{Sv}$. Over a width of $800\unit{km}$ the mean surface speed is $0.12\unit{m/s}$.

**Check.** The result is of the size observed. If the bottom water also moves east at $1\unit{cm/s}$, a section of $800\unit{km}\times4000\unit{m}=3.2\times10^9\unit{m^2}$ adds $32\unit{Sv}$ and brings the total to $139\unit{Sv}$. So a bottom speed hard to measure changes the total by a quarter, which explains part of the spread among estimates. The mean speed for $137\unit{Sv}$ is $4\unit{cm/s}$; locally, in narrow jets, the current reaches about $4\unit{km/h}$, or $1.1\unit{m/s}$, over the Macquarie Ridge south of New Zealand.

![Left: a model section across the current from south (left) to north: lines of equal density (blue, excess over 1000 kilograms per cubic metre) rise towards Antarctica, and the eastward speed calculated from their slope is shaded. Right: speed and cumulative transport from the bottom upwards for the worked example. Schematic values, not measurements](../../../figures/oceanography/circulation/acc-section.svg)

## The fronts

The contrast is not spread evenly. It is concentrated in a few **fronts**, narrow bands where temperature, salinity and density change quickly, each carrying a jet. From north to south:

- the **Subantarctic Front**, whose northern edge marks the northern limit of the ACC. Near it a layer of low salinity appears below the surface;
- the **Polar Front**, where very cold and fairly fresh Antarctic Surface Water begins;
- the **Southern ACC Front**, the southern limit of the *Circumpolar Deep Water*, at about $2\,^\circ\mathrm C$ at $400\unit{m}$.

The first two carry most of the transport. The *Subtropical Front*, farther north, separates the Southern Ocean from subtropical water and is not circumpolar. North of the Polar Front the layering is held mainly by temperature; south of it, where water is close to freezing and its thermal expansion is small, by salinity.

## What stops the wind?

The wind stress $\tau_x$ pushes east without pause, and the current does not accelerate. Something must push back.

**Not friction on the bottom alone.** With the usual law $\tau=\rho C_\text{d}u_\text{b}^2$, a typical coefficient $C_\text{d}=2.5\times10^{-3}$ and a round stress of $0.15\unit{N/m^2}$, the bottom speed would have to be $0.24\unit{m/s}$. Over the section above, that alone would carry $770\unit{Sv}$, more than five times the observed total.

**The ridges.** The water presses more strongly on the western side of an undersea ridge than on the eastern side. This *form stress* transfers eastward momentum to the solid Earth. Around the circle at $57^\circ$ south, $2.18\times10^7\unit{m}$ long, the wind force per metre of north-south distance is $0.15\times2.18\times10^7=3.3\times10^6\unit{N/m}$. If the ridges crossed have a combined height of $6000\unit{m}$ (an assumption), the mean pressure difference between their sides is

$$
\frac{3.3\times10^6}{6000}\unit{Pa}\approx550\unit{Pa},
$$

the weight of only $5\unit{cm}$ of water. So small a difference is enough.

**How momentum gets down there.** The surface [Ekman transport](ekman-transport.md) is to the left of the wind, northwards: $M_y=-\tau_x/(\rho f)=1.2\unit{m^2/s}$, or $26\unit{Sv}$ around the circle. Below the crests of the ridges a pressure difference can exist, and a geostrophic flow returns south. Eddies also pass momentum down from layer to layer, and in models they oppose much of the wind-driven overturning. Both mechanisms are thought to act; their shares are still studied.

## The meeting place of the oceans

The ACC joins the Atlantic, Indian and Pacific Oceans, so heat, salt, carbon and nutrients pass from one to another. Its tilted layers also link the deep ocean with the surface. Water that sank in the North Atlantic can rise along them, driven by the northward Ekman flow above. This Southern Ocean [upwelling](upwelling.md) is an important return path of the [thermohaline circulation](thermohaline-circulation.md).

**Age.** The current needs open passages south of Australia and South America. The first is reported to have opened to flow about $33.5$ million years ago; for Drake Passage the estimates range from $20$ to $40$ million years. The start is often placed near the boundary between Eocene and Oligocene, when large ice sheets grew on Antarctica. Whether the current or falling carbon dioxide mattered more for that ice is debated, and models support a role for both.

**Change.** The present trend is uncertain. An increase in transport linked to stronger winds has been suggested, while a 2024 review of the cryosphere described a weakening, with a loss of about $20\%$ of its strength expected by 2050. That figure is a projection, not an observation.

## Common mistakes

- **Expecting the transport to grow in proportion to the wind.** In models that resolve eddies, stronger wind mostly makes more eddies.
- **Calling it fast.** The Gulf Stream is faster. The ACC wins by its depth and width.
- **Taking a front for a fixed line.** Fronts meander, split and shed [eddies](mesoscale-eddies.md).
- **Getting the sign of $f$ wrong.** In the south, high sea level lies on the *left* of the current, so on its northern side.
