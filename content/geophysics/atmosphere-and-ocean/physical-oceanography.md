---
id: geophysics/atmosphere-and-ocean/physical-oceanography
title: Physical oceanography
summary: Ocean circulation, waves, tides and the role of temperature and salinity in ocean dynamics.
prerequisites: [geophysics/atmosphere-and-ocean/atmospheric-dynamics]
tags: [ocean, geostrophic-current, ekman-transport, thermohaline-circulation, tides, ocean-waves]
aliases: [oceanografia fisica, circolazione oceanica]
references:
  - title: "Physical oceanography"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Physical_oceanography"
    license: "CC-BY-SA-4.0"
    note: "Salinity near 35 g/kg, colder saltier water denser, Ekman transport 90 degrees right of the wind (north), narrow fast western boundary currents, polar sinking, tsunamis as shallow-water waves."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The ocean is never at rest, and it moves on every scale at once. Waves run up a beach every ten seconds, the tide rises twice a day, a current as wide as a small country carries warm water past Florida, and water that sank near Greenland spreads through the deep ocean for centuries. Four agents drive all this: the wind, heating and cooling at the surface, evaporation and rain, and the gravity of the Moon and the Sun.

The large slow motions obey the same balance as the wind on a weather map: pressure against the Coriolis force. The differences are that water is nearly incompressible, about $800$ times denser than air, heated from above rather than from below, and enclosed by coasts.

## Temperature, salinity and density

One kilogram of sea water contains on average about $35\unit{g}$ of dissolved salts. This mass ratio is the **salinity** $S$, in $\mathrm{g/kg}$. At the surface the density $\rho$ depends on salinity and on temperature $T$. For small changes about a reference state $(T_0,S_0,\rho_0)$,

$$
\rho \approx \rho_0\left[1-\alpha(T-T_0)+\beta(S-S_0)\right].
$$

Here $\alpha$ is the thermal expansion coefficient and $\beta$ the corresponding coefficient for salt. At $S_0=35\unit{g/kg}$ and $10\unit{^\circ C}$, $\rho_0 = 1027.0\unit{kg/m^3}$, $\alpha = 1.7\times10^{-4}\unit{K^{-1}}$ and $\beta = 7.6\times10^{-4}$ per $\mathrm{g/kg}$. While $\beta$ hardly changes, $\alpha$ falls from $2.6\times10^{-4}\unit{K^{-1}}$ at $20\unit{^\circ C}$ to $0.5\times10^{-4}\unit{K^{-1}}$ at $0\unit{^\circ C}$. In warm water temperature controls the density; in polar water salinity does.

The variations are only a few parts per thousand, but they decide what floats on what. Over most of the ocean a warm, light surface layer lies on cold, dense water. The transition, some hundreds of metres down, is the **thermocline**. Such layering resists vertical motion, so water flows easily along surfaces of constant density and only with difficulty across them.

## Geostrophic currents

Use the axes of [atmospheric dynamics](atmospheric-dynamics.md): $x$ east, $y$ north, $z$ up, with currents $u$, $v$ in $\mathrm{m/s}$ and the Coriolis parameter $f=2\Omega\sin\lambda$ at latitude $\lambda$. For a current of $1\unit{m/s}$ and width $100\unit{km}$ at $35^\circ$, the Rossby number is $U/(fL)\approx0.12$, and for the slow flow of the ocean interior it is far smaller. So the horizontal balance is geostrophic.

Let the sea surface stand at height $\eta(x,y)$ above its rest level. If the density is uniform, the hydrostatic pressure at depth is $p = \rho g(\eta-z)$ plus the atmospheric pressure, taken as constant. Its horizontal gradient is $\rho g\,\partial\eta/\partial x$, the same at every depth, and the geostrophic relations become

$$
v = \frac gf\frac{\partial\eta}{\partial x},\qquad u = -\frac gf\frac{\partial\eta}{\partial y} .
$$

Currents run along the contours of sea level. In the northern hemisphere the high water is on their right. Satellites that measure the height of the sea surface with radar therefore map surface currents.

**Why currents weaken with depth.** Suppose the water has two layers, of density $\rho_1$ above and $\rho_2>\rho_1$ below, with the interface at $z=\zeta(x)$. In the lower layer

$$
p = \rho_1g(\eta-\zeta)+\rho_2g(\zeta-z).
$$

The deep water is at rest if $\partial p/\partial x=0$ there, which requires

$$
\frac{\partial\zeta}{\partial x} = -\frac{\rho_1}{\rho_2-\rho_1}\frac{\partial\eta}{\partial x} .
$$

The interface tilts the opposite way, and hundreds of times more steeply, because the density difference is so small. A surface hill of one metre sits on a thermocline pushed down by some $500\unit{m}$. This is the ocean's version of the thermal wind.

![Left: density of sea water at the surface, in kilograms per cubic metre above 1000, against salinity and temperature. The contours steepen in cold water, where salt decides the density, and tilt over in warm water. Cooling (blue arrow) or evaporation (red dashed arrow) makes water denser. Right: two-layer section across a Gulf Stream-like current of 1 metre per second, looking downstream. The surface rises 0.85 m to the right, drawn 300 times too steep compared with the interface, which drops by 440 m](../../../figures/geophysics/atmosphere-and-ocean/seawater-density-and-current-section.svg)

## Wind-driven flow: Ekman transport

Wind drags the surface with a stress $\vec\tau$, a force per unit area with components $\tau_x$ and $\tau_y$. Turbulence passes it down through the upper layer. Consider a steady wind, no horizontal pressure gradient, and a stress inside the water that fades to zero at the bottom of that layer. A slab of thickness $\dd z$ receives a net force per unit area $\dd\tau$, which the Coriolis force must balance:

$$
-\rho fv = \frac{\partial\tau_x}{\partial z},\qquad \rho fu = \frac{\partial\tau_y}{\partial z} .
$$

Integrate from the depth where the stress vanishes to the surface. The right sides give the wind stress itself, whatever the details of the turbulence. The volume transports per unit width, $M_x=\int u\,\dd z$ and $M_y=\int v\,\dd z$ in $\mathrm{m^2/s}$, are

$$
M_x = \frac{\tau_y}{\rho f},\qquad M_y = -\frac{\tau_x}{\rho f} .
$$

An eastward wind ($\tau_x>0$) moves water southwards in the northern hemisphere. The **Ekman transport** is at right angles to the wind, to the right in the north and to the left in the south.

This has two great consequences.

- **Upwelling.** Where the wind blows along a coast so that the transport is directed offshore, deeper water must rise to replace what leaves. It is cold and rich in nutrients. The coasts of California and Peru owe their fisheries to it.
- **Gyres.** Between the trade winds (from the east) and the mid-latitude westerlies, Ekman transport converges and piles up water into a broad low hill. The geostrophic flow around the hill is clockwise in the northern hemisphere. Because $f$ varies with latitude, the return flow is squeezed against the *western* side of each ocean basin into narrow fast currents, such as the Gulf Stream and the Kuroshio.

## The overturning circulation

In a few places at high latitudes, cooling and the salt rejected by growing sea ice make surface water dense enough to sink to great depth. It spreads through the ocean basins and returns to the surface elsewhere, helped by winds around Antarctica and by the slow mixing that tides and winds maintain. This **thermohaline** or overturning circulation is weak in speed but important in effect: it stores heat and dissolved gases in the deep sea for hundreds of years.

Ocean transports are measured in **sverdrups**, $1\unit{Sv} = 10^6\unit{m^3/s}$. If $17\unit{Sv}$ flow north near the surface of the Atlantic and return at depth $15\unit{K}$ colder, the heat carried north is

$$
17\times10^6\times1025\times3990\times15\unit{W} \approx 1.0\times10^{15}\unit{W},
$$

with $3990\unit{J/(kg\,K)}$ for the specific heat of sea water. These are round figures of the right size for the North Atlantic.

## Waves

Surface waves are restored by gravity. When the wavelength $L$ is much greater than the depth $h$, the water moves almost horizontally, at the same speed $u$ from top to bottom. The pressure gradient is that of the surface slope, and the level rises where flow converges. For small amplitudes, without rotation or friction,

$$
\frac{\partial u}{\partial t} = -g\frac{\partial\eta}{\partial x},\qquad
\frac{\partial\eta}{\partial t} = -h\frac{\partial u}{\partial x} .
$$

Differentiate the second in time and insert the first:

$$
\frac{\partial^2\eta}{\partial t^2} = gh\,\frac{\partial^2\eta}{\partial x^2} ,
$$

a wave equation with speed $c=\sqrt{gh}$, the same for all long waves. In deep water, $h\gtrsim L/2$, the speed is instead $c = gT_w/(2\pi)$, where $T_w$ is the period (derived in *gravity waves*). Long swell outruns short waves and arrives first from a distant storm. The water itself only circles in place, and at a depth of $L/2$ its motion has faded to $e^{-\pi}=4\%$ of the surface value.

## Tides

The Moon, of mass $M$ at distance $d$, pulls the near side of the Earth more strongly than its centre. The difference over one Earth radius $R$ is

$$
\frac{GM}{(d-R)^2}-\frac{GM}{d^2}\approx\frac{2GMR}{d^3} = 1.1\times10^{-6}\unit{m/s^2} .
$$

On the far side the pull is weaker than at the centre by the same amount, so there are two bulges. An ocean in equilibrium with this force would have a range of about $0.5\unit{m}$. The Sun's contribution is $46\%$ as large. The two add at new and full moon (**spring tides**) and partly cancel at the quarters (**neap tides**).

The Earth turns under the bulges once per lunar day of $24.84\unit{h}$, because the Moon has moved on meanwhile. High tides are thus $12.42\unit{h}$ apart where this component dominates.

Real tides are not equilibrium bulges. To follow the Moon at the equator a bulge would have to travel at about $450\unit{m/s}$, but a long wave in an ocean of mean depth $3700\unit{m}$ travels at only $\sqrt{gh}=190\unit{m/s}$. The tide is a forced long wave that rotates around the basins, guided by coasts and the Coriolis force. It is much enhanced where a bay happens to resonate.

## Worked examples

**A Gulf Stream-like current.** At $35^\circ$, $f=8.37\times10^{-5}\unit{s^{-1}}$. A surface speed of $1\unit{m/s}$ needs a slope $fv/g = 8.5\times10^{-6}$: the sea rises $0.85\unit{m}$ over a width of $100\unit{km}$. With $\rho_1=1026$ and $\rho_2=1028\unit{kg/m^3}$ the interface descends by $\frac{1026}{2}\times0.85 = 440\unit{m}$. If the moving layer is $200\unit{m}$ thick on the shallow side and $640\unit{m}$ on the other, the transport is $1\times10^5\times420\unit{m^3/s} = 42\unit{Sv}$.

**Upwelling.** A wind stress of $0.1\unit{N/m^2}$ along a coast at $35^\circ$ gives $M = 0.1/(1025\times8.37\times10^{-5}) = 1.2\unit{m^2/s}$. If the water is replaced within $20\unit{km}$ of the shore, it must rise at $1.2/(2\times10^4) = 5.8\times10^{-5}\unit{m/s}$, or $5\unit{m}$ per day.

**A tsunami** is a long wave even in the open ocean. With $h=4000\unit{m}$, $c=198\unit{m/s}$, about $710\unit{km/h}$, and it crosses $9000\unit{km}$ in less than $13\unit{h}$.

## Checks

- **Dimensions.** $(g/f)\,\partial\eta/\partial x$ is $(\mathrm{m/s^2})\,\mathrm s = \mathrm{m/s}$. $\tau/(\rho f)$ is $\mathrm{(kg\,m^{-1}s^{-2})/(kg\,m^{-3}s^{-1})} = \mathrm{m^2/s}$.
- **Equal densities.** As $\rho_2\to\rho_1$ no finite tilt of the interface can bring the deep water to rest: a uniform ocean moves at all depths.
- **Equator.** Both the geostrophic and the Ekman formula diverge for $f\to0$. There other balances apply.

## Common mistakes and limits

- **Expecting surface water to follow the wind.** The transport of the whole layer is at right angles to it. The surface itself moves at an intermediate angle.
- **Thinking that water flows downhill from the hill of a gyre.** With rotation it flows around it.
- **Calling a tsunami a tidal wave.** It is started by a sudden displacement of the water, mostly by earthquakes, and has nothing to do with tides.
- **Taking heat for the only motor.** Without wind and tidal mixing the deep circulation would be much weaker.
- **Using the linear density formula over wide ranges.** The change of $\alpha$ with temperature, and at depth the pressure, must be included.

## Connections

The page carries the geostrophic balance of [atmospheric dynamics](atmospheric-dynamics.md), and through it the [Coriolis force](../../mechanics/kinematics/coriolis-force.md), into the sea. The heat transported by currents enters [Earth's radiative balance](../climate-and-energy/earths-radiative-balance.md) as a transfer from low to high latitudes, and the coupling of ocean and atmosphere is a central part of *climate models*.
