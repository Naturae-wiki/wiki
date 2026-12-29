---
id: meteorology/observation-and-forecasting/primitive-equations
title: Primitive equations of the atmosphere
summary: The set of equations that numerical weather and climate models solve, obtained from the Navier-Stokes equations on a rotating sphere with the hydrostatic approximation, and their elegant form in pressure coordinates.
prerequisites: [geophysics/atmosphere-and-ocean/atmospheric-dynamics, fluid-dynamics/viscous-fluids/navier-stokes-equations]
tags: [meteorology, numerical-weather-prediction, fluid-dynamics, hydrostatic-balance]
aliases: [equazioni primitive, equazioni primitive dell'atmosfera]
references:
  - title: "EOS 314 Physical Oceanography, chapter 10: Coriolis"
    author: Klymak
    url: https://github.com/jklymak/Eos314Text/blob/main/Chap10Coriolis.tex
    license: CC-BY-4.0
    note: Checked the Coriolis parameter f = 2 Omega sin(latitude), its value near 1e-4 per second in mid-latitudes, and the material derivative in the momentum equations.
  - title: "Primitive equations"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Primitive_equations
    license: CC-BY-SA-4.0
    note: Checked the pressure-coordinate set (momentum, hydrostatic, continuity, thermodynamic equations), the thin-layer and hydrostatic assumptions, and the attribution to Vilhelm Bjerknes.
  - title: "History of numerical weather prediction"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/History_of_numerical_weather_prediction
    license: CC-BY-SA-4.0
    note: "Checked: Richardson's hydrostatic form of Bjerknes's equations in 1922 and operational primitive-equation forecasts from 1966."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

A weather forecast is, at its core, the solution of an initial-value problem: given the state of the atmosphere now, step the laws of motion forward in time. The laws are those of any fluid, the [Navier–Stokes equations](../../fluid-dynamics/viscous-fluids/navier-stokes-equations.md) together with conservation of mass and energy and an equation of state. Applied directly to the atmosphere they are awkward: they support sound waves that travel at $340\unit{m/s}$ and would force tiny time steps, and they keep terms that are millions of times smaller than others. The *primitive equations*, whose first formulation is credited to Vilhelm Bjerknes, are the version on which many global weather and climate models are built. They have been used for operational forecasts since 1966. They keep the full nonlinear horizontal motion, the Coriolis force and the thermodynamics, but replace the vertical momentum equation by hydrostatic balance. The word "primitive" means that they are written in the basic variables, wind, temperature, pressure and humidity, rather than in derived quantities such as vorticity. Besides hydrostatic balance they assume that the atmosphere is a thin layer compared with the radius of the Earth.

## The equations in height coordinates

Write $\vec v = (u, v)$ for the horizontal wind, $w$ for the vertical velocity, $p$ for pressure, $\rho$ for density, $T$ for temperature and $f = 2\Omega\sin\varphi$ for the Coriolis parameter at latitude $\varphi$, about $10^{-4}\unit{s^{-1}}$ in middle latitudes. With $\frac{D}{Dt} = \frac{\partial}{\partial t} + \vec v\cdot\nabla + w\frac{\partial}{\partial z}$ the derivative following the air, the primitive equations are:

$$
\frac{D\vec v}{Dt} + f\,\hat k\times\vec v = -\frac{1}{\rho}\nabla p + \vec F,
$$

$$
\frac{\partial p}{\partial z} = -\rho g,
$$

$$
\frac{\partial\rho}{\partial t} + \nabla\cdot(\rho\vec v) + \frac{\partial(\rho w)}{\partial z} = 0,
$$

$$
c_p\frac{DT}{Dt} - \frac{1}{\rho}\frac{Dp}{Dt} = Q,\qquad p = \rho R_dT.
$$

Here $\nabla$ acts horizontally, $\vec F$ is friction per unit mass, $Q$ the heating rate per unit mass from radiation, condensation and turbulent fluxes, $c_p \approx 1004\unit{J/(kg\,K)}$ and $R_d = 287\unit{J/(kg\,K)}$. A moisture equation, $Dq/Dt = S$, with $q$ the specific humidity and $S$ its sources and sinks, completes the set. On the sphere the horizontal equations carry extra curvature terms such as $uv\tan\varphi/a$, with $a$ the Earth's radius; they are written out in every model but add nothing to the physics discussed here.

The first equation is the horizontal part of the momentum equation of the [atmospheric dynamics](../../geophysics/atmosphere-and-ocean/atmospheric-dynamics.md) page. The thermodynamic equation is the first law for a moving parcel, in the same form as for the dry lapse rate. The continuity equation is conservation of mass. Two things differ from the full equations. The second line replaces the vertical momentum equation, and the first omits the small terms $2\Omega w\cos\varphi$ and $uw/a$, $vw/a$, which must go together with their partners in the vertical equation if the set is to conserve energy.

## Why the vertical equation can be replaced

The full vertical momentum equation reads

$$
\frac{Dw}{Dt} - 2\Omega u\cos\varphi - \frac{u^2+v^2}{a} = -\frac{1}{\rho}\frac{\partial p}{\partial z} - g + F_z .
$$

For a weather system of horizontal size $L = 1000\unit{km}$, depth $H = 10\unit{km}$, horizontal wind $U = 10\unit{m/s}$ and vertical wind $W = 1\unit{cm/s}$, the vertical acceleration is of order $UW/L = 10^{-7}\unit{m/s^2}$. The Coriolis term is about $2\Omega U = 1.5\times10^{-3}\unit{m/s^2}$, the curvature term $U^2/a = 1.6\times10^{-5}\unit{m/s^2}$ and molecular friction far smaller still. The pressure gradient force and gravity are each about $10\unit{m/s^2}$. To a precision far better than one part in a thousand, the two large terms must cancel, which is hydrostatic balance. Weather, however, depends on the small horizontal variations of pressure, so these must be in balance too. A variation of $10\unit{hPa}$ over the depth $H$ gives a force $\delta p/(\rho H) \approx 0.1\unit{m/s^2}$, still a million times the vertical acceleration and some seventy times the Coriolis term. The figure compares the sizes in the full equation.

![Bar chart, on a logarithmic scale, of the terms in the vertical momentum equation for a mid-latitude weather system: the vertical pressure gradient force and gravity are both about 10 metres per second squared and cancel, while the Coriolis, curvature, acceleration and molecular friction terms are smaller by factors of roughly ten thousand to ten million billion.](../../../figures/meteorology/observation-and-forecasting/vertical-momentum-scales.svg)

Dropping $Dw/Dt$ has a price. The equations no longer predict $w$; it must be diagnosed from the other equations, in pressure coordinates simply from continuity. And they filter out vertically propagating sound waves, which is a gain: the time step of an explicit model is limited by the time the fastest wave needs to cross a grid cell, and for sound crossing a layer $100\unit{m}$ thick that is only $0.3\unit{s}$. Fast waves that travel horizontally, at about $300\unit{m/s}$, remain, but horizontal cells are much wider. Hydrostatic balance fails when horizontal and vertical scales are comparable, as in a thunderstorm updraught, which is why models with grid spacings of a few kilometres solve the non-hydrostatic equations.

## Pressure as the vertical coordinate

Because pressure falls monotonically with height in a hydrostatic atmosphere, it can replace $z$ as the vertical coordinate. Define the geopotential $\Phi = gz$. On a surface of constant pressure, the height varies horizontally. Moving a distance $\delta x$ along a level surface changes the pressure by $\delta p = (\partial p/\partial x)_z\,\delta x$; to return to the original pressure one must move vertically by $\delta z = -\delta p/(\partial p/\partial z) = \delta p/(\rho g)$. So the slope of the isobaric surface is $(\partial z/\partial x)_p = (\partial p/\partial x)_z/(\rho g)$, and

$$
-\frac{1}{\rho}\left(\frac{\partial p}{\partial x}\right)_z = -\left(\frac{\partial\Phi}{\partial x}\right)_p .
$$

The density has disappeared from the pressure gradient force. The vertical velocity becomes $\omega = Dp/Dt$, in pascals per second, negative for rising air, and the hydrostatic equation becomes $\partial\Phi/\partial p = -R_dT/p$.

Continuity takes its simplest form. A small box with horizontal sides $\delta x$, $\delta y$ and pressure thickness $\delta p$ holds mass $\delta x\,\delta y\,\delta p/g$. Following the air, this mass is fixed, so $\frac{D}{Dt}\ln(\delta x\,\delta y\,\delta p) = 0$, which gives

$$
\frac{\partial u}{\partial x} + \frac{\partial v}{\partial y} + \frac{\partial\omega}{\partial p} = 0 .
$$

No density and no time derivative remain: in pressure coordinates the atmosphere behaves like an incompressible fluid. The complete set is

$$
\frac{D\vec v}{Dt} + f\,\hat k\times\vec v = -\nabla_p\Phi + \vec F,\qquad \frac{\partial\Phi}{\partial p} = -\frac{R_dT}{p},\qquad \nabla_p\cdot\vec v + \frac{\partial\omega}{\partial p} = 0,\qquad c_p\frac{DT}{Dt} - \frac{R_dT}{p}\omega = Q,
$$

with $D/Dt = \partial_t + \vec v\cdot\nabla_p + \omega\,\partial_p$. This is the form behind upper-air charts at $500\unit{hPa}$, which map $\Phi/g$ on a pressure surface.

## Worked example: ascent from convergence

Near the ground, suppose the air converges with $\nabla_p\cdot\vec v = -1\times10^{-5}\unit{s^{-1}}$, uniform from the surface at $1000\unit{hPa}$ up to $800\unit{hPa}$, and that $\omega = 0$ at the surface, taken as flat. Integrating continuity upwards,

$$
\omega(800) = \omega(1000) - \int_{1000\,\mathrm{hPa}}^{800\,\mathrm{hPa}}\nabla_p\cdot\vec v\,\dd p = -(-10^{-5}\unit{s^{-1}})\times(80\,000 - 100\,000)\unit{Pa} = -0.20\unit{Pa/s}.
$$

The negative sign means rising air. Hydrostatic balance converts it into a vertical speed, $w \approx -\omega/(\rho g)$; with a mean density of $1.1\unit{kg/m^3}$, $w = 0.20/(1.1\times9.81) = 1.9\unit{cm/s}$, about $1.6\unit{km}$ a day. In units forecasters use, $-0.20\unit{Pa/s}$ is $-173\unit{hPa}$ per day. Sustained for a day, such ascent lifts air by more than a kilometre, often enough to bring moist air to saturation and produce widespread cloud.

## Checks

Each equation passes a dimensional check: $\nabla_p\Phi$ is $\mathrm{(m^2/s^2)/m}$, an acceleration; $\partial\omega/\partial p$ is $\mathrm{(Pa/s)/Pa = s^{-1}}$, like the divergence. In the limit of no friction, no heating and steady flow with small Rossby number, the momentum equation reduces to geostrophic balance, $f\hat k\times\vec v = -\nabla_p\Phi$, as on the atmospheric dynamics page, and the hydrostatic equation integrated between two pressure levels gives the hypsometric thickness. A model must also conserve total mass: integrating the continuity equation over the whole column with $\omega = 0$ at the top gives $\omega_\text{surface} = -\int_0^{p_s}\nabla_p\cdot\vec v\,\dd p$, so convergence somewhere in the column must be balanced by divergence elsewhere or by a change in surface pressure.

## Common misconceptions

Hydrostatic balance does not mean the air is at rest vertically; it means the vertical acceleration is negligible compared with $g$, which allows vertical motions of centimetres per second, and even metres per second in some situations. Neither does it mean the atmosphere is incompressible; the incompressible-looking continuity equation in pressure coordinates follows because mass between two isobaric surfaces is fixed by their pressure difference. "Primitive" does not mean crude: the equations are an accurate approximation for the large scales. And the primitive equations alone do not make a forecast; the unresolved processes in $\vec F$, $Q$ and $S$ must be represented by parameterisations.

## Connections

The equations combine the momentum balance of [atmospheric dynamics](../../geophysics/atmosphere-and-ocean/atmospheric-dynamics.md), the first law of [atmospheric thermodynamics](../../geophysics/atmosphere-and-ocean/atmospheric-thermodynamics.md) and the hydrostatic law of fluid statics. Later pages build on them: [numerical weather prediction](numerical-weather-prediction.md) discretises them on a grid, [data assimilation](data-assimilation.md) gives them initial conditions, and [vorticity and divergence in weather systems](../winds/vorticity-and-divergence-in-weather.md) derives the vorticity equation from their horizontal part. [Climate models](../../geophysics/climate-and-energy/climate-models.md) solve the same set over much longer times.
