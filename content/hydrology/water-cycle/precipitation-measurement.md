---
id: hydrology/water-cycle/precipitation-measurement
title: "Precipitation measurement"
summary: "Rain gauges and their errors, snow gauges, radar and satellite rainfall estimates, and gauge networks."
prerequisites: [meteorology/clouds-and-precipitation/precipitation-processes]
tags: [hydrology, precipitation, instruments]
aliases: [misura delle precipitazioni, pluviometro, pluviografo]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Rain gauge"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Rain_gauge"
    license: "CC-BY-SA-4.0"
    note: "Gauge types, dimensions of the 8-inch gauge, siting, wetting losses, weaknesses of tipping buckets, heating."
  - title: "Weather radar"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Weather_radar"
    license: "CC-BY-SA-4.0"
    note: "Reflectivity as a sixth moment, the relation Z = aR^b, the rain rates given for 35 and 50 dBZ, beam height formula, attenuation."
  - title: "Analysis of single-Alter-shielded and unshielded measurements of mixed and solid precipitation from WMO-SPICE"
    author: "John Kochendorfer et al."
    url: "https://hess.copernicus.org/articles/21/3525/2017/"
    license: "CC-BY-3.0"
    note: "Abstract only: undercatch of 34% (unshielded) and 24% (shielded) before correction, bias within 2% of zero after."
  - title: "Global Precipitation Measurement"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Global_Precipitation_Measurement"
    license: "CC-BY-SA-4.0"
    note: "Launch in 2014, dual-frequency radar and 13-channel imager, swaths, revisit of 2-3 hours."
---

Leave a straight-sided bucket in an open field, and after the rain measure the depth of water in it. That is a rain gauge, and the principle has not changed for centuries. The difficulties lie elsewhere. The bucket samples a patch of ground the size of a dinner plate, while the shower covers many square kilometres. Wind blows drops, and especially snowflakes, past its mouth. Remote sensing solves the first problem, since a radar or a satellite sees the whole storm, but it does not measure rain at all: it measures microwaves, from which rain must be inferred. Good estimates combine the two.

## Depth and intensity

The **precipitation depth** $P$ is the depth of liquid water that would cover a horizontal surface if nothing ran off, soaked in or evaporated. One millimetre equals one litre per square metre. Snow is reported as its **water equivalent**, the depth after melting. The **intensity** is $R = \dd P/\dd t$, usually in $\mathrm{mm/h}$.

A gauge with an opening of area $A$ that collects a volume $V$ records $P = V/A$, whatever the shape of the vessel below. If a funnel of area $A$ feeds a narrower tube of area $a$, the water stands at height $PA/a$. The standard United States gauge has an opening $8$ inches wide and a tube $2.525$ inches wide, so depths are magnified by $(8/2.525)^2 = 10.0$ and can be read easily to a fraction of a millimetre.

## Recording gauges and their errors

- **Weighing gauges** weigh what has been collected. They accept rain, hail and snow, and keep up with intense rain, but are more expensive.
- **Tipping-bucket gauges** lead water to a small two-sided bucket on a pivot. When one side has received a set amount, equivalent for instance to $0.2\unit{mm}$, it tips, empties and sends a pulse. The count gives the depth, and the time between pulses the intensity.
- **Optical gauges** detect individual drops with light.

Tipping buckets read low in heavy rain, and a simple model shows why. Let $h$ be the depth per tip and $\delta$ the time the bucket takes to swing over, during which the inflow is assumed to be lost. At true intensity $R$, filling takes $h/R$, so the interval between tips is $h/R + \delta$. The recorded intensity is

$$
R_m = \frac{h}{h/R + \delta} = \frac{R}{1 + R\delta/h} ,
\qquad\text{and inversely}\qquad
R = \frac{R_m}{1 - R_m\delta/h} .
$$

**Example.** Take $h = 0.2\unit{mm}$ and, as an assumption, $\delta = 0.5\unit{s}$. At $R = 100\unit{mm/h} = 0.0278\unit{mm/s}$, $R\delta/h = 0.069$ and the gauge shows $93.5\unit{mm/h}$. At $10\unit{mm/h}$ the loss is only $0.7\%$. The error grows with intensity, so it is worst in the storms that cause floods. It can be corrected after calibration, by passing a known flow through the gauge.

Other errors affect every type. Some drops stick to the funnel and evaporate. Trees and buildings shelter the gauge or drip into it, so it must stand in the open. Near freezing the funnel may clog, unless it is heated.

## Wind and snow

The largest systematic error usually comes from wind. The gauge is an obstacle: air speeds up and rises over its rim, and light particles follow the air instead of falling in. Define the **catch efficiency** $C$ as the measured amount divided by the true one. $C$ decreases with wind speed and is lower for slow-falling particles. Snowflakes fall much more slowly than large raindrops, so snow suffers most.

Remedies are to place the rim low, to surround the gauge with a wind shield, and to correct the data with a fitted function of wind speed and air temperature. An international comparison organized by the World Meteorological Organization, published in 2017, found at eight sites that automatic gauges missed on average $34\%$ of solid and mixed precipitation without a shield and $24\%$ with a common single shield. After correction the mean bias was within about $2\%$ of zero.

**Example.** An unshielded gauge records $120\unit{mm}$ of water equivalent in a winter. With $C = 1 - 0.34 = 0.66$, the better estimate is $120/0.66 \approx 180\unit{mm}$. An error of $60\unit{mm}$ would pass directly into the [water balance](water-balance.md). The corrected mean can be good even if individual storms remain poor. An independent check comes from *snow pillows*, which weigh the snow on the ground; see [snow hydrology](snow-hydrology.md).

## Radar

A [weather radar](../../meteorology/observation-and-forecasting/weather-radar.md) sends microwave pulses and records the power scattered back. For drops much smaller than the wavelength, scattering follows the [Rayleigh law](../../electromagnetism/radiation/rayleigh-scattering.md), and the power is proportional to the **reflectivity factor**

$$
Z = \int_0^\infty N(D)\,D^6\,\dd D ,
$$

where $N(D)\,\dd D$ is the number of drops per unit volume with diameter between $D$ and $D+\dd D$. The rain rate depends on a different moment, because each drop contributes its volume times its fall speed $v(D)$:

$$
R = \int_0^\infty N(D)\,\frac{\pi D^3}{6}\,v(D)\,\dd D .
$$

To connect them, assume an exponential spectrum $N = N_0e^{-\Lambda D}$ with fixed $N_0$, and $v = kD^{1/2}$, which follows from balancing weight, proportional to $D^3$, against a drag proportional to $D^2v^2$. Using $\int_0^\infty D^n e^{-\Lambda D}\dd D = \Gamma(n+1)\,\Lambda^{-(n+1)}$,

$$
Z \propto \Lambda^{-7}, \qquad R \propto \Lambda^{-4.5}
\quad\Longrightarrow\quad
Z = a R^{b}, \qquad b = \frac{7}{4.5} \approx 1.6 .
$$

The form $Z = aR^b$ is general, but $a$ and $b$ vary with the type of precipitation. $Z$ is quoted in decibels, $\mathrm{dBZ} = 10\log_{10}Z$ with $Z$ in $\mathrm{mm^6/m^3}$.

**Check.** A scale used in the United States associates $35\unit{dBZ}$ with $6.4\unit{mm/h}$ and $50\unit{dBZ}$ with $51\unit{mm/h}$. Then $b = 1.5\ln10/\ln(51/6.4) = 1.66$, close to the estimate, and $a = 10^5/51^{1.66} \approx 146$. An error of $3\unit{dB}$ in calibration, a factor $2$ in $Z$, becomes a factor $2^{1/1.66} \approx 1.5$ in $R$.

![Rain rate against reflectivity, on a logarithmic vertical axis, for the power law through the two quoted points (dots). The band shows the effect of an error of 3 dB in reflectivity.](../../../figures/hydrology/water-cycle/radar-reflectivity-rain-rate.svg)

Radar has other problems. The beam climbs as the Earth curves away: with an elevation of $0.5^\circ$ and the usual allowance for refraction, it is $1.5\unit{km}$ above the radar's level at $100\unit{km}$ and $4.1\unit{km}$ at $200\unit{km}$. Rain may change or evaporate below it. Hills block the beam, and heavy rain attenuates it at short wavelengths.

## Satellites and networks

Oceans and many land areas have neither gauges nor radars. The Global Precipitation Measurement mission, whose core satellite was launched in 2014, carries a radar at two frequencies, with swaths of $245$ and $120\unit{km}$, and a microwave radiometer with $13$ channels and a swath of $885\unit{km}$. Together with partner satellites it observes most places every two to three hours. These are snapshots: a short storm between two passes can be missed.

Gauges, by contrast, run continuously but sample almost no area. An opening $20\unit{cm}$ wide has an area of $0.031\unit{m^2}$. One such gauge per $100\unit{km^2}$ samples one part in three billion. This is acceptable only because rainfall is correlated in space: totals over a month vary smoothly over tens of kilometres, while a thunderstorm may miss the gauge altogether. A denser network is therefore needed for short storms, small basins and mountains. Radar maps are commonly adjusted to gauges, using the pattern of one and the amounts of the other. How point values become a basin mean is the subject of [areal precipitation and design storms](areal-precipitation-and-design-storms.md).

## Common mistakes

- **Treating the gauge as the truth.** It is a good reference for rain in light wind, and a biased one for snow in strong wind.
- **Converting snow depth to water with a fixed ratio of ten.** Fresh snow varies widely in density.
- **Reading "no tip" as "no rain".** The bucket may be partly full; light rain can take hours to register.
- **Using one $Z$–$R$ relation everywhere.** Hail or melting snow returns a strong echo that would be read as extreme rain.
