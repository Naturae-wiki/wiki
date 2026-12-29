---
id: oceanography/waves-and-tides/storm-surges
title: "Storm surges"
summary: "Sea-level rise driven by wind stress and low pressure in storms, the effect of shelf shape, and surge forecasting."
prerequisites: [oceanography/circulation/ekman-transport, meteorology/weather-systems/tropical-cyclones]
tags: [oceanography, storm-surge, wind-setup, inverse-barometer, coastal-flooding, forecasting]
aliases: [onda di tempesta, marea di tempesta, sovralzo di tempesta]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Storm surge"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Storm_surge"
    license: "CC-BY-SA-4.0"
    note: "Definition, mechanisms, 10 mm per hPa, Florida shelf widths and depths, measurement, SLOSH and its 20% accuracy, surge heights and deaths of the storms named."
---

Blow across a full cup of tea and the liquid stands a little higher at the far rim. A storm does the same to a shallow sea: the wind pushes water towards the coast, where it cannot go on, and the level rises until the slope of the surface pushes back as hard as the wind. The low air pressure of the storm adds its share. The result is a **storm surge**, a rise of the sea by some decimetres to several metres that lasts from hours to days. In a tropical cyclone this flood can be deadlier than the wind.

## Surge, storm tide and waves

Three quantities are often confused.

- The **surge** is the difference between the observed water level and the level predicted for the [tide](ocean-tides.md) alone, both averaged over the short wind waves.
- The **storm tide** is the total level, tide plus surge, above a fixed reference. It decides whether a dyke is overtopped, so the hour of landfall matters.
- **Wave run-up** is the additional height reached by individual waves on a slope. It explains some of the highest marks found after storms. For the 1899 cyclone Mahina, in Australia, a mark at about $13\unit{m}$ has been attributed largely to run-up, although this remains debated.

## The balance of forces

Take $x$ towards the coast, still-water depth $h(x)$ and surface elevation $\eta(x)$. A water column with unit base has thickness $H=h+\eta$ and density $\rho$. Assume a steady state with no net flow towards the coast, uniform density and hydrostatic pressure, and neglect for the moment the Earth's rotation and the stress at the bottom. Three horizontal forces act on the column:

- the wind stress $\tau_x$ on its upper face, in $\mathrm{N/m^2}$;
- the force due to the surface slope, $-\rho gH\,\dd\eta/\dd x$;
- the force due to the gradient of air pressure $p_\text{a}$, transmitted to all depths: $-H\,\dd p_\text{a}/\dd x$.

Setting the sum to zero and dividing by $\rho gH$,

$$
\frac{\dd\eta}{\dd x}=\frac{\tau_x}{\rho g(h+\eta)}-\frac{1}{\rho g}\frac{\dd p_\text{a}}{\dd x}.
$$

The two terms behave very differently.

**Pressure.** The second integrates at once: $\Delta\eta=-\Delta p_\text{a}/(\rho g)$, whatever the depth. For $1\unit{hPa}$ this is $100/(1025\times9.81)=0.0099\unit{m}$. The sea rises by about $1\unit{cm}$ for every hectopascal that the air pressure falls, the **inverse barometer** effect. A deep cyclone, $60\unit{hPa}$ below its surroundings, lifts the sea by $0.6\unit{m}$.

**Wind.** The first term contains the depth in the denominator. The same wind tilts shallow water far more than deep water, because its force is shared among less mass. The stress grows as the square of the wind speed $U$ (measured at a height of $10\unit{m}$):

$$
\tau=\rho_\text{a}C_\text{D}U^2,
$$

with $\rho_\text{a}\approx1.2\unit{kg/m^3}$ and a drag coefficient $C_\text{D}$ of a few thousandths. At hurricane speeds $C_\text{D}$ is not well known; $2.5\times10^{-3}$ is used below as a representative value.

## Why the shape of the shelf matters

Let the depth decrease uniformly from $h_0$ to $h_1$ over a shelf of width $L$, and take $\eta\ll h$ and a constant onshore wind. Then $\dd x=-L\,\dd h/(h_0-h_1)$ and

$$
\Delta\eta=\frac{\tau}{\rho g}\int_0^L\frac{\dd x}{h}=\frac{\tau L}{\rho g\,(h_0-h_1)}\ln\frac{h_0}{h_1}.
$$

The set-up is proportional to the **width** of the shelf. For a flat bottom, $h_1\to h_0$, the logarithm tends to $(h_0-h_1)/h_0$ and the formula becomes $\tau L/(\rho gh_0)$, as it should.

**Worked example: the two sides of Florida.** Off Palm Beach, on the Atlantic side, the depth reaches $180\unit{m}$ only $7\unit{km}$ from the shore. On the Gulf side the edge of the shelf can be more than $160\unit{km}$ away. Compare two idealised shelves that both rise from $180$ to $5\unit{m}$, with widths of $7$ and $160\unit{km}$, under a wind of $40\unit{m/s}$. The stress is $\tau=1.2\times0.0025\times1600=4.8\unit{Pa}$, and

$$
\Delta\eta_{160}=\frac{4.8\times1.6\times10^5}{1025\times9.81\times175}\ln36=1.6\unit{m},\qquad
\Delta\eta_{7}=0.07\unit{m}.
$$

Integrating the full equation, with $h+\eta$ in the denominator, lowers the first value to $1.5\unit{m}$. With the pressure effect of a $60\unit{hPa}$ deficit the totals are about $2.1$ and $0.7\unit{m}$. On the narrow shelf pressure dominates, on the wide one the wind. This does not make the steep coast safe, because larger waves reach it.

![Left: wind set-up along two idealised shelves rising from 180 m to 5 m of depth, for an onshore wind of 40 m/s; most of the rise occurs in the last, shallowest stretch. Right: set-up at the 5 m contour against wind speed. Computed from the balance in the text with a drag coefficient of 0.0025](../../../figures/oceanography/waves-and-tides/wind-setup-on-wide-and-narrow-shelves.svg)

These are orders of magnitude for a steady, uniform wind. Observed peaks can be much higher: Katrina, in 2005, raised the sea by about $8.5\unit{m}$ on the coast of Mississippi, where wide shallow water, a very large storm and a coast that hinders the escape of water acted together. In New York, Sandy produced $4.3\unit{m}$ in 2012.

## Rotation, waves and motion of the storm

**Rotation.** In water much deeper than the layer stirred by the wind, the [Ekman transport](../circulation/ekman-transport.md) is at right angles to the wind, not along it. A wind blowing *along* a coast can therefore raise the sea. In the northern hemisphere this happens with the coast on the right of the wind: water is carried towards it until the slope balances the Coriolis force on the alongshore current $v$,

$$
g\,\frac{\dd\eta}{\dd x}=fv .
$$

At $35^\circ$ of latitude $f=8.4\times10^{-5}\unit{s^{-1}}$, and a current of $1\unit{m/s}$ over a width of $100\unit{km}$ holds up $0.85\unit{m}$. In very shallow water friction acts through the whole depth and the direct push of the wind prevails.

**Breaking waves** carry momentum towards the shore. When they lose it in the surf zone, they add a further *wave set-up*.

**Motion of the storm.** The balance above needs time to form: a long wave crosses a shelf of width $L$ in a time of order $L/\sqrt{gh}$, about $2$ hours for $160\unit{km}$ and a mean depth of $50\unit{m}$. A fast storm may not leave that much. A pressure pattern moving at speed $U_\text{s}$ over uniform depth can, on the other hand, excite a larger response. For long waves $\partial u/\partial t=-g\,\partial(\eta-\eta_0)/\partial x$ and $\partial\eta/\partial t=-h\,\partial u/\partial x$, where $\eta_0$ is the static inverse-barometer level. If everything moves rigidly with the storm, the time derivative is $-U_\text{s}\,\partial/\partial x$. Then $u=U_\text{s}\eta/h$ and $U_\text{s}u=g(\eta-\eta_0)$, so

$$
\eta=\frac{\eta_0}{1-U_\text{s}^2/(gh)} .
$$

For $U_\text{s}=10\unit{m/s}$ and $h=50\unit{m}$ the static level is multiplied by $1.26$. The formula diverges when the storm keeps pace with the free wave; in reality friction and the finite size of the shelf limit the growth. On the side of a cyclone where the winds and the motion of the storm add, the right-hand side in the northern hemisphere, the surge is usually higher.

## Observation and forecasting

Tide gauges give the surge as a residual, after subtraction of the predicted tide. Because gauges are sparse and may fail, pressure sensors are placed along the coast before landfall, and surveyors map high-water marks afterwards. The residual is not purely meteorological. Set-up varies as $1/H$, so the same wind raises the sea more at low tide than at high tide, and the surge in turn changes the speed of the tide.

Forecasts solve the depth-averaged equations of motion on a grid that includes the sea floor, bays, rivers and low-lying land, driven by the wind and pressure of the forecast storm. The model SLOSH, used by the United States National Hurricane Center, describes a cyclone by its central pressure, size, track, forward speed and winds. It is quoted as accurate to within $20\%$ when these are right. The track matters greatly: a shift of some tens of kilometres exchanges onshore for offshore wind at a given town. Many runs with varied tracks and intensities are therefore combined, giving probabilities or worst-case maps for evacuation plans.

[Extratropical cyclones](../../meteorology/weather-systems/extratropical-cyclones.md) are weaker but larger and longer-lived. Their surges may stay high through several tides, as in Chesapeake Bay in November 2009.

The stakes are high on low, densely inhabited coasts with wide shelves. The 1970 Bhola cyclone in the Bay of Bengal, with the deadliest surge on record, killed up to 500,000 people. A rise in mean sea level increases the total height reached by a given surge.

## Common mistakes

- **Blaming low pressure for everything.** It gives about a centimetre per hectopascal. Surges of several metres on wide shelves are mainly the work of the wind.
- **Ranking storms by maximum wind alone.** Size, track, speed and above all the shelf count as much.
- **Adding set-ups computed for the undisturbed depth.** When $\eta$ is comparable with $h$, the equation must be solved with $h+\eta$.
- **Calling it a [tsunami](tsunamis.md).** A tsunami is a free wave that leaves its source; a surge is mainly held up by the storm above it, although part of it can travel on along the coast as a free long wave.
