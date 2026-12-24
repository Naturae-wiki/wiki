---
id: geophysics/atmosphere-and-ocean/atmospheric-dynamics
title: Atmospheric dynamics
summary: Large-scale air motion governed by pressure gradients, Coriolis force and geostrophic balance.
prerequisites: [geophysics/atmosphere-and-ocean/atmospheric-thermodynamics]
tags: [atmosphere, meteorology, geostrophic-balance, coriolis-force, thermal-wind, rossby-number]
aliases: [dinamica dell'atmosfera, vento geostrofico]
references:
  - title: Geostrophic wind
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Geostrophic_wind
    license: CC-BY-SA-4.0
    note: Checked flow along isobars with high pressure on the right in the north, the Coriolis parameter near 1e-4 per second, the effect of friction, and failure near the equator and for curved flow.
  - title: Thermal wind
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Thermal_wind
    license: CC-BY-SA-4.0
    note: Checked the definition as a difference of geostrophic winds between two levels, the hypsometric derivation, the barotropic case and the explanation of the jet stream.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Open a door between a high-pressure room and a low-pressure one, and air rushes straight through. On a weather map something stranger happens: the wind blows *along* the lines of equal pressure, circling highs and lows instead of filling the lows in. The reason is the rotation of the Earth. Air that sets off towards low pressure travels for many hours, long enough for the Coriolis force to turn it aside until pressure and rotation pull in opposite directions and cancel. This **geostrophic balance** is the backbone of large-scale weather. Combined with the hydrostatic balance of [atmospheric thermodynamics](atmospheric-thermodynamics.md), it links the winds to the temperature field and explains the jet stream.

## The forces on a parcel of air

Use local axes: $x$ eastwards, $y$ northwards, $z$ upwards, with wind components $u$, $v$, $w$ in $\mathrm{m/s}$. Three forces matter, each written per unit mass.

**Pressure gradient.** Consider a box of air with sides $\delta x$, $\delta y$, $\delta z$. The pressure $p$ pushes on its western face with force $p(x)\,\delta y\,\delta z$ and on its eastern face with $p(x + \delta x)\,\delta y\,\delta z$ the other way. The net eastward force is $-\frac{\partial p}{\partial x}\,\delta x\,\delta y\,\delta z$. Dividing by the mass $\rho\,\delta x\,\delta y\,\delta z$ gives $-\frac1\rho\frac{\partial p}{\partial x}$, and similarly for the other directions. It points from high to low pressure.

**Coriolis force.** Seen from the rotating Earth, horizontally moving air feels a [Coriolis force](../../mechanics/kinematics/coriolis-force.md) at right angles to its velocity: to the right in the northern hemisphere, to the left in the southern. Its strength is set by the **Coriolis parameter**

$$
f = 2\Omega\sin\lambda,
$$

where $\Omega = 7.292\times10^{-5}\unit{s^{-1}}$ is the angular speed of the Earth and $\lambda$ the latitude. At $45^\circ$, $f = 1.03\times10^{-4}\unit{s^{-1}}$.

**Friction**, $\vec F_r$, important mainly in the lowest kilometre or so, where turbulence links the air to the ground.

The horizontal equations of motion are then

$$
\frac{\dd u}{\dd t} = -\frac1\rho\frac{\partial p}{\partial x} + fv + F_{r,x},\qquad
\frac{\dd v}{\dd t} = -\frac1\rho\frac{\partial p}{\partial y} - fu + F_{r,y}.
$$

Check the signs: in the north, where $f > 0$, eastward motion ($u > 0$) is accelerated southwards, to its right. (A further Coriolis term proportional to $w$ is left out, because large-scale vertical motion is so slow.) Vertically, the pressure gradient and gravity are each about $10\unit{m/s^2}$ and far exceed everything else, so large-scale flow stays in hydrostatic balance, $\partial p/\partial z = -\rho g$.

## Which terms matter: the Rossby number

Let $U$ be a typical wind speed and $L$ the distance over which the wind changes. A parcel crosses that distance in a time $L/U$, so its acceleration is of order $U^2/L$, while the Coriolis term is $fU$. Their ratio is the **Rossby number**

$$
Ro = \frac{U^2/L}{fU} = \frac{U}{fL}.
$$

A mid-latitude weather system has $U = 10\unit{m/s}$ and $L = 1000\unit{km}$, which gives $Ro \approx 0.1$: the acceleration is a small correction. In a bathtub, with $U = 0.1\unit{m/s}$ and $L = 0.5\unit{m}$, $Ro \approx 2000$, and the Earth's rotation is irrelevant.

## Geostrophic balance

Drop the acceleration ($Ro \ll 1$) and friction (above the lowest kilometre). The two equations become algebraic, and solving them defines the **geostrophic wind**:

$$
u_g = -\frac{1}{\rho f}\frac{\partial p}{\partial y},\qquad
v_g = \frac{1}{\rho f}\frac{\partial p}{\partial x}.
$$

The wind is perpendicular to the pressure gradient, because $u_g\,\partial p/\partial x + v_g\,\partial p/\partial y = 0$. It therefore follows the isobars, with low pressure on its left in the northern hemisphere. Closely packed isobars mean strong wind. Around a low the flow is counterclockwise in the north, and clockwise in the south, where $f < 0$.

**In terms of height.** Weather charts aloft show the height $Z$ of a surface of constant pressure. Moving along such a surface, $\dd p = 0$, so $\frac{\partial p}{\partial x} + \frac{\partial p}{\partial z}\frac{\partial Z}{\partial x} = 0$. With hydrostatic balance, $\frac{\partial p}{\partial x} = \rho g\frac{\partial Z}{\partial x}$, and likewise for $y$. The density cancels:

$$
u_g = -\frac{g}{f}\frac{\partial Z}{\partial y},\qquad v_g = \frac{g}{f}\frac{\partial Z}{\partial x}.
$$

The geostrophic wind is proportional to the slope of the pressure surface.

## Friction turns the wind towards low pressure

Model friction as a drag $-k\vec v$, with $k$ in $\mathrm{s^{-1}}$. Let $G$ be the pressure force per unit mass, $V$ the wind speed and $\alpha$ the angle between the wind and the isobars, on the low-pressure side. In a steady wind the forces balance along the motion and across it:

$$
G\sin\alpha = kV,\qquad G\cos\alpha = fV.
$$

Dividing one by the other, and adding their squares, gives

$$
\tan\alpha = \frac kf,\qquad V = \frac{G}{\sqrt{f^2 + k^2}}.
$$

The wind is slower than geostrophic and crosses the isobars towards low pressure. (In the southern hemisphere use $|f|$; the wind still slants towards low pressure.) For $k = f/2$ it is turned by $27^\circ$ and slowed to $89\%$. Surface air thus spirals into lows, where it must rise, cool and form cloud, and out of highs, where air sinks and skies tend to be clear.

![Left: forces on moving air in the northern hemisphere, seen from above. Without friction the wind runs along the isobars and the Coriolis force cancels the pressure force; with drag the wind is slower and slants towards low pressure. Right: south-north section at 45 degrees latitude, looking west. Pressure surfaces lie lower over cold air, so their slope, and the wind blowing from the west towards the reader, both increase with height](../../../figures/geophysics/atmosphere-and-ocean/geostrophic-and-thermal-wind.svg)

## Thermal wind: why the jet stream is aloft

Combine hydrostatic balance with the ideal gas law $\rho = p/(R_dT)$. The spacing of pressure surfaces is

$$
\dd Z = -\frac{\dd p}{\rho g} = -\frac{R_dT}{g}\,\dd(\ln p),
$$

so warm columns are thicker than cold ones. Differentiate $u_g = -(g/f)\,\partial Z/\partial y$ with respect to $\ln p$ and insert $\partial Z/\partial\ln p = -R_dT/g$:

$$
\frac{\partial u_g}{\partial\ln p} = \frac{R_d}{f}\frac{\partial T}{\partial y}.
$$

Integrating from a lower level at pressure $p_1$ up to $p_2 < p_1$,

$$
u_g(p_2) - u_g(p_1) = -\frac{R_d}{f}\,\frac{\partial\bar T}{\partial y}\,\ln\frac{p_1}{p_2},
$$

where $\bar T$ is the layer's mean temperature, averaged in $\ln p$. This difference of geostrophic winds is called the **thermal wind**. In both hemispheres the air cools towards the pole, so $\frac1f\frac{\partial\bar T}{\partial y}$ is negative and westerly wind strengthens with height through the troposphere.

## Worked examples

**Wind from a surface map.** Isobars drawn every $4\unit{hPa}$ lie $300\unit{km}$ apart at $45^\circ$, with $\rho = 1.2\unit{kg/m^3}$. The pressure force per unit mass is

$$
G = \frac{1}{1.2}\times\frac{400\unit{Pa}}{3.0\times10^5\unit{m}} = 1.11\times10^{-3}\unit{m/s^2},
$$

and the geostrophic wind is $G/f = 1.11\times10^{-3}/1.03\times10^{-4} = 10.8\unit{m/s}$. With drag $k = f/2$ it becomes $9.6\unit{m/s}$. The same isobars at $10^\circ$ would formally give $44\unit{m/s}$, a sign that geostrophic balance is failing near the equator.

**Wind from the temperature map.** The mean temperature falls by $30\unit{K}$ over $3000\unit{km}$ from south to north at $45^\circ$. Between $1000$ and $300\unit{hPa}$,

$$
\Delta u_g = \frac{287}{1.03\times10^{-4}}\times\frac{30}{3.0\times10^6}\times\ln\frac{1000}{300} = 34\unit{m/s}.
$$

A light wind at the ground becomes a strong westerly at about $9\unit{km}$. Where the temperature contrast is concentrated in a narrower band, the wind aloft is stronger still: this is the jet stream.

## Checks and limits

- **Dimensions.** $\frac{1}{\rho f}\frac{\partial p}{\partial x}$ has units $\frac{\mathrm{Pa/m}}{(\mathrm{kg/m^3})\,\mathrm{s^{-1}}} = \mathrm{m/s}$; $R_dT/(fL)$ has units $\frac{\mathrm{m^2/s^2}}{\mathrm{s^{-1}\,m}} = \mathrm{m/s}$.
- **Uniform temperature.** With no horizontal temperature gradient on pressure surfaces the wind does not change with height; such an atmosphere is called *barotropic*, and the contrasting case *baroclinic*.
- **No rotation.** As $f \to 0$ with drag present, $\alpha \to 90^\circ$ and $V \to G/k$: air flows straight to low pressure, as through the door.
- **Curved flow.** Air circling a low at radius $R$ needs a centripetal acceleration, so $V^2/R + fV = fV_g$, where $V_g$ is the geostrophic speed. For $V_g = 10.8\unit{m/s}$ and $R = 500\unit{km}$ this *gradient wind* is $9.2\unit{m/s}$, slower than geostrophic. Around a high the sign of $V^2/R$ changes and the wind is faster.

## Common mistakes

- **Believing the Coriolis force drives the wind.** It is perpendicular to the motion and does no work. The pressure gradient sets the air moving.
- **Reading geostrophic balance as a forecast.** It relates wind to pressure at one instant and contains no time derivative. The evolution lies in the small difference between the real and the geostrophic wind.
- **Thinking the thermal wind is a wind.** It is the change of wind between two levels.
- **Forgetting that $f$ changes sign.** South of the equator lows turn clockwise, and the balance fails near the equator itself.
- **Applying it to small systems.** In tornadoes, sea breezes in their first hours and cumulus clouds the Rossby number is not small.

## Connections

The page joins the [Coriolis force](../../mechanics/kinematics/coriolis-force.md) of [non-inertial frames](../../mechanics/kinematics/non-inertial-frames.md) to the hydrostatic balance and ideal gas law of [atmospheric thermodynamics](atmospheric-thermodynamics.md). The rising motion it predicts in lows feeds the clouds described in *cloud physics*. The temperature contrast behind the jet stream is maintained by the uneven heating discussed in [Earth's radiative balance](../climate-and-energy/earths-radiative-balance.md). *Physical oceanography* uses the same balance for ocean currents, with the slope of the sea surface in place of that of a pressure surface.
