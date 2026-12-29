---
id: meteorology/winds/surface-winds-and-friction
title: "Surface winds and friction"
summary: "Cross-isobar flow near the ground, the atmospheric Ekman spiral, and wind measurement with anemometers and vanes."
prerequisites: [meteorology/winds/gradient-and-cyclostrophic-wind, meteorology/atmosphere/atmospheric-boundary-layer]
tags: [meteorology, wind, friction, ekman-layer, anemometer]
aliases: ["vento al suolo", "spirale di Ekman", "profilo logaritmico del vento"]
references:
  - title: "Ekman transport"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Ekman_transport
    license: CC-BY-SA-4.0
    note: "Checked: force balance in the Ekman layer, boundary conditions at the ground and aloft, constant eddy viscosity as the weak assumption, need for a separate surface layer."
  - title: "Wind gradient"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Wind_gradient
    license: CC-BY-SA-4.0
    note: "Checked: observed cross-isobar angles, speed reductions over water and rough land, stronger gradient at night, logarithmic profile up to about 100 m."
  - title: "Log wind profile"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Log_wind_profile
    license: CC-BY-SA-4.0
    note: "Checked: the formula, von Karman constant 0.41, ranges of roughness length, displacement height and limits of validity."
  - title: "Beaufort scale"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Beaufort_scale
    license: CC-BY-SA-4.0
    note: "Checked: origin in 1805, the 1916 change to sea and land signs, speed ranges of the forces, and the 3/2 power law."
  - title: "Surface weather observation"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Surface_weather_observation
    license: CC-BY-SA-4.0
    note: "Checked: standard height of 10 m, averaging over 2 minutes in the United States and 10 minutes elsewhere."
  - title: "Automated airport weather station"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Automated_airport_weather_station
    license: CC-BY-SA-4.0
    note: "Checked: how cups, vanes and ultrasonic sensors measure wind speed and direction."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Watch low clouds and a flag on the same breezy day. The clouds usually move faster than the air at the flag, and in a slightly different direction. High above the ground the wind runs nearly along the isobars. Close to the ground it is slower and slants across them towards low pressure. The cause is friction: the ground holds back the air that touches it, and turbulence passes this braking upwards. This page explains how the wind changes from the ground to the top of the friction layer, and how it is measured.

## Why slow air crosses the isobars

Above the [atmospheric boundary layer](../atmosphere/atmospheric-boundary-layer.md) the pressure force and the Coriolis force nearly cancel. If the isobars are straight, the wind is geostrophic. If they are curved, it is the [gradient wind](gradient-and-cyclostrophic-wind.md). Now add friction.

1. Drag from below reduces the wind speed.
2. The Coriolis force is proportional to the speed, so it becomes weaker. The pressure force does not depend on the speed and keeps its strength.
3. The pressure force is no longer balanced, and it turns the wind towards low pressure.
4. The turning stops when the three forces add up to zero. The wind then has a component towards low pressure. Along the wind, the push of the pressure force makes up for the drag.

The page on [atmospheric dynamics](../../geophysics/atmosphere-and-ocean/atmospheric-dynamics.md) treats this balance with a drag proportional to the wind. The angle $\alpha$ between wind and isobars then obeys $\tan\alpha = k/f$, where $k$ is the drag coefficient in $\mathrm{s^{-1}}$ and $f$ the Coriolis parameter.

Observed angles near the surface are about $10^\circ$ over open water and $30^\circ$ over rough, hilly land. They can reach $40^\circ$ to $50^\circ$ over land on nights with very light wind. The speed is reduced by some 20 to 30% over open water or ice, and by 40 to 50% over cities or rough land. Rougher ground means stronger drag, hence a slower wind and a larger angle.

In both hemispheres the surface wind slants towards low pressure. In the northern hemisphere it therefore points to the left of the geostrophic wind, in the southern hemisphere to the right.

## The Ekman spiral

How does the wind turn with height? Vagn Walfrid Ekman worked out the balance for ocean currents at the start of the twentieth century; the same equations apply to air above the ground. Assume a steady wind over flat ground, a pressure force that is the same at all heights, and turbulence that acts like a constant *eddy viscosity* $K$, in $\mathrm{m^2/s}$. Take $x$ along the geostrophic wind, whose speed is $G$, and $y$ to its left, with $f > 0$. The balance of forces per unit mass is

$$
K\frac{\dd^2u}{\dd z^2} + fv = 0,\qquad K\frac{\dd^2v}{\dd z^2} - f(u - G) = 0.
$$

Put $W = (u - G) + iv$. Adding the first equation to $i$ times the second gives a single equation, $K\,\dd^2W/\dd z^2 = ifW$. Its solutions are $e^{\pm(1+i)z/\delta}$, because $(1+i)^2 = 2i$, with

$$
\delta = \sqrt{\frac{2K}{f}}.
$$

The wind must become geostrophic high up ($W \to 0$) and vanish at the ground ($W = -G$ at $z = 0$). So $W = -Ge^{-(1+i)z/\delta}$, that is

$$
u = G\left(1 - e^{-z/\delta}\cos\frac z\delta\right),\qquad v = G\,e^{-z/\delta}\sin\frac z\delta .
$$

If the wind arrows for all heights are drawn from one point, their tips trace a spiral. Near the ground $u$ and $v$ are both close to $Gz/\delta$, so the wind crosses the isobars at $45^\circ$. Going up, it strengthens and turns clockwise in the northern hemisphere. It first becomes parallel to the isobars at $z = \pi\delta$, a common measure of the depth of the **Ekman layer**.

![Left: the Ekman spiral at 45 degrees north for a geostrophic wind of 10 m/s and an assumed eddy viscosity of 5 square metres per second. Arrows show the calculated wind at four heights, and the curve joins the tips of the arrows for all heights. Right: logarithmic wind profiles with the same wind at 100 m over grassland (roughness length 0.03 m) and a suburb (0.3 m). Both panels are calculations, not measurements](../../../figures/meteorology/winds/ekman-spiral-and-log-profile.svg)

**Example.** At $45^\circ$ north $f = 1.03\times10^{-4}\unit{s^{-1}}$. With $K = 5\unit{m^2/s}$, a value chosen to give a layer of realistic depth, $\delta = 311\unit{m}$ and $\pi\delta = 978\unit{m}$. For $G = 10\unit{m/s}$ the wind at $100\unit{m}$ is $3.9\unit{m/s}$ at $36^\circ$ to the isobars, and at $300\unit{m}$ it is $8.4\unit{m/s}$ at $22^\circ$.

**Flow into lows.** Integrating $v$ over height gives a volume flow towards low pressure of $G\delta/2$ per metre of isobar, here $1560\unit{m^2/s}$. Around a low this air converges and has to rise. If $\zeta_g$ is the [vorticity](vorticity-and-divergence-in-weather.md) of the geostrophic wind, mass conservation gives a vertical speed at the top of the layer

$$
w = \frac{\delta}{2}\,\zeta_g .
$$

With $\zeta_g = 3\times10^{-5}\unit{s^{-1}}$ this is $4.7\unit{mm/s}$: tiny, but about $400\unit{m}$ in a day, enough to help form cloud. Around a high $\zeta_g < 0$ and the air sinks. This **Ekman pumping** also weakens weather systems over time, because the low-level flow tends to fill lows and drain highs.

## Close to the ground: the logarithmic profile

The spiral is only a rough guide. Real eddies are small near the ground and larger higher up, so $K$ is not constant, and the predicted $45^\circ$ is larger than most observed angles. A better description separates the lowest part, the **surface layer**, up to about $100\unit{m}$. Here the wind changes strongly in speed but little in direction. When the air is neutrally stratified, the mean wind is

$$
u(z) = \frac{u_*}{\kappa}\ln\frac{z - d}{z_0} .
$$

Here $\kappa \approx 0.41$ is the von Karman constant. The **friction velocity** $u_*$ is defined by the drag per unit area, $\tau = \rho u_*^2$, with $\rho$ the air density. The **roughness length** $z_0$ describes the surface: 0.001 to 0.005 m for snow or flat desert, 0.01 to 0.05 m for grassland, 0.1 to 0.5 m for suburbs. The displacement $d$ matters over tall obstacles and is about two thirds to three quarters of their height. Over grass it can be set to zero, as in the example that follows.

**Example.** A wind of $6.0\unit{m/s}$ is measured at $10\unit{m}$ over grass with $z_0 = 0.03\unit{m}$. Then $u_* = 0.41\times6.0/\ln(333) = 0.42\unit{m/s}$, and with $\rho = 1.2\unit{kg/m^3}$ the drag is $\tau = 0.22\unit{N/m^2}$. At $80\unit{m}$ the formula predicts $8.1\unit{m/s}$, and at $2\unit{m}$ only $4.3\unit{m/s}$. If the wind at $100\unit{m}$ ($8.4\unit{m/s}$) is the same over a suburb with $z_0 = 0.3\unit{m}$, the wind there at $10\unit{m}$ is $5.1\unit{m/s}$ and the drag is $0.42\unit{N/m^2}$, almost twice as large.

**Day and night.** On a sunny day convection mixes fast air down, and the wind varies little with height above the lowest metres. After sunset the ground cools and the air becomes stable, eddies are damped, and the surface wind drops while the air higher up is freed from friction. The formula then needs a correction for stability.

## Measuring the wind

Wind direction is the direction the wind comes *from*, in degrees clockwise from north: a wind of $270^\circ$ is a westerly. A **wind vane** turns until it offers the least resistance, and then points into the wind. A **cup anemometer** has cups on a vertical axis; the wind spins them, and the rotation rate gives the speed. An **ultrasonic anemometer** has no moving parts. It times sound pulses in both directions between two sensors a distance $L$ apart. With the wind they take $t_1 = L/(c + v)$, against it $t_2 = L/(c - v)$, where $c$ is the speed of sound and $v$ the wind component along the path. Hence

$$
v = \frac L2\left(\frac1{t_1} - \frac1{t_2}\right),
$$

and the speed of sound, which depends on temperature, drops out. For $L = 0.15\unit{m}$, $c = 340\unit{m/s}$ and $v = 6\unit{m/s}$ the two times differ by $16\unit{\mu s}$. Two or three such paths give the wind vector.

Because the wind varies with height and from second to second, stations follow a convention: instruments stand $10\unit{m}$ above open ground, and the mean is taken over ten minutes (two in the United States). Stronger short bursts are reported separately as gusts.

Without instruments, observers use the **Beaufort scale**. Francis Beaufort devised it in 1805 from the effect of wind on a frigate's sails, and in 1916 the descriptions were changed to the look of the sea and to signs on land. At force 3 leaves move constantly and light flags are extended (3.4 to 5.4 m/s); at force 8, a gale, twigs break off trees (17.2 to 20.7 m/s). Force $B$ corresponds roughly to $v = 0.836\,B^{3/2}$ in $\mathrm{m/s}$ at $10\unit{m}$, so force 8 gives $18.9\unit{m/s}$.

## Common mistakes and limits

- **"Friction makes the air flow straight to low pressure."** It turns the wind only partly, outside the tropics usually by a few tens of degrees. Near the equator, where $f$ is small, the angle can be much larger.
- **Averaging directions as numbers.** The mean of $350^\circ$ and $10^\circ$ is north, not $180^\circ$. Average the vector components.
- **Comparing winds from different heights.** Over the grass above, the $10\unit{m}$ wind is 1.38 times the $2\unit{m}$ wind.
- **Reading every turning with height as friction.** Horizontal temperature differences also turn the wind; see the [thermal wind](thermal-wind.md).
- **Checks.** $\sqrt{K/f}$ is $\sqrt{\mathrm{(m^2/s)\,s}} = \mathrm{m}$. As $K \to 0$, $\delta \to 0$ and the wind is geostrophic down to the ground.

## Connections

The inflow computed here feeds [extratropical cyclones](../weather-systems/extratropical-cyclones.md). In the sea the same balance, driven by wind from above, gives the Ekman transport of [physical oceanography](../../geophysics/atmosphere-and-ocean/physical-oceanography.md). Laboratory versions appear in [rotating flows](../../fluid-dynamics/geophysical-and-astrophysical-fluid-dynamics/rotating-flows.md). The profile near the ground matters for [air pollution](../applied-meteorology/air-pollution-meteorology.md), and the instruments belong to the [surface weather station](../observation-and-forecasting/surface-weather-observations.md).
