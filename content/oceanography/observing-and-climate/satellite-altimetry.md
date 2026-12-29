---
id: oceanography/observing-and-climate/satellite-altimetry
title: "Satellite altimetry"
summary: "Measuring sea-surface height from space, orbit and correction errors, and mapping currents, eddies and sea level."
prerequisites: [oceanography/circulation/geostrophic-currents]
tags: [altimetry, sea-surface-height, geoid, sea-level, eddies]
aliases: [altimetria satellitare, altimetria radar]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "TOPEX/Poseidon"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/TOPEX/Poseidon"
    license: "CC-BY-SA-4.0"
    note: "Orbit at 1340 km, 66 degrees, 112 minutes; bands at 5.3 and 13.6 GHz; accuracy of 3.3 cm; orbit known to 2 cm by laser, DORIS and GPS; wet-path radiometer; dates."
  - title: "Ocean surface topography"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Ocean_surface_topography"
    license: "CC-BY-SA-4.0"
    note: "Ellipsoid, geoid and altimeter range, sense of flow around hills, repeat of 10 days, series of missions, tandem flight for cross-calibration."
  - title: "Sea level rise"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Sea_level_rise"
    license: "CC-BY-SA-4.0"
    note: "Altimetric rate 3.0 +/- 0.4 mm/yr for 1993-2017 and 4.62 mm/yr for 2013-2022, tide gauges and their gaps, western Pacific rise 1993-2012."
  - title: "Surface Water and Ocean Topography"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Surface_Water_and_Ocean_Topography"
    license: "CC-BY-SA-4.0"
    note: "Launch in December 2022, radar interferometry, swath of 120 km with a gap at nadir, features of 15 to 25 km, repeat of 21 days."
---

The surface of the sea has hills and valleys that no sailor can see. Across the Gulf Stream the water rises by about a metre, but over a hundred kilometres, a slope of one in a hundred thousand. Those gentle slopes are the pressure field that steers the ocean currents. If we could map them, we would have a weather map of the sea.

A satellite can do it with a clock. It sends a radar pulse straight down, times the echo, and so finds its height above the water. If its own position is known independently, the difference is the height of the sea. The principle is simple; the work is in the errors. From more than a thousand kilometres up, the result has to be right to a few centimetres.

## From travel time to sea-surface height

Let $t$ be the time between the emission of the pulse and its return, and $c$ the speed of light. In a vacuum the **range**, the distance from satellite to water, is

$$
R = \frac{ct}{2}.
$$

Tracking of the satellite gives its height $H$ above a **reference ellipsoid**, a smooth mathematical surface close to the shape of the Earth. The **sea-surface height** is

$$
h = H-R .
$$

Even an ocean at rest would not be flat in this sense. Its surface would follow the **geoid**, the level surface of gravity, which rises over excess mass and sinks over deficits. Write its height above the ellipsoid as $N$. What remains is the **dynamic topography** $\eta$, the part due to motion and density:

$$
\eta = h-N = H-R-N .
$$

This $\eta$ is the height that enters the [geostrophic currents](../circulation/geostrophic-currents.md). The geoid has much larger undulations than $\eta$, and must be measured separately, by satellites that sense gravity.

There is a way round the geoid for everything that *changes*. The geoid is practically constant over a few years, so if the satellite flies over the same track again and again, the difference between $h$ and its long-term mean at the same place contains only the change of $\eta$. This is the **sea-level anomaly**. Eddies and El Niño could be mapped in this way long before the mean currents.

![(a) Schematic of the geometry, not to scale: satellite height H above the ellipsoid, range R, geoid height N and dynamic topography, the small difference that drives currents. (b) Section through the Gaussian eddy of the example: sea level in centimetres (solid) and geostrophic current in centimetres per second (dashed), positive northwards](../../../figures/oceanography/observing-and-climate/altimeter-geometry-and-eddy.svg)

## The size of the task

TOPEX/Poseidon, launched in 1992, orbited at $1340\unit{km}$. The echo returns after

$$
t = \frac{2\times1.34\times10^6}{2.998\times10^8}\unit{s} = 8.9\unit{ms},
$$

and one centimetre of range corresponds to $2\times0.01/c = 6.7\times10^{-11}\unit{s}$. The relative precision needed is better than one part in $10^8$. A single echo from a wavy sea is far from this. Many echoes are averaged, and the shape of the returned pulse helps. It is stretched by high waves, because crests answer before troughs, so the same instrument also yields the height of the waves. The strength of the echo tells how rough the surface is, and from that the wind speed.

## Corrections

The pulse does not travel in a vacuum. Several effects must be removed, each larger than the required accuracy.

**Ionosphere.** Free electrons delay the pulse. In a plasma of electron density $n_e$, the refractive index for a wave of frequency $\nu$ well above the plasma frequency $\nu_p$ is $n\approx1-\nu_p^2/(2\nu^2)$. A pulse travels at the [group velocity](../../mechanics/mechanical-waves/phase-and-group-velocity.md) $cn$, so its group index is $1/n\approx1+\nu_p^2/(2\nu^2)$. With $\nu_p^2 = n_ee^2/(4\pi^2\varepsilon_0m_e)$, the extra range is

$$
\Delta R = \int\frac{\nu_p^2}{2\nu^2}\,\dd s = \frac{e^2}{8\pi^2\varepsilon_0m_e}\,\frac{1}{\nu^2}\int n_e\,\dd s = \frac{40.3\,E}{\nu^2}\quad\text{(SI units)},
$$

where $E$ is the number of electrons in a column of one square metre. For an illustrative $E=5\times10^{17}\unit{m^{-2}}$ the error is $11\unit{cm}$ at $13.6\unit{GHz}$ and $72\unit{cm}$ at $5.3\unit{GHz}$.

The dependence on $1/\nu^2$ is also the cure. Two frequencies give two ranges, $R_1 = R+A/\nu_1^2$ and $R_2 = R+A/\nu_2^2$. Multiply each by the square of its frequency and subtract, and $A$ disappears:

$$
R = \frac{\nu_1^2R_1-\nu_2^2R_2}{\nu_1^2-\nu_2^2} = 1.18\,R_1-0.18\,R_2 .
$$

**Dry air.** The refractive index of air exceeds one by an amount proportional to density, $n-1 = K\rho$. Integrating through a hydrostatic atmosphere, $\int\rho\,\dd z = p_\text{s}/g$, so the delay depends on the surface pressure alone: $\Delta R = Kp_\text{s}/g$. With $n-1\approx2.9\times10^{-4}$ at a density of $1.29\unit{kg/m^3}$ and standard pressure, $\Delta R = 2.3\unit{m}$. It is the largest correction but also a predictable one: an error of $1\unit{hPa}$ in pressure makes $2\unit{mm}$.

**Water vapour** delays the pulse further, by an amount that varies quickly from place to place. A microwave radiometer on board, looking down at the same spot, measures it.

**Tides and air pressure.** These really move the sea, but they would hide the slower signals. Tides are subtracted with a [tidal model](../waves-and-tides/ocean-tides.md), itself improved by altimetry. High atmospheric pressure pushes the water down: if the sea has time to adjust, $\Delta\eta = -\Delta p/(\rho g)$, about $-1\unit{cm}$ per hectopascal.

**Orbit.** An error in $H$ goes directly into $h$. Three independent systems tracked TOPEX/Poseidon: laser ranging from the ground, a network of radio beacons using the [Doppler effect](../../mechanics/mechanical-waves/doppler-effect.md), and GPS. They fixed its height to about $2\unit{cm}$. The overall accuracy of a height measurement was $3.3\unit{cm}$.

## Currents and eddies

One pass gives $\eta$ along the track, and its slope gives the component of the surface current across the track, $v = (g/f)\,\partial\eta/\partial x$. Maps are obtained by combining many tracks and several satellites.

**Worked example.** Take an eddy in which the sea stands higher by $\eta = A\,e^{-r^2/2L^2}$, with $A=20\unit{cm}$ and $L=80\unit{km}$, at latitude $35^\circ$ north, where $f=8.37\times10^{-5}\unit{s^{-1}}$. The speed is $v = (g/f)\,|\dd\eta/\dd r| = \dfrac{gA}{fL^2}\,r\,e^{-r^2/2L^2}$. Setting the derivative of $r\,e^{-r^2/2L^2}$ to zero gives the maximum at $r=L$:

$$
v_\text{max} = \frac{gA}{fL}\,e^{-1/2} = \frac{9.81\times0.20}{8.37\times10^{-5}\times8\times10^4}\times0.607\unit{m/s} = 0.18\unit{m/s}.
$$

The water turns clockwise around the hill, and one turn at $r=L$ takes $2\pi L/v = 33$ days. **Check:** the Rossby number $v/(fL)$ is $0.03$, so the geostrophic balance is a good approximation. A steady rotation leaves the height field unchanged. What the satellite must follow is the drift of the whole eddy, typically a few kilometres per day, so in ten days it moves by less than its own radius.

**Noise.** Independent errors of $3.3\unit{cm}$ at two points give $4.7\unit{cm}$ in their difference. Over $100\unit{km}$ this is a velocity error of $0.05\unit{m/s}$, acceptable; over $20\unit{km}$ it is $0.27\unit{m/s}$, larger than the speed of the eddy itself. Slopes on short scales are therefore smoothed before use.

**Sampling.** An orbit of $112$ minutes gives about $129$ revolutions in ten days. Successive tracks are then spread at the equator every $360^\circ/129 = 2.8^\circ$, about $310\unit{km}$. Smaller [eddies](../circulation/mesoscale-eddies.md) can slip between them, which is why several satellites are needed. The SWOT satellite, launched in December 2022, uses radar interferometry to measure a swath $120\unit{km}$ wide, with a gap under the satellite, and is designed to resolve features of $15$ to $25\unit{km}$.

## Mean sea level

Averaging $h$ over the ocean at every cycle gives the global mean sea level. Since 1992 one mission has followed another, from TOPEX/Poseidon through the Jason satellites to Sentinel-6. Successive missions have flown in tandem for a time, so that any offset between instruments could be measured. The altimetric rate for 1993-2017 is $3.0\pm0.4\unit{mm}$ per year; for 2013-2022 it is about $4.6\unit{mm}$ per year. The rise is well established, and so is its acceleration.

How can millimetres come from an instrument good to $3\unit{cm}$? Random errors shrink in an average over a great many measurements. Slow drifts do not, so comparison with tide gauges and between satellites is essential. The global mean also hides large regional differences: between 1993 and 2012 the western tropical Pacific rose much faster, an effect linked to stronger trade winds. The causes of the rise are treated in [sea-level rise](../../climate-science/carbon-ocean-and-cryosphere/sea-level-rise.md).

## Common mistakes

- **Taking $h$ for $\eta$.** Without the geoid, a map of heights mostly shows gravity.
- **Applying geostrophy at the equator.** There $f\to0$ and a tiny error in slope becomes a huge velocity.
- **Reading the surface current as the current at depth.** Tilted density layers can cancel the slope below. Profiles from [Argo floats](argo-and-autonomous-platforms.md) supply the missing information.
- **Comparing directly with a tide gauge.** A gauge measures the sea relative to land, which may itself rise or sink.
