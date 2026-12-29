---
id: geology/field-methods/remote-sensing-in-geology
title: "Remote sensing in geology"
summary: "Satellite and airborne imagery, multispectral mineral mapping, lidar and radar interferometry for geological mapping and hazards."
prerequisites: [geology/field-methods/geological-maps]
tags: [geology, remote-sensing, insar, lidar, mineral-mapping]
aliases: ["telerilevamento", "telerilevamento geologico", "interferometria radar"]
references:
  - title: "Remote sensing in geology"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Remote_sensing_in_geology
    license: CC-BY-SA-4.0
    note: "Checked: atmospheric windows, resolution trade-off, spectral features, ASTER indices, radar penetration of dry sand, need for field checks."
  - title: "Interferometric synthetic-aperture radar"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Interferometric_synthetic-aperture_radar
    license: CC-BY-SA-4.0
    note: "Checked: half-wavelength fringe, line-of-sight sensitivity, error sources, persistent scatterers, missions, Landers 1992."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

From a hilltop a geologist sees one valley; from an aircraft or a satellite, a whole fold belt. **Remote sensing** studies the ground by means of the electromagnetic radiation that it reflects or emits, without touching it. It answers two different questions. *What is the surface made of?* The answer lies in the brightness at different wavelengths. *Where is the surface, and has it moved?* The answer lies in the travel time of the radiation, or in its phase.

Only about a quarter of the Earth's surface is exposed land, and much of that is hidden by plants, soil or ice. For the rest, remote sensing is fast, covers large areas evenly, and reaches places that are too dangerous or remote to walk. It extends the [geological map](geological-maps.md), but does not replace the hammer.

## Windows and instruments

The atmosphere is transparent only in certain bands. Three matter most here:

| Window | Wavelength | Source of the signal | Geological use |
|---|---|---|---|
| visible and near infrared | $0.4$ to $3\unit{\mu m}$ | reflected sunlight, or a laser | minerals, landforms, elevation |
| thermal infrared | $3$ to $14\unit{\mu m}$ | mostly emission by the ground | rock type, hot ground |
| microwave | millimetres to metres | radar sent by the sensor | roughness, moisture, movement |

The limits are rounded, and inside them water vapour still blocks some narrower bands, for example from about $5$ to $8\unit{\mu m}$. The sources of the first two follow from [blackbody radiation](../../statistical-mechanics/quantum-statistics/blackbody-radiation.md). The peak wavelength is about $2898\unit{\mu m\,K}/T$: $0.48\unit{\mu m}$ for the Sun at roughly $6000\unit{K}$, and $9.7\unit{\mu m}$ for ground at $300\unit{K}$. A **passive** sensor uses such natural radiation. An **active** one, such as lidar or radar, supplies its own and works at night. Radar also sees through cloud.

There is a trade-off. Splitting the light into narrower bands, or into smaller pixels, leaves less energy for each measurement. A sensor cannot have the best spatial and the best spectral resolution at the same time.

## Mineral mapping from spectra

**Reflectance** is the fraction of incoming light that a surface sends back. Plotted against wavelength, it shows dips where minerals absorb. Iron oxides absorb blue and green light, which makes them red, and can absorb again near $0.85$ to $0.90\unit{\mu m}$. Water absorbs near $1.4$ and $1.9\unit{\mu m}$, hydroxyl groups near $1.4\unit{\mu m}$, and many clay minerals near $2.2\unit{\mu m}$. The main bands of quartz and other silicates lie in the thermal infrared.

A **multispectral** scanner records a few broad bands, a **hyperspectral** one a great many narrow ones, enough to compare each pixel with a library of laboratory spectra.

Raw brightness is misleading, because a slope facing the Sun is brighter than a shaded slope of the same rock. A **band ratio** removes most of this effect. For a rough surface the measured radiance in band $i$ is approximately

$$
L_i = c\,E_i\,R_i\cos\theta_s ,
$$

where $E_i$ is the solar illumination in that band, $R_i$ the reflectance, $\theta_s$ the angle between the Sun and the normal to the slope, and $c$ a constant. In the ratio of two bands,

$$
\frac{L_1}{L_2} = \frac{E_1R_1}{E_2R_2} ,
$$

the slope has cancelled. Suppose that a rusty soil reflects $0.30$ in red and $0.10$ in blue, with equal illumination in both. On a slope with $\cos\theta_s = 0.9$ the signals are proportional to $0.27$ and $0.09$, on one with $0.3$ to $0.09$ and $0.03$. The brightness differs by a factor of three, but the ratio is $3$ on both. The cancellation fails if light scattered by the air is not subtracted first, because that adds to $L_i$ instead of multiplying it.

Ratios also work in the thermal bands. For the ASTER satellite instrument, band 13 divided by band 14 is used as a carbonate index, and band 12 divided by band 13 as an index of [mafic](../igneous-rocks-and-volcanism/classification-of-igneous-rocks.md) rock.

## Lidar: the shape of the ground

A [lidar](../../robotics/perception-and-navigation/stereo-vision-and-lidar.md) times laser pulses. The distance is $r = ct/2$, where $c$ is here the speed of light, so $1\unit{ns}$ of delay corresponds to $15\unit{cm}$. From an aircraft $1000\unit{m}$ above the ground the echo returns after $6.7\unit{\mu s}$.

In a forest one pulse can give several echoes, from the leaves, the branches and, through a gap, the soil. Keeping only the lowest points gives a model of the bare ground. Fault scarps, old landslides and moraines that are invisible in a photograph of the trees can then be mapped from their shape. Where no light reaches the soil, there is no ground point, and the model is only an interpolation.

## Radar interferometry: movement of centimetres

**InSAR** compares two radar images of the same place, taken from almost the same position at different times. As in a [Michelson interferometer](../../optics/wave-optics/michelson-interferometer.md), the phase of the returning wave depends on the distance travelled. If the ground moves so that the distance to the satellite (the range) grows by $\Delta r$, the path grows by $2\Delta r$, once each way. With radar wavelength $\lambda$ the phase changes by

$$
\Delta\varphi = \frac{4\pi}{\lambda}\,\Delta r ,
$$

here taken as positive for motion away from the satellite. One full cycle, a **fringe**, corresponds to $\Delta r = \lambda/2$. For C-band radar, with $\lambda \approx 5.6\unit{cm}$, that is $2.8\unit{cm}$.

Only motion along the line of sight counts. If the radar looks down at an angle $\theta$ from the vertical, ground that sinks by $u$ has $\Delta r = u\cos\theta$.

**Example.** Pumping lowers a basin by $10\unit{cm}$ at its centre, and $\theta = 35^\circ$. Then $\Delta r = 8.2\unit{cm}$, or $2.9$ fringes. If instead the ground sinks steadily by $10\unit{mm}$ per year, one fringe takes $3.4$ years.

![Computed example, not a measurement: a bowl of subsidence 10 cm deep seen by a C-band radar at 35 degrees from the vertical. Left: the phase, in grey steps, repeats after each fringe and gives rings. Right: the increase in range along the dashed line, which passes two full fringes and ends just short of a third](../../../figures/geology/field-methods/insar-fringes.svg)

The phase is known only within one cycle. Counting rings from a point assumed to be stable, called **unwrapping**, turns it into displacement. The result is relative to that point.

To separate vertical from horizontal motion, combine passes that look from two sides. Let one pass look towards the east and the other towards the west, both at $\theta$. With $u_E$ the eastward and $u_z$ the upward motion, $\Delta r = -u_z\cos\theta \pm u_E\sin\theta$. If $\Delta r$ is $5.0$ and $3.0\unit{cm}$ at $\theta = 35^\circ$, half the sum gives $u_z = -4.9\unit{cm}$ and half the difference gives $u_E = 1.7\unit{cm}$. North-south motion is hardly seen by satellites in near-polar orbits.

InSAR was first applied to an earthquake at Landers, California, in 1992. The European satellites Sentinel-1A and 1B, launched in 2014 and 2016, together provided images every six days until 1B failed in December 2021. The method maps slip in [earthquakes](../../geophysics/solid-earth/earthquake-seismology.md), swelling of [volcanoes](../igneous-rocks-and-volcanism/volcanic-hazards-and-monitoring.md), subsidence over mines and oil fields, and slow [landslides](../geomorphology/mass-wasting.md).

## Common mistakes and limits

- **Skipping the ground check.** A spectrum describes the outermost layer. A thin crust of weathering, dust or lichen can hide the rock below. Field samples decide what a colour on the image means.
- **Forgetting mixed pixels.** A pixel $30\unit{m}$ wide covers $900\unit{m^2}$ and usually averages several materials.
- **Reading every fringe as movement.** Water vapour delays the radar wave, and errors in topography or orbit also leave fringes. A signal that persists in many image pairs is more convincing.
- **Expecting InSAR to work everywhere.** Growing plants, ploughing or snow change the scatterers within a pixel, and the phase becomes random. **Persistent scatterer** methods use only points that stay stable, such as buildings and bare rock.
- **Expecting to see underground.** Most signals come from the surface. An exception is long-wave radar, which can penetrate $1$ to $2\unit{m}$ of very dry sand and has revealed old river courses beneath the Sahara.

The images suggest where to go, and [fieldwork](geological-fieldwork.md) tests what they suggest. The same methods are the main source of geology for [other planets](../../planetary-science/surfaces-and-impacts/remote-sensing-of-planetary-surfaces.md), where samples are few.
