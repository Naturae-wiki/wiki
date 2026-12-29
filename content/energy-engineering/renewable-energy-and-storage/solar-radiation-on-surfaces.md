---
id: energy-engineering/renewable-energy-and-storage/solar-radiation-on-surfaces
title: "Solar radiation on surfaces"
summary: "Position of the Sun, direct and diffuse radiation, air mass, and the best tilt of a panel."
prerequisites: [thermodynamics/temperature-and-heat/thermal-radiation]
tags: [solar-energy, irradiance, air-mass, sun-position]
aliases: [radiazione solare sulle superfici, massa d'aria, inclinazione ottimale dei pannelli]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Air mass (solar energy)"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Air_mass_(solar_energy)"
    license: CC-BY-SA-4.0
    note: "Checked: definition of air mass, plane-parallel formula good to about 75 degrees, about 38 at the horizon, AM1.5 at 48.2 degrees, diffuse taken as 10% of direct."
---

A solar panel lying flat in winter catches little, even under a clear sky. The low Sun spreads each beam over a long strip of ground, and its light has crossed a long slant of air on the way. Tilting the panel towards the Sun cures the first problem but not the second. To predict what a surface receives we therefore need three things: where the Sun is, how much its beam is weakened by the air, and at what angle the beam meets the surface. To these we add the light that arrives from the rest of the sky.

## Quantities and the position of the Sun

The **irradiance** is the power of radiation per unit area of a surface, in $\mathrm{W/m^2}$. Its integral over time is the **irradiation**, in $\mathrm{J/m^2}$ or $\mathrm{kWh/m^2}$. Above the atmosphere, a surface facing the Sun receives on average $E_0 = 1361\unit{W/m^2}$, as computed for [thermal radiation](../../thermodynamics/temperature-and-heat/thermal-radiation.md) from the Sun. At the ground there are two main parts:

- **direct** or beam radiation $E_b$, which comes straight from the Sun's disc and is quoted for a surface facing the Sun;
- **diffuse** radiation $E_d$, scattered by air and clouds, which arrives from the whole sky and is quoted for a horizontal surface.

The Sun's direction is fixed by three angles, defined as in [celestial coordinates](../../astrophysics/observational-foundations/celestial-coordinates.md).

- $\varphi$ is the latitude, positive north.
- $\delta$ is the Sun's **declination**, its angle north of the celestial equator. It swings between $+23.44^\circ$ at the June solstice and $-23.44^\circ$ at the December solstice.
- $H$ is the **hour angle**, zero at solar noon and growing by $15^\circ$ per hour in the afternoon.

Take three perpendicular unit vectors: $\vers{P}$ towards the north celestial pole, $\vers{Q}$ towards the point where the celestial equator crosses the meridian, and $\vers{W}$ towards the west. The direction of the Sun is

$$
\vers{s} = \cos\delta\cos H\,\vers{Q} + \cos\delta\sin H\,\vers{W} + \sin\delta\,\vers{P} .
$$

The zenith at latitude $\varphi$ lies on the meridian, at the angle $\varphi$ from $\vers{Q}$ towards the pole, so $\vers{Z} = \cos\varphi\,\vers{Q} + \sin\varphi\,\vers{P}$. The sine of the Sun's altitude $a$ is the [dot product](../../geometry/vector-algebra/dot-product.md) of the two:

$$
\sin a = \vers{s}\cdot\vers{Z} = \sin\varphi\sin\delta + \cos\varphi\cos\delta\cos H .
$$

At noon this gives $a = 90^\circ - |\varphi - \delta|$. Setting $a = 0$ gives sunset at $\cos H_0 = -\tan\varphi\tan\delta$, and the day lasts $2H_0/15^\circ$ hours. At $45^\circ$ the result is $15.4\unit{h}$ in June and $8.6\unit{h}$ in December.

![Left: altitude of the Sun against its direction at latitude 45 degrees north, for the solstices and the equinoxes; the dots are three hours apart, with noon in the middle. Right: yearly irradiation of a plane facing south against its tilt, in the simple sky model of the text, for a sky always clear and for clouds during 50 and 80 percent of the time. The dots mark the best tilt.](../../../figures/energy-engineering/renewable-energy-and-storage/sun-paths-and-yearly-tilt.svg)

## Air mass and the clear-sky beam

The **air mass** $\mathrm{AM}$ is the length of the beam's path through the atmosphere divided by the length for a Sun at the zenith. If the atmosphere is treated as a flat layer of thickness $h$, the slanted path is $h/\sin a$, so

$$
\mathrm{AM} = \frac{1}{\sin a} .
$$

Outside the atmosphere $\mathrm{AM} = 0$. The spectrum used to rate solar cells is AM1.5, which corresponds to $a = 41.8^\circ$. The flat layer is a good approximation until the Sun is about $15^\circ$ above the horizon. At the horizon it predicts an infinite path, whereas the curved atmosphere gives about $38$.

If all wavelengths were weakened equally, the beam would fall by the same factor for each unit of air mass. In reality the most strongly scattered and absorbed wavelengths are removed first, and the remaining light passes more easily. An empirical fit for a clear sky at sea level includes this:

$$
E_b \approx E_0 \times 0.7^{\,\mathrm{AM}^{0.678}} .
$$

It gives $953\unit{W/m^2}$ for the Sun overhead, $851$ at AM1.5, $769$ at AM2 and $423$ at an altitude of $10^\circ$. Haze, water vapour and height above sea level change these values. On a clear day the diffuse part is often taken as $E_d \approx 0.1\,E_b$.

## Irradiance on a tilted plane

A beam of cross-section $S$ carries the power $E_bS$. On a surface whose normal makes the **angle of incidence** $\theta$ with the beam, it covers the area $S/\cos\theta$. The irradiance is therefore $E_b\cos\theta$, if $\cos\theta > 0$. Otherwise the beam strikes the back.

Consider a plane in the northern hemisphere tilted by $\beta$ from the horizontal towards the south. Tilting turns the normal in the meridian plane, from the zenith towards the equator by $\beta$. The normal then points where the zenith would be at latitude $\varphi - \beta$. So we only have to replace $\varphi$ in the altitude formula:

$$
\cos\theta = \sin(\varphi - \beta)\sin\delta + \cos(\varphi - \beta)\cos\delta\cos H .
$$

The diffuse parts depend on how much of the sky the plane sees. For a sky of uniform brightness, the [view factor](../engineering-heat-transfer/radiation-between-surfaces.md) from the plane to the sky is $(1 + \cos\beta)/2$, and to the ground $(1 - \cos\beta)/2$. Let $\rho_g$ be the reflectance of the ground, about $0.2$ for grass or soil. The ground receives $E_h = E_b\sin a + E_d$ and scatters back $\rho_gE_h$. The total on the plane is

$$
E = E_b\cos\theta + E_d\,\frac{1 + \cos\beta}{2} + \rho_g\,E_h\,\frac{1 - \cos\beta}{2} .
$$

## Worked example

Take $\varphi = 45^\circ$, a clear equinox day ($\delta = 0$), three hours after noon ($H = 45^\circ$), and a plane facing south with $\beta = 35^\circ$.

1. **Altitude.** $\sin a = \cos45^\circ\cos45^\circ = 0.500$, so $a = 30^\circ$ and $\mathrm{AM} = 2$.
2. **Beam.** $E_b = 1361 \times 0.7^{1.60} = 769\unit{W/m^2}$ and $E_d = 77\unit{W/m^2}$.
3. **Incidence.** $\cos\theta = \cos10^\circ\cos45^\circ = 0.696$, so the beam contributes $536\unit{W/m^2}$.
4. **Sky.** $77 \times 0.910 = 70\unit{W/m^2}$.
5. **Ground.** $E_h = 385 + 77 = 462\unit{W/m^2}$, and $0.2 \times 462 \times 0.090 = 8\unit{W/m^2}$.

The total is $614\unit{W/m^2}$, a third more than on level ground. The same steps at noon give the table below, in $\mathrm{W/m^2}$.

| Clear noon at 45° N | Level | Tilt 35° | Vertical, south |
|---|---|---|---|
| June solstice | 964 | 1013 | 487 |
| Equinox | 700 | 945 | 726 |
| December solstice | 315 | 629 | 692 |

The vertical wall receives more in December than in June, because the June Sun passes high above it.

## The best tilt

For one moment, the beam is caught best when the plane faces the Sun, $\theta = 0$. A fixed plane needs a compromise. At the equinoxes the noon Sun is on the celestial equator, and $\beta = \varphi$ faces it. This is the origin of the rule "tilt equal to latitude", but the yearly optimum is usually lower, for two reasons. The days are longer in summer, when the Sun is high. And diffuse light favours a plane that sees more of the sky.

The right panel of the figure adds up a whole year at $45^\circ$. With a sky that is always clear the best tilt is $39^\circ$. Suppose instead that clouds cover the sun during a fraction of the time, spread evenly over the year, and let through a quarter of the clear-sky total, all diffuse. With clouds half of the time the best tilt is $36^\circ$, where the plane receives $1340\unit{kWh/m^2}$ in a year, and with clouds $80\%$ of the time $28^\circ$. The maximum is broad: a tilt $15^\circ$ away from it costs less than $3\%$. Real sites have cloudier and clearer seasons, so designers use measured hourly data.

## Checks, mistakes and limits

- **Level plane.** For $\beta = 0$ the formula gives $\cos\theta = \sin a$ and no light from the ground, as it must.
- **Equator at the equinox.** $\sin a = \cos H$: the Sun rises due east, passes overhead and sets due west, with twelve hours of day.
- **Clock time is not solar time.** Longitude within the time zone, summer time and the equation of time shift solar noon, often by an hour or more.
- **Beam and horizontal values.** $E_b$ on a plane facing the Sun and $E_b\sin a$ on the ground are different quantities. Data files usually contain both.
- **Using $E_b\cos\theta$ with a negative cosine.** Set it to zero. In summer, for example, the early Sun is north of east and lights the back of a south-facing plane.
- **Uniform sky.** The real sky is brighter near the Sun and near the horizon, so the formula tends to underestimate tilted planes that face the Sun under a clear sky.
- **Southern hemisphere.** Planes face north, and the seasons are exchanged.

The irradiance $E$ on the plane is the input of [photovoltaic systems](photovoltaic-systems.md) and of flat collectors in [solar thermal energy](solar-thermal-energy.md). Strongly concentrating collectors can use only $E_b$. Averaged over the globe, the same sunlight sets the [Earth's radiative balance](../../geophysics/climate-and-energy/earths-radiative-balance.md).
