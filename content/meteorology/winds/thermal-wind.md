---
id: meteorology/winds/thermal-wind
title: "Thermal wind"
summary: "How horizontal temperature gradients make the geostrophic wind change with height, and warm and cold advection."
prerequisites: [fluid-dynamics/geophysical-and-astrophysical-fluid-dynamics/geostrophic-balance, meteorology/atmosphere/hypsometric-equation]
tags: [meteorology, thermal-wind, geostrophic-wind, wind-shear, temperature-advection]
aliases: ["vento termico", "avvezione termica"]
references:
  - title: "Thermal wind"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Thermal_wind
    license: CC-BY-SA-4.0
    note: "Checked: definition as a difference of geostrophic winds, vector equation with mean layer temperature, veering and backing rules, origin of the name, link with jet streams."
  - title: "Jet stream"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Jet_stream
    license: CC-BY-SA-4.0
    note: "Checked: jets near the tropopause, strongest where temperature contrasts are greatest, typical width, measured speeds of 400 km/h."
  - title: "Radiosonde"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Radiosonde
    license: CC-BY-SA-4.0
    note: "Checked: balloon soundings give pressure, temperature and wind; wind found by tracking or GPS."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

At middle latitudes a gentle wind at the ground often lies below a westerly several times stronger at the height where airliners fly. The reason is not mainly that friction is absent up there. It is that the air towards the pole is colder. Cold air is dense, so pressure falls quickly with height inside it, while in warm air it falls slowly. A pressure difference between south and north therefore grows with height, and the wind that balances it grows too. The thermal wind makes this statement exact. It also works in reverse: from the wind at two levels we can tell where the cold air lies and whether it is coming our way.

## Thickness and the slope of pressure surfaces

Picture two surfaces of constant pressure, one low and one high. By the [hypsometric equation](../atmosphere/hypsometric-equation.md), the vertical distance between them, the **thickness**, is

$$
Z_2 - Z_1 = \frac{R\bar T}{g}\ln\frac{p_1}{p_2},
$$

where $R = 287\unit{J/(kg\,K)}$ is the gas constant of dry air, $\bar T$ the mean temperature of the layer in kelvin (averaged in $\ln p$), and $p_1 > p_2$. Between $850$ and $500\unit{hPa}$ each kelvin adds $15.5\unit{m}$. If the layer is $10\unit{K}$ warmer at one place than at another, it is $155\unit{m}$ thicker there.

Suppose the lower surface is level. The upper one must then slope down towards the cold air, and higher surfaces slope more, as long as the contrast has the same sign. By [geostrophic balance](../../fluid-dynamics/geophysical-and-astrophysical-fluid-dynamics/geostrophic-balance.md) the wind is proportional to the slope,

$$
\vec v_g = \frac gf\,\uK\times\nabla_pZ,
$$

with $f$ the Coriolis parameter, $\uK$ the upward unit vector and $\nabla_p$ the horizontal gradient taken along a pressure surface. A steeper slope means a stronger wind.

## The thermal wind equation

The **thermal wind** $\vec v_T$ of a layer is the geostrophic wind at its top minus the geostrophic wind at its bottom. Subtracting the balance at the two levels gives

$$
\vec v_T = \vec v_g(p_2) - \vec v_g(p_1) = \frac gf\,\uK\times\nabla_p(Z_2 - Z_1).
$$

The thermal wind is related to thickness as the geostrophic wind is to height. Insert the hypsometric equation; $\ln(p_1/p_2)$ is constant because the levels are fixed:

$$
\vec v_T = \frac Rf\ln\frac{p_1}{p_2}\;\uK\times\nabla_p\bar T .
$$

The product with $\uK$ turns the temperature gradient, which points towards warm air, by $90^\circ$ counterclockwise. So the thermal wind blows along the isotherms of the layer mean, with **cold air on its left in the northern hemisphere** and on its right in the southern, where $f < 0$. Crowded isotherms mean a large change of wind.

The local form, for a thin layer, is

$$
\frac{\partial\vec v_g}{\partial z} = \frac{g}{fT}\,\uK\times\nabla_pT .
$$

For a contrast of $10\unit{K}$ in $1000\unit{km}$ at $45^\circ$ ($f = 1.03\times10^{-4}\unit{s^{-1}}$) and $T = 260\unit{K}$, the geostrophic wind changes by $3.7\unit{m/s}$ per kilometre of height.

The name was proposed by the British meteorologist Ernest Gold. It is often called misleading, because the quantity is a difference between two winds. Two terms go with it. In a **barotropic** atmosphere there is no temperature gradient along pressure surfaces, so the geostrophic wind is the same at all heights. In a **baroclinic** one there is, and the wind changes with height.

## Westerlies and the jet stream

On average both hemispheres are colder towards the pole through most of the troposphere. In the north cold air on the left of the thermal wind means that $\vec v_T$ points east. In the south the cold air lies to the south, on the right, and $\vec v_T$ again points east. Westerly wind therefore increases with height in both hemispheres.

With $10\unit{K}$ per $1000\unit{km}$ at $45^\circ$, the increase from $1000$ to $250\unit{hPa}$ is

$$
\frac{287}{1.03\times10^{-4}}\times10^{-5}\times\ln4 \approx 39\unit{m/s}.
$$

If the contrast is twice as sharp, as in a strong frontal zone, it is $77\unit{m/s}$. These are the speeds of [jet streams](../general-circulation/jet-streams.md), narrow bands a few hundred kilometres wide in which $400\unit{km/h}$ ($111\unit{m/s}$) has been measured. The jet has its core near the tropopause because the temperature contrast usually reverses above it: over the tropics the tropopause is high and very cold, so the lower stratosphere is warmer on the poleward side. The thermal wind changes sign, and the westerly weakens again.

## Warm and cold advection

**Temperature advection** is the rate at which the wind brings in air of another temperature. At a fixed place it contributes

$$
\left(\frac{\partial T}{\partial t}\right)_\text{adv} = -\vec v\cdot\nabla_pT .
$$

It is positive (warm advection) when the wind blows from warm towards cold air. The thermal wind lets us find it from wind alone. Solving the equation above for the gradient gives $\nabla_p\bar T = -\dfrac{f}{R\ln(p_1/p_2)}\,\uK\times\vec v_T$. Insert it with $\vec v = \vec v_1$, the wind at the lower level, and use $\vec v_1\cdot(\uK\times\vec v_1) = 0$:

$$
-\vec v_1\cdot\nabla_p\bar T = \frac{f}{R\ln(p_1/p_2)}\;v_1v_2\sin\beta ,
$$

where $v_1$ and $v_2$ are the speeds below and above and $\beta$ is the angle by which the wind turns *clockwise* from the lower to the upper level. The upper wind gives the same result, since the two differ by $\vec v_T$, which is parallel to the isotherms and carries no heat across them. So in the northern hemisphere:

- wind turning clockwise with height (**veering**) means warm advection;
- wind turning counterclockwise with height (**backing**) means cold advection;
- no turning means no advection by the geostrophic wind, however much the speed changes.

In the southern hemisphere $f < 0$ and the first two rules are exchanged.

![Wind vectors at 850 and 500 hPa in the northern hemisphere, drawn from one point; the numbers are invented for illustration. The thermal wind joins the two tips, and the isotherms of the layer (dotted) run parallel to it with cold air on its left. Left: the wind veers from 200 to 250 degrees and blows from warm to cold air. Right: it backs from 290 to 250 degrees and blows from cold to warm air](../../../figures/meteorology/winds/thermal-wind-hodographs.svg)

**Worked example.** A sounding at $45^\circ$ north gives $10\unit{m/s}$ from $200^\circ$ at $850\unit{hPa}$ and $22\unit{m/s}$ from $250^\circ$ at $500\unit{hPa}$. (Directions are those the wind comes from.)

1. Components towards east and north: $\vec v_1 = (3.4,\ 9.4)$ and $\vec v_2 = (20.7,\ 7.5)\unit{m/s}$.
2. Difference: $\vec v_T = (17.3,\ -1.9)\unit{m/s}$, of size $17.4\unit{m/s}$. It blows almost due east, so the cold air lies to the north.
3. Gradient: $|\nabla_p\bar T| = f v_T/(R\ln(850/500)) = 1.03\times10^{-4}\times17.4/(287\times0.531) = 1.2\times10^{-5}\unit{K/m}$, or $12\unit{K}$ per $1000\unit{km}$.
4. The wind veers by $50^\circ$. The advection is $1.03\times10^{-4}\times10\times22\times\sin50^\circ/(287\times0.531) = 1.14\times10^{-4}\unit{K/s}$, a warming of $0.41\unit{K}$ per hour, or about $10\unit{K}$ per day if it lasted.

One balloon has thus revealed the temperature pattern of the region around it. The wind comes from tracking the balloon or from satellite positioning, as described in [radiosondes](../observation-and-forecasting/radiosondes-and-upper-air-observations.md). The same balloon carries a thermometer, but by itself that tells nothing about the horizontal gradient. Comparing thickness maps from many stations with the observed change of wind between levels is a direct test of the relation. Before such data were plentiful, meteorologists used it to estimate winds aloft from surface winds and temperatures.

## Common mistakes and limits

- **"The thermal wind blows from warm to cold air."** It runs along the isotherms. Local winds driven directly by heating, such as [sea breezes](sea-and-land-breezes.md), are something else.
- **"The thermal wind warms or cools the air."** Only the part of the actual wind that crosses the isotherms does so.
- **Applying the turning rule to the friction layer.** Near the ground the wind also veers with height in the northern hemisphere because friction weakens upwards; see [surface winds and friction](surface-winds-and-friction.md). Use levels above the boundary layer.
- **Equating advection with the observed temperature change.** Rising air cools by expansion, and condensation and radiation also act. Warm advection is often accompanied by ascent, which offsets part of the warming.
- **Using it where the wind is not close to geostrophic:** near the equator, in thunderstorms, in tight curves. In moist air $T$ should be the virtual temperature.
- **Checks.** $RT/(fL)$ has units $\mathrm{(m^2/s^2)/(s^{-1}\,m) = m/s}$. For $\nabla_p\bar T = 0$ the wind does not change between the two levels.

## Connections

The page combines two balances, geostrophic and hydrostatic. The version written with density, which also serves the ocean, is in [geostrophic balance](../../fluid-dynamics/geophysical-and-astrophysical-fluid-dynamics/geostrophic-balance.md), and [atmospheric dynamics](../../geophysics/atmosphere-and-ocean/atmospheric-dynamics.md) gives a west-east example. A strong thermal wind stores the energy released by [baroclinic instability](../weather-systems/baroclinic-instability.md), from which mid-latitude storms grow, and marks the [fronts](../weather-systems/fronts.md) inside them.
