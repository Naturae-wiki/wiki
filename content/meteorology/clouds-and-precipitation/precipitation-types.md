---
id: meteorology/clouds-and-precipitation/precipitation-types
title: "Rain, snow, sleet, freezing rain and hail"
summary: "How the temperature profile below the cloud decides the precipitation type, and how hailstones grow in strong updrafts."
prerequisites: [meteorology/clouds-and-precipitation/precipitation-processes, meteorology/clouds-and-precipitation/thermodynamic-diagrams]
tags: [precipitation, snow, freezing-rain, hail]
aliases: ["tipi di precipitazione", "pioggia, neve e grandine", "pioggia congelantesi"]
references:
  - title: "Freezing rain"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Freezing_rain
    license: CC-BY-SA-4.0
    note: "Checked: warm layer near 800 mbar, shallow subfreezing layer, link with warm fronts, glaze, radar bright band."
  - title: "Ice pellets"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Ice_pellets
    license: CC-BY-SA-4.0
    note: "Checked: warm layer 1500 to 3000 m above ground, refreezing below it, US and Commonwealth meanings of sleet, METAR code PL."
  - title: "Hail"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Hail
    license: CC-BY-SA-4.0
    note: "Checked: size limits, wet and dry growth, updraughts to 110 mph, fall speeds at 1 and 8 cm, 30 minutes of growth, freezing level, 1.02 kg record."
  - title: "Snow"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Snow
    license: CC-BY-SA-4.0
    note: "Checked: ice crystals grow at the expense of droplets, need for ice nuclei."
  - title: "Precipitation"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Precipitation
    license: CC-BY-SA-4.0
    note: "Checked: classes of liquid, freezing and frozen precipitation, aggregation into snowflakes."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

In winter one storm can bring rain to the coast, freezing rain a little inland, ice pellets beyond that and snow in the hills. The cloud above may be much the same everywhere. What differs is the air the precipitation falls through. A falling particle spends several minutes below the cloud, and each layer warmer or colder than $0\unit{^\circ C}$ has a chance to melt it or freeze it. The type that reaches the ground is a record of those layers.

Hail is the exception. It belongs to thunderstorms, often in warm seasons, and its size is decided inside the cloud by the strength of the updraught.

## Names and definitions

Much precipitation outside the tropics starts as ice, because crystals grow at the expense of supercooled droplets, as explained in [how precipitation forms](precipitation-processes.md). The main types are these.

- **Snow**: ice crystals, usually stuck together as flakes, that reach the ground without melting.
- **Rain**: liquid drops, in cold clouds often melted snow. Very small drops are called **drizzle**.
- **Ice pellets**: small, hard, translucent balls of ice, made when melted or partly melted flakes freeze again before landing. They bounce.
- **Freezing rain**: liquid drops cooled below $0\unit{^\circ C}$ that freeze on contact with the ground, trees or wires. The clear coating is **glaze**.
- **Graupel**: soft white pellets of rime, formed when a crystal collects many supercooled droplets.
- **Hail**: balls or lumps of ice at least $5\unit{mm}$ across, produced by cumulonimbus clouds.

The word *sleet* needs care. In the United States it means ice pellets. In most Commonwealth countries it means a mixture of rain and snow.

## Reading the temperature profile

A sounding plotted on a [thermodynamic diagram](thermodynamic-diagrams.md) shows where the temperature crosses zero. Follow a snowflake downwards.

1. **The whole column is below zero.** Nothing melts: snow.
2. **A deep warm layer touches the ground.** The flake melts: rain. If this layer is shallow, melting is incomplete and wet snow or a rain and snow mixture arrives.
3. **A warm layer lies aloft, above a deep cold layer.** The flake melts wholly or partly, then has time to freeze again: ice pellets.
4. **A warm layer lies aloft, above a shallow cold layer.** The flake melts, the drop cools below zero but has no time to freeze: freezing rain.

![Four idealised temperature profiles, with the freezing point dashed and the melting layer shaded. The type at the ground depends on whether a warm layer exists, on whether it reaches the ground, and on the depth of cold air beneath it. The profiles are illustrative, not measurements](../../../figures/meteorology/clouds-and-precipitation/precipitation-type-temperature-profiles.svg)

Cases 3 and 4 need an inversion with warm air on top of cold air. This is typical ahead of a winter warm [front](../weather-systems/fronts.md), where warm air slides over a wedge of cold air. The warm layer is often found near the $800\unit{hPa}$ level, roughly $2\unit{km}$ up. As the front advances the wedge becomes thinner, so an observer may see snow, ice pellets, freezing rain and rain in that order.

Air temperature is not the full story. In dry air a melting flake also evaporates, which cools it. A better guide is therefore the wet-bulb temperature, the lowest temperature evaporation can reach. Snow can arrive when a thermometer reads a few degrees above zero if the air is dry.

## Why the depth of the cold layer matters

How deep must the cold layer be to refreeze a drop? Take a drop of radius $r = 1\unit{mm}$, falling at $v = 6.5\unit{m/s}$ through saturated air at $-5\unit{^\circ C}$. Freezing it releases the [latent heat](../../thermodynamics/temperature-and-heat/latent-heat.md)

$$
Q = \tfrac43\pi r^3\rho_w L_f = 4.19\times10^{-6}\unit{kg}\times3.34\times10^5\unit{J/kg} = 1.4\unit{J}.
$$

This heat leaves by conduction to the air and by evaporation. For a drop surface at $T_0 = 0\unit{^\circ C}$ in air at temperature $T$,

$$
\dot Q = 4\pi r F\left[K(T_0 - T) + L_v D(\rho_{v0} - \rho_v)\right],
$$

where $K = 0.024\unit{W/(m\,K)}$ is the conductivity of air, $D = 2.2\times10^{-5}\unit{m^2/s}$ the diffusivity of vapour, $L_v = 2.5\times10^6\unit{J/kg}$, and $\rho_{v0}$ and $\rho_v$ are the vapour densities at the drop and in the air. The ventilation factor $F$, about 9 here, expresses how the airflow past the drop speeds up the exchange. The result is $\dot Q \approx 0.023\unit{W}$, so freezing takes

$$
t = \frac{Q}{\dot Q} \approx 60\unit{s},\qquad vt \approx 390\unit{m}.
$$

At $-10\unit{^\circ C}$ the distance falls to about $210\unit{m}$. Cooling the liquid by $5\unit{K}$, by contrast, needs one sixteenth of the energy and happens within some tens of metres. A cold layer a couple of hundred metres deep at $-5\unit{^\circ C}$ therefore supercools drops without being able to freeze them completely, while one a kilometre deep can produce pellets.

This is a minimum estimate, because freezing must first begin. A drop that still holds a sliver of unmelted ice starts at once. A fully melted drop has to find a freezing nucleus, and may stay liquid through a deep cold layer. That is why the strength of the warm layer matters as well.

When a drop at $-5\unit{^\circ C}$ strikes a branch, only about $6\%$ of it can freeze immediately, since warming the rest to zero absorbs just that much latent heat. The remainder spreads and freezes as heat is lost, so glaze is smooth and clear. The weight adds up: a layer $10\unit{mm}$ thick around a cable $30\unit{mm}$ in diameter has a mass of about $1.2\unit{kg}$ per metre.

## How hail grows

A hailstone begins as a frozen drop or graupel in a strong [thunderstorm](../weather-systems/thunderstorms.md) updraught. It falls relative to the air at a speed $v$ set by the balance of weight and [drag](../../mechanics/newtonian-dynamics/terminal-velocity.md). For a sphere of diameter $D$ and density $\rho_i = 900\unit{kg/m^3}$,

$$
v = \sqrt{\frac{4g\rho_iD}{3C_d\rho_a}}.
$$

With drag coefficient $C_d = 0.6$ and air density $\rho_a = 0.7\unit{kg/m^3}$, typical near $5\unit{km}$, a stone of $5\unit{cm}$ falls at $37\unit{m/s}$. To keep it at that height, the updraught must blow just as fast. Speeds of up to about $49\unit{m/s}$ are commonly quoted, enough by this estimate to hold a stone of $8.6\unit{cm}$.

![Fall speed of an ice sphere against its diameter, computed with a drag coefficient of 0.6 for air near the ground (solid) and at about 5 km (dashed). Dots are the published estimates for 1 cm and 8 cm hail; their distance from the solid curve shows how much shape, roughness and drag matter](../../../figures/meteorology/clouds-and-precipitation/hailstone-fall-speed.svg)

The stone sweeps up supercooled water. If $w$ is the mass of liquid per volume of cloud and all of it sticks, the mass grows at the rate $\tfrac{\pi}{4}D^2wv$, which gives $\dd D/\dd t = wv/(2\rho_i)$. Writing $v = k\sqrt D$ and integrating,

$$
t = \frac{4\rho_i}{wk}\left(\sqrt{D_1} - \sqrt{D_0}\right).
$$

For $w = 3\unit{g/m^3}$, growth from $5\unit{mm}$ to $5\unit{cm}$ takes about $18$ minutes. In reality some droplets flow round the stone and are missed, so growth is slower. The order of magnitude fits the usual statement that large hail needs around half an hour or more in the storm.

A cut hailstone shows layers. In **dry growth** the droplets freeze at once and trap air bubbles: white, opaque ice. In **wet growth** latent heat keeps the surface wet, bubbles escape and the ice is clear. The stone changes mode as it moves through regions with different water content and temperature. Repeated trips up and down were once thought necessary, but a single path can produce the layers.

## How it is observed

No ordinary radar shows the type directly, but [weather radar](../observation-and-forecasting/weather-radar.md) gives strong clues. Melting flakes are large and coated with water, so they return a strong echo, the **bright band**, which marks the melting layer. Dual-polarisation radars compare horizontal and vertical echoes to infer shape. Freezing rain has to be confirmed by observers or instruments at the surface. The heaviest accepted hailstone, $1.02\unit{kg}$, fell in Gopalganj, Bangladesh, on 14 April 1986.

## Common mistakes and limits

- **"Freezing rain is frozen rain."** It is liquid until it lands. Frozen raindrops are ice pellets.
- **"Hail falls when it is cold."** Cold surface air inhibits the storms that make hail. Even so, a low freezing level helps the stones to survive, so hail is commoner over mid-latitude continents than at low elevations in the tropics.
- **Judging type from surface temperature alone.** Snow, ice pellets and freezing rain can all fall at $-3\unit{^\circ C}$.
- **Treating the profile as fixed.** Melting cools the air. Melting snow equivalent to $10\unit{mm}$ of rain takes enough heat to cool a layer $1\unit{km}$ deep by about $3\unit{K}$, which can turn rain into snow.

## Connections

The page combines the growth processes of [cloud physics](../../geophysics/atmosphere-and-ocean/cloud-physics.md) with the soundings of the diagram page. It is used in [winter storms](../weather-systems/winter-storms-and-lake-effect-snow.md), and in [aviation meteorology](../applied-meteorology/aviation-meteorology.md), where supercooled drops cause dangerous icing.
