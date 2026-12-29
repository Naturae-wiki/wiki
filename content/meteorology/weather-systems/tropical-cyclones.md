---
id: meteorology/weather-systems/tropical-cyclones
title: "Tropical cyclones"
summary: "Formation, structure and energetics of hurricanes and typhoons, the eye and eyewall, intensity and tracks."
prerequisites: [meteorology/general-circulation/trade-winds-and-the-itcz, meteorology/weather-systems/thunderstorms]
tags: [tropical-cyclone, hurricane, typhoon, potential-intensity, storm-track]
aliases: ["cicloni tropicali", "uragani", "tifoni"]
references:
  - title: "Tropical cyclone"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Tropical_cyclone
    license: CC-BY-SA-4.0
    note: "Checked: names, formation conditions, yearly numbers, eye sizes, Tip and Patricia records, steering and beta drift, storm surge, Dvorak technique, climate findings."
  - title: "Maximum potential intensity"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Maximum_potential_intensity
    license: CC-BY-SA-4.0
    note: "Checked: heat engine derivation, formula with outflow temperature in the denominator, characteristic values 300 K, 200 K and 80 m/s, uncertainty of exchange coefficients."
  - title: "Wind-induced surface heat exchange"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Wind-induced_surface_heat_exchange
    license: CC-BY-SA-4.0
    note: "Checked: the feedback between wind and surface heat flux, Emanuel's 1986 paper, and the older CISK hypothesis as the alternative."
  - title: "Saffir–Simpson scale"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Saffir%E2%80%93Simpson_scale
    license: CC-BY-SA-4.0
    note: "Checked: category limits in m/s, one-minute winds at 10 m, removal of pressure and surge from the scale, difference from ten-minute winds."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A tropical cyclone is a heat engine that runs on a warm sea. Air spirals in over the ocean, picks up vapour, rises in a ring of [thunderstorms](thunderstorms.md) around the centre, and flows out near the top of the troposphere. The heat taken from the sea keeps the wind blowing against friction, and the wind in turn speeds up the evaporation. Mid-latitude lows, by contrast, live on the temperature contrast between [air masses](air-masses.md). A tropical cyclone has no fronts and is warmest at its centre. Cut off from warm water, it weakens within a few days.

## Names and scales

Strong tropical cyclones are called *hurricanes* in the Atlantic and north-eastern Pacific, *typhoons* in the north-western Pacific and *cyclones* in the Indian Ocean and South Pacific. They are the same phenomenon. Weaker systems are called tropical depressions; from a mean surface wind of about $18\unit{m/s}$ the system is a tropical storm and normally receives a name. A hurricane has at least $33\unit{m/s}$.

The Saffir–Simpson scale then uses the highest one-minute mean wind at $10\unit{m}$ height:

| Category | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Wind (m/s) | 33–42 | 43–49 | 50–58 | 58–70 | 70 or more |

Categories 3 to 5 are *major hurricanes*. Many weather services average the wind over ten minutes, which gives lower values for the same storm. The scale measures wind only, not rain or flooding. On average 86 tropical storms form each year worldwide; 47 reach hurricane strength and 20 reach category 3.

## Where and how they form

Formation needs several conditions together: a sea surface warmer than about $26$ to $27\unit{^\circ C}$; warm water deep enough not to be stirred away at once; an atmosphere unstable to deep convection and moist in its middle levels; little change of wind with height; a pre-existing disturbance; and a Coriolis force that is not too small, so formation very close to the equator is rare. The disturbance is often an easterly wave or part of the [intertropical convergence zone](../general-circulation/trade-winds-and-the-itcz.md).

Why does rotation become so strong? Consider a ring of air at radius $r$ with tangential wind $v$. Its angular momentum per unit mass about the storm's axis is

$$
M = rv + \tfrac12 fr^2,
$$

where $f = 2\Omega\sin\varphi$ is the [Coriolis parameter](../../geophysics/atmosphere-and-ocean/atmospheric-dynamics.md) at latitude $\varphi$ and $\Omega$ is the Earth's angular speed. If $M$ is conserved, air at rest at $r_0$ and drawn in to $r$ acquires

$$
v = \frac{f\,(r_0^2 - r^2)}{2r} .
$$

At $15^\circ$, $f = 3.77\times10^{-5}\unit{s^{-1}}$. From $r_0 = 500\unit{km}$ the air would reach $45\unit{m/s}$ at $100\unit{km}$ and $93\unit{m/s}$ at $50\unit{km}$. Friction with the sea removes part of $M$ on the way, so real winds are lower. The estimate also shows why weak Coriolis force hinders formation: as $f \to 0$ there is no rotation to concentrate.

## Eye, eyewall and warm core

As the inflowing air spins faster, the outward centrifugal and Coriolis forces grow until they balance the pressure force. The air can go no closer, and rises. This happens in the **eyewall**, the ring with the strongest wind, the heaviest rain and the highest cloud. It leans outwards with height. Inside is the **eye**, typically 30 to $65\unit{km}$ wide, where air sinks slowly, warms by compression and keeps the sky mostly clear. Outside, spiral *rainbands* are separated by quieter zones. In intense storms an outer ring of cloud may form, contract and replace the old eyewall; the storm weakens for a while and may then recover.

Condensation in the eyewall and sinking in the eye make the core warm. Warm air is light, so the pressure below it is low. For two columns of height $H$ and mean temperatures $T_1$ (outside) and $T_2$ (core), with the same pressure at the top, the [hypsometric equation](../atmosphere/hypsometric-equation.md) gives

$$
\frac{p_2}{p_1} = \exp\left[-\frac{gH}{R_d}\left(\frac1{T_1} - \frac1{T_2}\right)\right],
$$

where $R_d = 287\unit{J/(kg\,K)}$. With $H = 15\unit{km}$, $T_1 = 255\unit{K}$ and a core only $5\unit{K}$ warmer on average, $p_2/p_1 = 0.962$: from $1010\unit{hPa}$ the surface pressure falls by $38\unit{hPa}$. The lowest value on record is $870\unit{hPa}$, in Typhoon Tip in 1979.

Because the warm core weakens the pressure gradient aloft, the winds are strongest in the lower troposphere, as the [thermal wind](../winds/thermal-wind.md) relation requires.

![Left: sketch of a vertical section, with heights stretched about 25 times. Air flows in near the sea, rises in the leaning eyewall and flows out aloft; the dashed arrow is slow sinking in the eye. Right: computed work available per unit area of sea (solid) and work lost to friction (dashed) against surface wind, for the values in the text. They are equal at the potential intensity](../../../figures/meteorology/weather-systems/tropical-cyclone-structure-and-energy.svg)

## The heat engine and the limit on the wind

Per unit area of sea, wind of speed $v$ draws heat at the rate $C_k\rho v\,\Delta k$. Here $\rho$ is the air density, $C_k$ a dimensionless exchange coefficient and $\Delta k$ the difference in specific enthalpy (sensible plus latent heat, in $\mathrm{J/kg}$) between air saturated at the sea temperature $T_s$ and the air above. Friction dissipates $C_d\rho v^3$, with $C_d$ the drag coefficient, and this too returns as heat near the surface.

The engine takes in heat at $T_s$ and rejects it at the outflow temperature $T_o$. Its best efficiency is that of a [Carnot cycle](../../thermodynamics/second-law/carnot-cycle.md), $(T_s - T_o)/T_s$. In a steady storm the work balances friction:

$$
\frac{T_s - T_o}{T_s}\left(C_k\rho v\,\Delta k + C_d\rho v^3\right) = C_d\rho v^3 .
$$

Divide by $\rho v$ and collect the terms in $v^2$. Their coefficient is $C_d[1 - (T_s - T_o)/T_s] = C_dT_o/T_s$, so

$$
v_p^2 = \frac{C_k}{C_d}\,\frac{T_s - T_o}{T_o}\,\Delta k .
$$

This is the **maximum potential intensity**.

**Worked example.** Take $T_s = 300\unit{K}$ and $T_o = 200\unit{K}$. Air at $299\unit{K}$ and $80\%$ relative humidity holds $16.6\unit{g/kg}$ of vapour; saturated at $T_s$ it would hold $22.1\unit{g/kg}$. The latent part of $\Delta k$ is $2.5\times10^6\times0.0055 = 1.37\times10^4\unit{J/kg}$ and the sensible part $1.0\times10^3$, in total $1.47\times10^4\unit{J/kg}$. With $C_k = C_d$, $v_p = \sqrt{0.5\times1.47\times10^4} = 86\unit{m/s}$.

At $50\unit{m/s}$, with $C_k = C_d = 1.2\times10^{-3}$ and $\rho = 1.15\unit{kg/m^3}$, the sea supplies about $1000\unit{W/m^2}$. The available work, $396\unit{W/m^2}$, exceeds the loss of $172\unit{W/m^2}$, so the storm can still strengthen. The feedback in which more wind brings more heat is called *wind-induced surface heat exchange*; Kerry Emanuel proposed it in 1986 as an alternative to earlier theories. How the first weak disturbance becomes a storm is still debated.

Most storms stay below $v_p$. Wind shear tilts the core and lets dry air in, and the wind stirs up colder water.

## Tracks

To a first approximation the storm drifts with the surrounding wind averaged through a deep layer, like a leaf in a stream. The trade winds carry it westwards on the equatorward side of the subtropical high. Some storms then round the western edge of the high and *recurve* polewards and eastwards into the westerlies.

A second motion, the **beta drift**, arises because $f$ increases polewards. The storm's own circulation moves air to other latitudes, and the resulting weak gyres push the storm polewards and westwards at 1 to $3\unit{m/s}$, or roughly 90 to $260\unit{km}$ a day.

## Hazards, observation and mistakes

Water has historically caused most deaths. In a **storm surge** the wind piles sea water against the coast. Low pressure adds only about $1\unit{cm}$ per hectopascal, about $1\unit{m}$ for a deficit of $100\unit{hPa}$; wind accounts for most of a large surge. Aircraft, buoys and satellites observe the storms, and the Dvorak technique estimates intensity from cloud patterns.

- **"The calm eye means that it is over."** The other side of the eyewall follows, with wind from the opposite direction.
- **"The category measures the danger."** A slow, weak storm can cause worse floods than a fast, strong one.
- **"Warm water alone makes hurricanes."** Shear, dry air or the lack of a disturbance can prevent them.
- **"Warming means more storms."** The evidence supports heavier rain and a larger share of intense storms. There is no consensus on the total number, and many models show a decrease.

## Connections

The heating comes from the convection described under [thunderstorms](thunderstorms.md); [extratropical cyclones](extratropical-cyclones.md) use another energy source, and a hurricane that moves into the westerlies can turn into one. The sea's response is treated under [storm surges](../../oceanography/waves-and-tides/storm-surges.md).
