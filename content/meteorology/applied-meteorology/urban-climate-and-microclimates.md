---
id: meteorology/applied-meteorology/urban-climate-and-microclimates
title: "Microclimates and the urban heat island"
summary: "Small-scale climates of slopes, forests, valleys and cities, and why cities are warmer than the countryside."
prerequisites: [meteorology/atmosphere/surface-energy-balance]
tags: [microclimate, urban-heat-island, surface-energy, cities]
aliases: ["microclimi", "isola di calore urbana", "clima urbano"]
references:
  - title: "Urban heat island"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Urban_heat_island
    license: CC-BY-SA-4.0
    note: "Checked: definition, causes, day and night differences in the United States, surface island stronger by day, downwind rain, tree cooling of 1-2 C, 0.5% of land."
  - title: "Microclimate"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Microclimate
    license: CC-BY-SA-4.0
    note: "Checked: scales, effect of slope aspect, cold air in hollows, soil and water, forest canopies, sensor problems. The article itself is flagged as needing sources."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

On a clear spring morning a gardener finds frost at the bottom of the garden and none beside the house. A south-facing wall ripens grapes in a region where open fields cannot. At midnight in summer a city street is still warm while the villages around are cool. None of this appears on a climate map. These are **microclimates**: persistent differences in temperature, moisture, light and wind over distances from centimetres to a few kilometres.

They all have one explanation. The weather above is the same, but each surface receives, stores and gives away heat differently. A microclimate is a local solution of the [surface energy balance](../atmosphere/surface-energy-balance.md). The city is the largest example, and one that people build.

## The energy budget of a place

For each square metre of ground, or of city seen from above, write

$$
R_n + Q_F = H + LE + G .
$$

Here $R_n$ is the net radiation (sunlight absorbed plus infrared received minus infrared emitted), $Q_F$ the heat released by human activity, $H$ the sensible heat carried off by the air, $LE$ the latent heat used to evaporate water, and $G$ the heat going into storage in soil or buildings. All are in $\mathrm{W/m^2}$. At night $R_n$ is usually negative and $G$ reverses: stored heat comes out.

A place is warm by day if much of $R_n$ goes into $H$, and warm by night if it loses little radiation or draws on a large store. **Wind** limits every difference, since moving air mixes neighbouring places. That is why microclimates are sharpest on clear, calm days and nights.

## Slopes, valleys, forests and water

**Slopes.** The direct solar beam delivers energy in proportion to the cosine of its angle from the surface normal. At $45^\circ$ N at an equinox the noon Sun is $45^\circ$ high. Flat ground receives $\sin 45^\circ = 0.71$ of the full beam, a slope of $20^\circ$ facing south $\sin 65^\circ = 0.91$, and one facing north $\sin 25^\circ = 0.42$. The southern slope gets $2.1$ times the direct sunlight of the northern one, only a few hundred metres away. Snow melts earlier on it, soil dries faster and vegetation differs. South of the tropics, north-facing slopes are the sunny ones.

**Valleys and hollows.** On clear nights the ground cools by infrared emission and chills the air next to it. This air is denser and drains downhill, collecting in low ground as a cold pool. A hollow can therefore have frost while the slope above it does not, against the usual rule that it is colder higher up. The larger-scale version is treated in [mountain and valley winds](../winds/mountain-and-valley-winds.md).

**Forests.** The canopy intercepts sunlight above our heads, evaporates water, slows the wind and shields the ground from the cold night sky. Below it days are cooler, nights milder and the air more humid than in the open. The meteorologist Rudolf Geiger stressed that the influence runs both ways: climate shapes plants, and plants make their own climate.

**Water and soil.** Lakes and moist soils store much heat and evaporate freely, so their temperature swings little. Dry, porous soils conduct heat poorly. Their surface gets hot by day and cold by night.

## Why cities are warmer

The **urban heat island** is the relative warmth of a city compared with the surrounding country. Built surfaces change every term of the budget.

1. **Less evaporation.** Roofs and asphalt shed rain into drains. Evaporating $3\unit{mm}$ of water in a day takes $3\unit{kg/m^2}\times2.45\times10^6\unit{J/kg}$, an average of $85\unit{W/m^2}$ over 24 hours. Without water, that energy heats the surface and the air.
2. **Trapped radiation.** Dark materials absorb sunlight, and walls catch part of what the street reflects. At night, a point in the street exchanges infrared mostly with walls instead of the cold sky. For a long street of width $W$ with buildings of height $H_b$ on both sides, the fraction of sky seen from its centre, weighted for a horizontal surface, is

   $$
   \psi = \frac{W/2}{\sqrt{H_b^2 + (W/2)^2}} .
   $$

   With $H_b = W$, $\psi = 0.45$. If the walls are as warm as the street, its net loss falls to $45\%$ of that in the open.
3. **Large stores.** Concrete holds roughly $2000$ times as much heat as the same volume of air for each degree. What enters masonry by day comes out after sunset.
4. **Waste heat.** Ten thousand people per square kilometre, using $5\unit{kW}$ each for heating, cooling, transport and machines, would release $50\unit{W/m^2}$. This term is usually secondary, but it matters in dense centres and in winter.
5. **Weaker winds** between buildings carry heat away more slowly.

**Night cooling, estimated.** If a deep, uniform material loses a constant flux $Q$ from its surface, [heat conduction](../../thermodynamics/temperature-and-heat/thermal-conduction.md) gives a temperature fall after time $t$ of

$$
\Delta T_s = \frac{2Q}{\mu}\sqrt{\frac{t}{\pi}},\qquad \mu = \sqrt{k\,\rho c},
$$

with $k$ the conductivity, $\rho c$ the heat capacity per volume and $\mu$ the **thermal admittance**. Take $Q = 60\unit{W/m^2}$ and $t = 10\unit{h}$. For dry soil ($k = 0.3\unit{W/(m\,K)}$, $\rho c = 1.3\unit{MJ/(m^3\,K)}$) the fall is $21\unit{K}$; for open asphalt ($0.75$ and $1.9$) it is $11\unit{K}$; for asphalt in the street with $\psi = 0.45$ it is $4.8\unit{K}$. Real falls are smaller, because a colder surface emits less and takes heat from the air, but the order is right. Wet soil has an admittance as high as concrete or higher, so storage alone does not explain all heat islands. The background matters.

![(a) Direct sunlight on slopes of 20 degrees and on flat ground at 45 degrees north at an equinox, as a fraction of the beam on a surface facing the Sun. (b) Estimated fall of surface temperature after sunset for a constant loss of 60 watts per square metre in the open and 45 percent of that in a street. (c) Estimated warming of air crossing a city 10 km long that releases an extra 40 watts per square metre, for two depths of the mixed layer, limited to a night of 8 hours. Panels b and c are simple models, not measurements](../../../figures/meteorology/applied-meteorology/slope-sunlight-night-cooling-and-wind.svg)

## How large, and when

Let a city add an extra flux $Q_x = 40\unit{W/m^2}$ to the air at night. Air crossing a length $\ell = 10\unit{km}$ at speed $u$ stays over the city for a time $\ell/u$ and, mixed through a depth $h$, warms by

$$
\Delta T = \frac{Q_x\,\ell}{\rho_a c_p\,h\,u},
$$

with $\rho_a c_p = 1.2\times10^3\unit{J/(m^3\,K)}$. For $h = 200\unit{m}$ and $u = 3\unit{m/s}$ the warming is $0.55\unit{K}$. If the air stagnates for $8$ hours it is $4.8\unit{K}$. By day the layer mixed by convection may be $1000\unit{m}$ deep or more, so the same flux warms the air at least five times less. This is why the air is usually most anomalous on calm, clear nights, although the surfaces are most anomalous by day.

Observations agree in size. In the United States, a range of about $0.6$ to $3.9\unit{K}$ is quoted for the day and $1.1$ to $2.8\unit{K}$ for the night: the smallest night values are higher, though the largest quoted value is a daytime one. Differences of about $5\unit{K}$ occur. Warm city air also rises and draws in air from the surroundings, and rain is reported to increase downwind: one often quoted estimate puts the monthly total $30$ to $60\unit{km}$ beyond the city about $28\%$ above the upwind one.

## How it is observed

There are two heat islands, and they should not be mixed up. The **air** heat island compares thermometers at about $2\unit{m}$, in fixed networks or carried through the city. The **surface** heat island is seen by satellites in the thermal infrared, and it is strongest by day. For microclimates sensors must be close together and shielded from the Sun. An exposed thermometer measures its own temperature, not that of the air.

## Common mistakes and limits

- **"Cities are hot because of cars and heating."** Changed surfaces are the main cause in most cities; waste heat comes second.
- **"The heat island causes global warming."** Urban areas cover about $0.5\%$ of the land. The two effects *add* locally: warming makes urban heatwaves worse. Whether urban stations bias global trends has been studied, and a 1999 comparison found little influence.
- **"All cities are warmer."** Not all show a distinct island. In dry regions, watered gardens and shade can make parts of a city cooler by day than bare land outside.
- **Expecting one remedy.** Trees shade and evaporate, but need water: a synthesis of 110 cities found about $1$ to $2\unit{K}$ of daytime cooling. Pale roofs reflect sunlight: raising the albedo from $0.1$ to $0.6$ under $800\unit{W/m^2}$ of sunlight cuts the absorbed power by $400\unit{W/m^2}$, and does little at night.

## Connections

Night-time cold pools and city air both live in the [atmospheric boundary layer](../atmosphere/atmospheric-boundary-layer.md), whose depth also controls [air pollution](air-pollution-meteorology.md). Near coasts the city interacts with [sea breezes](../winds/sea-and-land-breezes.md). The large-scale labels of [climate classification](climate-classification.md) describe the background on which all these local climates are drawn.
