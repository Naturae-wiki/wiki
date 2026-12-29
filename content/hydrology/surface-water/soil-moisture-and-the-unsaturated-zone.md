---
id: hydrology/surface-water/soil-moisture-and-the-unsaturated-zone
title: "Soil moisture and the unsaturated zone"
summary: "Water held in soil pores, soil water potential, retention curves, field capacity and wilting point, and the Richards equation."
prerequisites: [structural-engineering/geotechnical-and-hydraulic-engineering/soil-phase-relations, botany/plant-physiology/water-potential]
tags: [hydrology, soil-moisture, unsaturated-zone, richards-equation]
aliases: [umidità del suolo, zona non satura, equazione di Richards]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Water retention curve"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Water_retention_curve"
    license: "CC-BY-SA-4.0"
    note: "Retention curve, capillary and adsorptive binding, behaviour of sand and clay, hysteresis, van Genuchten formula."
  - title: "Richards equation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Richards_equation"
    license: "CC-BY-SA-4.0"
    note: "Darcy-Buckingham law, derivation from mass conservation, water capacity and diffusivity, history (Richardson 1922, Richards 1931), numerical limits."
  - title: "Field capacity"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Field_capacity"
    license: "CC-BY-SA-4.0"
    note: "Field capacity: two to three days after wetting, nominal -33 kPa, -10 kPa for sandy soils, not a true constant."
---
Lift a wet sponge out of a bowl. Water pours from it, then drips, then stops, although the sponge is still wet. To get more out you must squeeze. Soil behaves in the same way. Gravity empties the wide pores in a few days; the narrow ones keep their water, and a plant must pull harder and harder to take it. The amount of water in a soil and how strongly it is held are thus two different quantities, and most of the physics of the soil lies in the relation between them.

## Where the zone begins and ends

Dig down from the surface and the pores hold both air and water. Deeper, at the **water table**, the water in the pores is at atmospheric pressure, and below it the pores are full and the pressure is higher. The part above is the **unsaturated zone**, or *vadose zone*. Just above the water table lies the *capillary fringe*, which is nearly saturated although its water is below atmospheric pressure.

The amount of water is expressed by the **volumetric water content**

$$
\theta = \frac{V_w}{V} ,
$$

the volume of water per unit volume of soil. With the porosity $n_p$ and degree of saturation $S$ of the [soil phase relations](../../structural-engineering/geotechnical-and-hydraulic-engineering/soil-phase-relations.md), $\theta = S\,n_p$. It is not the engineers' water content $w$, a ratio of masses. For dry density $\rho_d$, $\theta = w\rho_d/\rho_w$. Hydrologists like $\theta$ because it converts at once to a depth: a layer of thickness $D$ stores $\theta D$ of water, so $\theta = 0.25$ over $1\ \mathrm{m}$ is $250\ \mathrm{mm}$.

## How strongly the water is held

The energy of soil water per unit volume, relative to free pure water, is its [water potential](../../botany/plant-physiology/water-potential.md). In unsaturated soil the important part is the **matric potential** $\Psi_m$, which is negative. Water is held by capillary menisci between grains and, in drier soil, by thin films adsorbed on their surfaces. Its absolute value is called **suction**. Divided by $\rho_w g$ it becomes the **pressure head** $h$, in metres: $-10\ \mathrm{kPa}$ is $h = -1.02\ \mathrm{m}$.

[Capillarity](../../fluid-dynamics/fluid-statics/capillarity.md) links suction to pore size. A wetted pore of diameter $d$ keeps its water up to a suction $4\gamma/d$, where $\gamma = 0.072\ \mathrm{N/m}$ is the surface tension. A suction of $33\ \mathrm{kPa}$ has therefore emptied pores wider than $8.7\ \mathrm{\mu m}$, and $1500\ \mathrm{kPa}$ those wider than $0.19\ \mathrm{\mu m}$. The second figure is only nominal, since at that suction films matter as much as menisci.

## The retention curve

The **retention curve** gives $\theta$ as a function of $h$. A common empirical form is due to van Genuchten:

$$
\theta(h) = \theta_r + \frac{\theta_s-\theta_r}{\left[1+(\alpha|h|)^n\right]^{1-1/n}} .
$$

Here $\theta_s$ is the saturated and $\theta_r$ the residual water content. The parameter $\alpha$ is roughly the inverse of the suction head at which air begins to enter, and $n>1$ describes how uniform the pores are.

![Computed van Genuchten curves for three illustrative soils, water content against suction on a logarithmic scale. Sand (solid) empties almost completely by 10 kilopascals. Loam (dashed) and clay loam (dash-dotted) release water gradually. Vertical dotted lines mark 33 kilopascals, the nominal field capacity, and 1500 kilopascals, the wilting point](../../../figures/hydrology/surface-water/water-retention-curves.svg)

The curves use illustrative parameters: $(\theta_r,\theta_s,\alpha,n)$ equal to $(0.045, 0.43, 14.5, 2.68)$ for the sand, $(0.080, 0.43, 3.6, 1.56)$ for the loam and $(0.095, 0.41, 1.9, 1.31)$ for the clay loam, with $\alpha$ in $\mathrm{m^{-1}}$. The sand has wide pores that empty together. The clay loam has pores of many sizes.

The curve is not unique. A soil that is drying holds more water at a given suction than the same soil being wetted, mainly because wide pores with narrow necks empty at one suction and refill at a lower one. This is **hysteresis**.

## Field capacity, wilting point and the water a plant can use

**Field capacity** is the water content left when rapid drainage has ended, usually two or three days after a thorough wetting. By convention it is read at $-33\ \mathrm{kPa}$, or at $-10\ \mathrm{kPa}$ in sandy soils. It is a practical index, not a true equilibrium: drainage slows but does not stop. The **permanent wilting point** is read at $-1500\ \mathrm{kPa}$, where many crops no longer recover. Their difference is the **available water capacity**.

**Worked example.** For the loam, the formula gives $\theta = 0.166$ at $-33\ \mathrm{kPa}$ and $0.090$ at $-1500\ \mathrm{kPa}$. A root zone of $0.6\ \mathrm{m}$ then holds

$$
(0.166 - 0.090)\times600\ \mathrm{mm} = 45\ \mathrm{mm}
$$

of available water. A crop using $4.5\ \mathrm{mm/day}$ would exhaust it in ten days without rain, and would suffer earlier, because [evapotranspiration](../water-cycle/evapotranspiration.md) falls before the wilting point is reached. The clay loam gives $0.2687-0.1493 = 0.119$, or $72\ \mathrm{mm}$. The sand, even with field capacity at $-10\ \mathrm{kPa}$, gives $0.004$, less than $3\ \mathrm{mm}$. This idealised coarse sand holds almost nothing for plants; natural sandy soils usually contain some finer grains and organic matter and hold more.

## Water in motion: the Richards equation

In saturated soil, Darcy's law relates the flux to the gradient of head, as in [Seepage through soils](../../structural-engineering/geotechnical-and-hydraulic-engineering/seepage-through-soils.md). Buckingham extended it to unsaturated soil by letting the conductivity depend on water content. With $z$ upwards, total head $H = h + z$ and vertical flux $q$ positive upwards,

$$
q = -K(h)\left(\frac{\partial h}{\partial z} + 1\right).
$$

$K$ falls steeply as the soil dries, because the widest pores, which carry most of the flow, empty first and the remaining paths are thin and winding. At a head of $-1\ \mathrm{m}$ a coarse sand can conduct far less than a loam, though it conducts far more when saturated.

Now consider a thin horizontal slice from $z$ to $z+\dd z$, with rigid soil and constant water density. The water stored per unit area is $\theta\,\dd z$, and it changes by what enters below minus what leaves above, minus the uptake by roots $U$ per unit volume and time:

$$
\frac{\partial\theta}{\partial t}\,\dd z = q(z) - q(z+\dd z) - U\,\dd z
\quad\Longrightarrow\quad
\frac{\partial\theta}{\partial t} = -\frac{\partial q}{\partial z} - U .
$$

Insert the flux:

$$
\frac{\partial\theta}{\partial t} = \frac{\partial}{\partial z}\left[K(h)\left(\frac{\partial h}{\partial z}+1\right)\right] - U .
$$

This is the **Richards equation** in one dimension, published by Lorenzo Richards in 1931; Lewis Fry Richardson had given it in 1922. The retention curve closes it by relating $\theta$ to $h$. The $1$ is gravity, the other term capillarity. Because $K$ and $\theta$ depend so strongly on $h$, the equation is strongly nonlinear and is usually solved numerically, with a fine grid near the surface. It assumes that air escapes freely and that the soil acts as one continuum, so it misses rapid flow down cracks and root channels.

**Limit cases.** At rest $q = 0$ and $\partial h/\partial z = -1$: pressure head falls one metre for each metre above the water table. If instead $h$ is uniform with depth, the gradient is gravity alone and $q = -K(h)$, slow drainage.

## Which way does the water go?

A **tensiometer** is a water-filled tube with a porous cup that reads $h$ in place. Suppose two of them give $h = -2.0\ \mathrm{m}$ at $0.5\ \mathrm{m}$ depth and $h = -1.2\ \mathrm{m}$ at $1.0\ \mathrm{m}$. The total heads are $-2.5$ and $-2.2\ \mathrm{m}$, so

$$
q = -K\,\frac{-2.5-(-2.2)}{0.5} = +0.6\,K .
$$

The water moves *upwards*, towards the drying roots. Tensiometers work only to suctions below about one atmosphere, since the water in them would otherwise boil or draw in air. Water content is measured by drying and weighing samples, or by probes that sense the high permittivity of water; microwave satellites sense only the top few centimetres.

## Common mistakes

- **"Water flows from wet soil to dry soil."** It flows down the total head. A clay can be wetter than a sand beside it and still take water from it.
- **"All water in the soil is available."** At the wilting point the clay loam still holds 15% of its volume.
- **"Coarse soil always drains faster."** Only while it is wet. A dry sand layer under a loam can hold up water until the loam above is nearly saturated.

The equation is the starting point for [infiltration](infiltration.md) and for [groundwater recharge](../groundwater/groundwater-recharge.md).
