---
id: meteorology/applied-meteorology/aviation-meteorology
title: "Aviation meteorology"
summary: "Weather hazards to aircraft: icing, turbulence, wind shear, low visibility and thunderstorms, and aviation weather reports."
prerequisites: [meteorology/weather-systems/thunderstorms, meteorology/clouds-and-precipitation/fog]
tags: [aviation, icing, wind-shear, turbulence, metar]
aliases: ["meteorologia aeronautica", "bollettino METAR", "altitudine di densità"]
references:
  - title: "Atmospheric icing"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Atmospheric_icing
    license: CC-BY-SA-4.0
    note: "Checked: supercooled droplets, rime, clear and mixed ice, half of reports between -8 and -12 C, icing rare below -20 C."
  - title: "Downburst"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Downburst
    license: CC-BY-SA-4.0
    note: "Checked: evaporative cooling, 4 km limit of a microburst (Fujita), headwind then tailwind, downdraft speed from negative buoyancy, Doppler couplet."
  - title: "Clear-air turbulence"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Clear-air_turbulence
    license: CC-BY-SA-4.0
    note: "Checked: altitudes of 7-12 km, link with jet streams and mountain waves, difficulty of detection by radar, lidar."
  - title: "Density altitude"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Density_altitude
    license: CC-BY-SA-4.0
    note: "Checked: definition, formula with standard-atmosphere constants, effects on lift, propeller and engine."
  - title: "METAR"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/METAR
    license: CC-BY-SA-4.0
    note: "Checked: code groups, cloud amounts in oktas, the Burgas report of 4 February 2005, TREND, SPECI and TAF."
  - title: "Visibility"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Visibility
    license: CC-BY-SA-4.0
    note: "Checked: visual range equal to 3.912 divided by the extinction coefficient, for a contrast threshold of 2 percent."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

An aircraft is held up by air, burns air and sees through air, so every property of the air matters to it: density, motion, temperature, water content and transparency. Most weather that is only unpleasant on the ground is no threat in flight. A few situations are dangerous, often because they change the airflow over the wing faster than the crew or the engines can respond. Aviation meteorology explains those situations and reports them in a code readable anywhere in the world. This page describes the physics. It is not operational guidance.

## Thin air: density altitude

The lift of a wing is $L = \tfrac12\rho V^2SC_L$, with $\rho$ the air density, $V$ the speed relative to the air, $S$ the wing area and $C_L$ the [lift coefficient](../../fluid-dynamics/viscous-fluids/lift-and-drag.md). Lower density must be paid for with higher speed.

**Density altitude** is the height in the standard atmosphere at which the air would have the density actually present. For dry air at pressure $P$ and temperature $T$,

$$
h_\rho = \frac{T_0}{\Gamma}\left[1 - \left(\frac{P/P_0}{T/T_0}\right)^{0.235}\right],
$$

with $T_0 = 288.15\unit{K}$, $P_0 = 1013.25\unit{hPa}$ and $\Gamma = 0.0065\unit{K/m}$.

**Example.** An airport at $2240\unit{m}$ has the standard pressure for its height, $772\unit{hPa}$, and an air temperature of $25\unit{^\circ C}$ instead of the standard $0.4\unit{^\circ C}$. Then $h_\rho = 3080\unit{m}$, and the density is $0.736$ of the sea-level value. The speed needed for the same lift is higher by $1/\sqrt{0.736} = 1.17$. The take-off run goes as $V^2$ divided by the acceleration, so it is at least $1.36$ times longer, and more in practice because engines also lose thrust. Humidity lowers the density a little further.

## Wind shear and microbursts

**Wind shear** is a change of wind over a short distance. Aircraft have inertia: when the wind changes quickly, the speed over the ground stays nearly the same for some seconds, and the *airspeed* jumps instead.

The most dangerous case is the **microburst**, a downdraught from a convective cloud that strikes the ground and spreads out over at most $4\unit{km}$. Evaporating rain and melting hail cool the air, which becomes dense and falls, dragged down also by the weight of the water. Air $5\unit{K}$ colder than surroundings at $300\unit{K}$, over a fall of $2000\unit{m}$, gains without friction or mixing

$$
w = \sqrt{2g\frac{\Delta T}{T}\,d} = \sqrt{2\times9.81\times\frac{5}{300}\times2000} = 26\unit{m/s}.
$$

Consider an approach at $70\unit{m/s}$ through an outflow of $15\unit{m/s}$ on each side.

1. The aircraft first meets a headwind. Airspeed rises to $85\unit{m/s}$, and lift at a fixed attitude rises by a factor $(85/70)^2 = 1.47$. It tends to climb, and a crew that does not recognise the situation may reduce power.
2. In the centre, air moves downwards.
3. On the far side the wind is from behind. Airspeed is $55\unit{m/s}$ and lift has fallen to $(55/70)^2 = 0.62$ of its normal value, close to the ground.

From one peak of wind to the other is $2\unit{km}$ in this model, or $29\unit{s}$. If speed had been reduced to $70\unit{m/s}$ in the headwind, the airspeed beyond would be only $40\unit{m/s}$ and the lift one third. Doppler [radar](../observation-and-forecasting/weather-radar.md) sees a microburst as a close pair of winds towards and away from it, and many airports have wind-shear detectors.

![Left: sketch of a microburst crossed on approach, and below it the airspeed computed for a constant ground speed of 70 m/s and a model outflow of 15 m/s at 1 km from the centre. The gain comes first, the loss second. Right: density altitude against temperature for airports at three elevations at standard pressure; the dots mark the standard temperature, where density altitude equals true elevation](../../../figures/meteorology/applied-meteorology/microburst-and-density-altitude.svg)

## Turbulence

Passengers feel turbulence when eddies push the aircraft up and down about once a second. At $250\unit{m/s}$ that means eddies of a few hundred metres. Sources are convection, strong wind over rough ground, waves behind mountains, and shear at altitude.

**Clear-air turbulence** has no cloud to mark it and is most frequent between about 7 and $12\unit{km}$, near [jet streams](../general-circulation/jet-streams.md). Stable layers there resist mixing, but strong vertical shear can overcome them through the [Kelvin–Helmholtz instability](../../fluid-dynamics/instabilities-and-turbulence/kelvin-helmholtz-instability.md). The condition is that the Richardson number be small:

$$
\mathrm{Ri} = \frac{N^2}{(\dd u/\dd z)^2} < \frac14 .
$$

This is necessary for instability in a steady parallel flow, not a guarantee of it. With $N = 0.01\unit{s^{-1}}$ in the upper troposphere, the shear must exceed $0.02\unit{s^{-1}}$, or $20\unit{m/s}$ per kilometre. Such layers are often thin and are hard to forecast exactly, so reports from other aircraft are valuable. Conventional radar, which needs drops or ice to reflect it, hardly sees them; lidar can.

## Icing

Cloud droplets can remain liquid well below $0\unit{^\circ C}$ ([cloud physics](../../geophysics/atmosphere-and-ocean/cloud-physics.md)). An aircraft flying through such **supercooled** droplets collects them, and they freeze on its leading edges. Ice roughens and reshapes the wing: maximum lift falls, drag rises, and the wing stalls at a higher speed than normal.

- **Rime** is milky and rough. Small droplets freeze on impact and trap air. It is favoured by lower temperatures and little water.
- **Clear ice** is glassy. Large droplets at temperatures nearer $0\unit{^\circ C}$ spread before freezing, sometimes behind the protected leading edge.
- **Mixed ice** combines both.

Half of all reported icing occurs between $-8$ and $-12\unit{^\circ C}$. Below $-20\unit{^\circ C}$ it is rare, because most cloud particles there are already ice, which bounces off.

**Estimate.** Ice thickens at the rate $EwV/\rho_i$, where $w$ is the supercooled water content, $V$ the airspeed, $E$ the fraction of droplets in the path that hit, and $\rho_i$ the ice density. With $w = 0.3\unit{g/m^3}$, $V = 90\unit{m/s}$, $E = 0.5$ and $\rho_i = 900\unit{kg/m^3}$, this is $1.5\times10^{-5}\unit{m/s}$, or $0.9\unit{mm}$ a minute. Ten minutes give $9\unit{mm}$. At much higher speeds, compression and friction warm the skin and icing decreases.

## Visibility, thunderstorms and reports

Landing needs a view of the runway, or instruments that replace it. Visual range is $3.9/\beta$, where $\beta$ is the extinction coefficient, and for droplets of radius $r$ and liquid water content $w$, $\beta \approx 3w/(2\rho_wr)$. In [fog](../clouds-and-precipitation/fog.md) with $w = 0.2\unit{g/m^3}$ and $r = 8\unit{\mu m}$, $\beta = 0.0375\unit{m^{-1}}$ and the range is about $100\unit{m}$. An aircraft at $70\unit{m/s}$ covers that in $1.5\unit{s}$.

[Thunderstorms](../weather-systems/thunderstorms.md) combine nearly every hazard: violent up and downdraughts, clear ice, hail, lightning, heavy rain and microbursts. For this reason they are avoided rather than crossed.

Airports publish their weather, usually each hour or half-hour, as a **METAR**. Part of a real one, from Burgas in Bulgaria on 4 February 2005, reads:

`METAR LBBG 041600Z 12012MPS 090V150 1400 +SN BKN022 OVC050 M04/M07 Q1020 NOSIG`

- `LBBG`: airport code. `041600Z`: day 4, 16:00 UTC.
- `12012MPS 090V150`: wind *from* $120^\circ$ at $12\unit{m/s}$, direction varying between $90^\circ$ and $150^\circ$.
- `1400`: visibility $1400\unit{m}$. `+SN`: heavy snow.
- `BKN022 OVC050`: broken cloud (5 to 7 eighths of the sky) with base at 2200 feet above the ground, overcast at 5000 feet. These are $670$ and $1520\unit{m}$.
- `M04/M07`: temperature $-4$ and dew point $-7\unit{^\circ C}$. `Q1020`: pressure reduced to sea level, $1020\unit{hPa}$.
- `NOSIG`: no significant change expected within two hours.

A *SPECI* is an extra report issued when conditions change markedly. A **TAF** is a forecast for the airport in similar code. A METAR describes one place and time; it says little about the air fifty kilometres away.

## Common mistakes and limits

- **Confusing ground speed with airspeed.** The wing responds only to the air. A tailwind *gust* is dangerous near the ground, a steady tailwind in cruise is not.
- **"The colder, the more ice."** Very cold clouds are mostly ice crystals and give little airframe icing.
- **Expecting clear sky to be smooth.** Mountain waves and jet-stream shear need no cloud.
- **Reading density altitude as a height for navigation.** It measures performance.
- **Trusting the simple numbers.** The microburst and icing estimates leave out mixing, flight controls and the shape of the wing.

## Connections

The hazards draw on [thunderstorms](../weather-systems/thunderstorms.md), [fog](../clouds-and-precipitation/fog.md) and [mountain winds](../winds/mountain-and-valley-winds.md). METARs are one form of [surface observation](../observation-and-forecasting/surface-weather-observations.md) and feed weather forecasts too.
