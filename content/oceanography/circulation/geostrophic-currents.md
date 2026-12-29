---
id: oceanography/circulation/geostrophic-currents
title: "Geostrophic currents and dynamic height"
summary: "Ocean currents in geostrophic balance, sea-surface slope, the dynamic method and thermal wind in the ocean."
prerequisites: [fluid-dynamics/geophysical-and-astrophysical-fluid-dynamics/geostrophic-balance, oceanography/seawater/equation-of-state-of-seawater]
tags: [geostrophic-current, dynamic-height, thermal-wind, hydrography, sea-surface-height]
aliases: [correnti geostrofiche, altezza dinamica, metodo dinamico]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Geostrophic current"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Geostrophic_current"
    license: "CC-BY-SA-4.0"
    note: "Balance and direction in each hemisphere, major currents nearly geostrophic, currents inferred from density profiles and from satellite heights, effect of friction."
  - title: "Ocean surface topography"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Ocean_surface_topography"
    license: "CC-BY-SA-4.0"
    note: "Height relative to the geoid, sense of rotation around hills, altimetry since 1992 combined with gravity missions, accuracy of a few centimetres."
  - title: "Thermohaline circulation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Thermohaline_circulation"
    license: "CC-BY-SA-4.0"
    note: "RAPID array at 26.5 N since 2004: geostrophic current from temperature and salinity combined with direct transport measurements."
---

For most of the history of oceanography nobody could measure a deep current directly over a whole ocean. Yet charts of the great currents were drawn from nothing more than thermometers and water samples. The trick is that a current and the density of the water around it are tied together by the Earth's rotation. Warm, light water takes up more room than cold, dense water, so the sea stands higher over it. The water would like to run down that slope, the Coriolis force turns it, and it ends up flowing along the slope instead. Measure the density at two places and you know the slope; from the slope you get the current between them.

## The balance in the sea

Take $x$ east, $y$ north, $z$ up, velocities $u$ and $v$, and $f=2\Omega\sin\lambda$ at latitude $\lambda$. The page on [geostrophic balance](../../fluid-dynamics/geophysical-and-astrophysical-fluid-dynamics/geostrophic-balance.md) shows that for small Rossby number, slow changes and negligible friction

$$
fv=\frac1\rho\frac{\partial p}{\partial x},\qquad fu=-\frac1\rho\frac{\partial p}{\partial y}.
$$

The flow follows the lines of equal pressure, with high pressure on its right in the northern hemisphere and on its left in the southern. The great currents, among them the Gulf Stream, the Kuroshio and the Antarctic Circumpolar Current, obey this closely. The balance fails near the equator, in the wind-stirred surface layer, near the bottom, and in small or fast-changing motions such as waves.

Close to the surface the pressure gradient comes from the height $\eta$ of the sea above the level it would have at rest, the geoid. There

$$
v=\frac gf\frac{\partial\eta}{\partial x},\qquad u=-\frac gf\frac{\partial\eta}{\partial y}.
$$

A height difference of $1\unit{cm}$ over $100\unit{km}$ at $35^\circ$ corresponds to $1.2\unit{cm/s}$. This is the scale of accuracy that satellites must reach.

## Dynamic height

Pressure cannot be measured well enough at a fixed depth to give its horizontal gradient. The remedy is to use pressure itself as the vertical coordinate and to ask how high each pressure surface stands.

**Step 1: slope of a pressure surface.** Along a surface $p=\text{constant}$, $0=\frac{\partial p}{\partial x}\dd x+\frac{\partial p}{\partial z}\dd z$. With hydrostatic balance, $\partial p/\partial z=-\rho g$, this gives $\partial p/\partial x=\rho g\,(\partial z/\partial x)_p$. Hence

$$
fv=\left(\frac{\partial\Phi}{\partial x}\right)_p,\qquad \Phi=gz .
$$

$\Phi$ is the geopotential, the work per kilogram against gravity, in $\mathrm{m^2/s^2}$. The density has disappeared.

**Step 2: distance between two pressure surfaces.** Hydrostatic balance also reads $g\,\dd z=-\alpha\,\dd p$, with the **specific volume** $\alpha=1/\rho$. From a deep reference pressure $p_0$ up to $p$,

$$
\Phi(p)-\Phi(p_0)=\int_p^{p_0}\alpha\,\dd p' .
$$

**Step 3: subtract what is the same everywhere.** Write $\alpha=\alpha_{35,0}(p)+\delta$, where $\alpha_{35,0}$ is the specific volume of water of salinity $35$ at $0\unit{^\circ C}$ at that pressure, and $\delta$ is the *specific volume anomaly*, obtained from the measured temperature and salinity with the [equation of state](../seawater/equation-of-state-of-seawater.md). The first part does not depend on $x$, so only

$$
D(p)=\int_p^{p_0}\delta\,\dd p'
$$

matters. $D$ is the **dynamic height** (strictly, a geopotential anomaly) of surface $p$ relative to $p_0$. Traditionally it is given in *dynamic metres*, $1\unit{dyn\,m}=10\unit{m^2/s^2}$, which is close to one metre of height since $D/g$ is the actual height.

**Step 4: the current.** For two stations A and B, a distance $L$ apart with B to the east,

$$
v(p)-v(p_0)=\frac{D_\text{B}(p)-D_\text{A}(p)}{fL}.
$$

This is the **dynamic method**. It gives the mean velocity at right angles to the line between the stations, and only the *difference* between two levels.

## Thermal wind

The same content in differential form is the thermal-wind relation, with a mean density $\rho_0$:

$$
f\,\frac{\partial v}{\partial z}=-\frac g{\rho_0}\frac{\partial\rho}{\partial x}.
$$

If light water lies to the east in the northern hemisphere, the northward current grows upwards. Where the sea surface slopes up, the surfaces of equal density slope down, hundreds of times more steeply. The surface slope drives the upper flow, and the opposite tilt below cancels it at depth. A warm hill has deep isopycnals under it, and in the northern hemisphere the surface water circles it clockwise.

![Left: section through the worked example, looking north. Lines of equal density, labelled in kilograms per cubic metre above 1000, slope down to the east while the sea surface, drawn far out of scale, rises. The background layering is a schematic. Right: the computed northward current relative to 1000 dbar, and the same profile shifted by an unknown reference current of 5 centimetres per second](../../../figures/oceanography/circulation/dynamic-method-section.svg)

## Worked example: two stations

Stations A and B lie $100\unit{km}$ apart at $35^\circ$ north, where $f=8.37\times10^{-5}\unit{s^{-1}}$, with B to the east. At the surface the water at B is $1.0\unit{kg/m^3}$ lighter, which corresponds to about $6\unit{K}$ warmer at the same salinity, for water near $10\unit{^\circ C}$. The difference decreases linearly with pressure and vanishes at $p_0=1000\unit{dbar}=10^7\unit{Pa}$, about $990\unit{m}$ deep.

The difference in specific volume at the surface is $\Delta\rho/\rho^2=1.0/1027^2=9.48\times10^{-7}\unit{m^3/kg}$. Integrating the linear profile,

$$
D_\text{B}-D_\text{A}=\tfrac12\times9.48\times10^{-7}\times10^7\unit{m^2/s^2}=4.74\unit{m^2/s^2},
$$

or $0.47$ dynamic metres. The sea surface at B stands $4.74/9.81=0.48\unit{m}$ higher. The surface current relative to $1000\unit{dbar}$ is

$$
v=\frac{4.74}{8.37\times10^{-5}\times10^5}\unit{m/s}=0.57\unit{m/s},
$$

northwards. At $500\unit{dbar}$ the remaining integral is a quarter of the total and $v=0.14\unit{m/s}$.

**Check with the thermal wind.** At the surface $\partial\rho/\partial x=-10^{-5}\unit{kg/m^4}$, so $\partial v/\partial z=9.81\times10^{-5}/(1027\times8.37\times10^{-5})=1.14\times10^{-3}\unit{s^{-1}}$. The shear falls linearly to zero over $993\unit{m}$, and half the product is $0.57\unit{m/s}$. The Rossby number $v/(fL)=0.07$ is small, as required.

**Transport.** The profile is a parabola, whose mean over depth is a third of the surface value. The volume carried is $0.57\times\tfrac13\times993\times10^5\unit{m^3/s}=1.9\times10^7\unit{m^3/s}$, or $19\unit{Sv}$. The distance $L$ cancels: transport between two stations depends on the two density profiles and on $f$, not on how narrow the current is between them.

**Precision needed.** The standard part, $10^7/1030\approx9700\unit{m^2/s^2}$, is two thousand times larger than the $4.74$ we wanted. This is why the anomaly is used, and why temperature and salinity must be measured so accurately.

## The unknown reference

The dynamic method leaves one constant open for each pair of stations: the velocity at $p_0$. The classical choice is a **level of no motion**, a depth at which the water is assumed to be at rest. It is an assumption, not a result. An error of $1\unit{cm/s}$ makes little difference to a surface speed, but over $100\unit{km}$ and $4000\unit{m}$ of depth it adds $4\unit{Sv}$ to the transport.

Better references are now available:

- **Satellite altimetry.** Since 1992 a series of [altimeters](../observing-and-climate/satellite-altimetry.md) has measured the height of the sea. Combined with a geoid from gravity satellites, it gives $\eta$ within a few centimetres, hence the total geostrophic current at the *surface*. Density profiles extend it downwards.
- **Direct measurements** at one depth, by drifting floats, current meters or acoustic instruments.
- **Conservation.** The total flow into a closed region must be zero, which constrains the constants.

An example is the array of moorings at $26.5^\circ$ north in the Atlantic, operating since 2004. It combines geostrophic currents from temperature and salinity with direct measurements of transport, to follow the [overturning circulation](atlantic-meridional-overturning-circulation.md).

## Common mistakes

- **Reading a relative current as an absolute one.** Without a reference the profile can be shifted by any constant.
- **Adding nothing for the wind.** Measured surface currents also contain the [Ekman](ekman-transport.md) part, waves and tides.
- **Expecting cause and effect.** The balance does not say whether the density made the current or the reverse. Winds pile up the water, and the density field adjusts.
- **Confusing geometric and dynamic height.** Water does not flow "downhill" along a dynamic slope; it circles the hills.

Maps of dynamic height show the [gyres](ocean-gyres.md) at a glance, and adding the variation of $f$ with latitude leads to the [Sverdrup balance](sverdrup-balance.md).
