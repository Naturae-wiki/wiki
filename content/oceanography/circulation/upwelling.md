---
id: oceanography/circulation/upwelling
title: "Coastal and equatorial upwelling"
summary: "How alongshore winds and equatorial divergence bring cold, nutrient-rich water to the surface, and the productive upwelling systems."
prerequisites: [oceanography/circulation/ekman-transport]
tags: [upwelling, ekman-transport, coastal-ocean, equatorial-divergence, nutrients]
aliases: [risalita di acque profonde, upwelling costiero, upwelling equatoriale]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Upwelling"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Upwelling"
    license: "CC-BY-SA-4.0"
    note: "Types of upwelling, coastal rate 5-10 m per day, the five coastal systems, 25% of the marine catch from 5% of the area, Oregon and Peru seasons, equatorial divergence, El Nino."
---

On a summer day off northern California the land is hot and the water is cold, colder than it is farther out to sea. The coldest water often appears when the wind blows most steadily, and it blows not from the land or the sea but *along* the coast, towards the equator. The surface water has been moved offshore, and water from below has taken its place.

This rise of deeper water is called **upwelling**. It is slow, several metres per day, and yet it feeds some of the richest fisheries in the world. Sunlit water is usually poor in nutrients, because plankton use them up and sinking remains carry them down. The deeper water has nutrients but no light. Upwelling brings the two together.

## Why the water has to rise

The [Ekman transport](ekman-transport.md) of the wind-stirred layer is at right angles to the wind stress $\tau$, to the right in the northern hemisphere and to the left in the southern. Its size, per metre of coast, is

$$
M=\frac{\tau}{\rho|f|},
$$

in $\mathrm{m^2/s}$, with $\rho$ the density of sea water and $f$ the Coriolis parameter. If the wind has the coast on its left in the northern hemisphere, or on its right in the southern, $M$ points out to sea. No water can come through the coast to replace it, so it must come from below. Along the west coasts of the continents this happens when the wind blows towards the equator, in both hemispheres: from the north off California, from the south off Peru. The reverse wind pushes surface water ashore and causes *downwelling*.

This gives the volume that rises, not the width of the strip in which it does so. For that we need the layering of the ocean.

## How wide, how fast: a two-layer model

Let a light layer of thickness $H$ lie on deep, denser water at rest. Take $x$ out to sea from a straight coast at $x=0$, and $y$ along the coast in the direction of the wind (for an upwelling wind in the northern hemisphere, $x,y$ and the upward axis then form a right-handed set). Assume a uniform wind that starts at $t=0$, no friction, no variation along the coast, small changes of thickness $h'(x,t)$, and an alongshore current that is always in geostrophic balance with the offshore pressure gradient. Let $g'=g\,\Delta\rho/\rho$ be the reduced gravity. Then

$$
fv=g'\frac{\partial h'}{\partial x},\qquad
\frac{\partial v}{\partial t}+fu=\frac{\tau}{\rho H},\qquad
\frac{\partial h'}{\partial t}+H\frac{\partial u}{\partial x}=0 .
$$

Here $u$ is the speed offshore and $v$ the speed along the coast. Differentiate the first equation in time and insert the third: $f\,\partial v/\partial t=-g'H\,\partial^2u/\partial x^2$. Put this in the second, divided by $f$:

$$
u-R^2\frac{\partial^2u}{\partial x^2}=\frac MH,\qquad R=\frac{\sqrt{g'H}}{f}.
$$

The length $R$ is the **Rossby radius of deformation**. The solution that vanishes at the coast and stays finite far away is $u=(M/H)(1-e^{-x/R})$. Far out it is the full Ekman flow; the thinning of the light layer near the coast supplies the difference:

$$
\frac{\partial h'}{\partial t}=-\frac MR\,e^{-x/R},\qquad
v=\frac{\tau t}{\rho H}\,e^{-x/R}.
$$

So the interface rises at the speed $M/R$ at the coast, within a strip of width $R$. At the same time a **coastal jet** grows in the direction of the wind. At $x=0$ the wind accelerates the water directly, since $u=0$ there and the Coriolis force has nothing to act on.

![Left: the interface between light and dense water in the two-layer model with the numbers of the worked example, at the start and after 2, 4 and 6 days of steady wind. Right: northward Ekman transport near the equator for a westward wind stress of 0.05 newtons per square metre, without friction (dashed) and with a drag of one day (solid). It changes sign at the equator](../../../figures/oceanography/circulation/coastal-and-equatorial.svg)

## Worked example

At $40^\circ$, $f=9.37\times10^{-5}\unit{s^{-1}}$. Take $\tau=0.10\unit{N/m^2}$, $H=60\unit{m}$ and $\Delta\rho=2.0\unit{kg/m^3}$, so that $g'=0.0191\unit{m/s^2}$. Then

$$
M=\frac{0.10}{1025\times9.37\times10^{-5}}\unit{m^2/s}=1.04\unit{m^2/s},\qquad
R=\frac{\sqrt{0.0191\times60}}{9.37\times10^{-5}}\unit{m}=11.4\unit{km}.
$$

The interface at the coast rises at $M/R=9.1\times10^{-5}\unit{m/s}=7.9\unit{m}$ per day. After three days it has risen by $24\unit{m}$, and the jet flows at $0.42\unit{m/s}$. At this rate the dense water would reach the surface after about a week. By then the changes of thickness are no longer small and the model has stopped being valid: a *front* forms and moves offshore.

**Checks.** The calculated rate lies within the usual range for coastal upwelling, $5$ to $10\unit{m}$ per day. A coast $1000\unit{km}$ long supplies $1.04\times10^6\unit{m^3/s}$, about one sverdrup. If $R\to0$, the same volume rises in a thinner strip and faster, as it must. The jet is an overestimate, since friction and pressure gradients along the coast limit it in reality.

## Along the equator

The Coriolis parameter $f$ changes sign at the equator. Under the easterly trade winds ($\tau_x<0$, with $x$ now east and $y$ north), the Ekman transport $M_y=-\tau_x/(\rho f)$ is northwards in the northern hemisphere and southwards in the southern. The surface water parts along the equator, and water rises from below, although no coast is present.

**Size.** With $\tau_x=-0.05\unit{N/m^2}$ and $f=1.27\times10^{-5}\unit{s^{-1}}$ at $5^\circ$, each side loses $3.8\unit{m^2/s}$. Spread over the $1110\unit{km}$ between $5^\circ$ south and $5^\circ$ north, the mean upward speed is

$$
\frac{2\times3.8}{1.11\times10^{6}}\unit{m/s}=6.9\times10^{-6}\unit{m/s}=0.6\unit{m}\text{ per day}.
$$

This is a rough upper estimate of the net effect: friction reduces the transport so near the equator, and part of the loss is replaced by geostrophic flow returning just below the surface. The formula itself fails at $f=0$. Adding a simple drag $-ru$, $-rv$ on the layer gives

$$
M_y=-\frac{\tau_x}{\rho}\,\frac{f}{f^2+r^2},
$$

which is smooth, passes through zero at the equator and is steepest there. The upwelling is therefore concentrated within a distance of about $r/\beta$, where $\beta=2.29\times10^{-11}\unit{m^{-1}s^{-1}}$ is the rate of change of $f$ at the equator. For $1/r=1$ day, an assumed value, this is $500\unit{km}$. From space the result is a long band of cool water rich in chlorophyll across the eastern and central Pacific.

## The productive systems

Five coastal currents are the best-known upwelling areas: the California, Humboldt (Peru-Chile), Canary, Benguela and Somali Currents. The first four are the eastern sides of [subtropical gyres](ocean-gyres.md). The Somali Current is on a *western* side, off Somalia and Oman, and its upwelling follows the seasonal monsoon winds.

It is often quoted that five upwelling areas with $5\%$ of the ocean surface give about $25\%$ of the marine fish catch. The catch per unit area is then

$$
\frac{0.25/0.05}{0.75/0.95}\approx6
$$

times that of the rest of the ocean. Catches also depend on how much people fish, so this is not a direct measure of productivity.

The supply varies. Off Oregon there are typically four or five strong events in a season of six months, separated by calmer periods in which plankton can grow. Off Peru upwelling continues for most of the year. During *El Niño* the trade winds weaken and the thermocline off South America lies deeper. The wind along the coast may still lift water, but from the warm, nutrient-poor layer above the thermocline. Productivity then falls sharply.

Other places have upwelling too. Around Antarctica the westerlies drive surface water north and draw deep water up within and south of the [Antarctic Circumpolar Current](antarctic-circumpolar-current.md). In the subpolar gyres and beneath a slow tropical cyclone, the curl of the wind stress makes the surface water diverge. Islands and seamounts deflect currents upwards.

## Common mistakes and observation

- **Thinking that an offshore wind causes it.** On scales longer than a day the wind *along* the coast matters most, because the transport is perpendicular to the wind.
- **Imagining water from the abyss.** Coastal upwelling usually draws on the upper few hundred metres.
- **Equating cold with productive.** Light, the time spent near the surface and trace metals such as iron also limit growth.
- **Confusing the speeds.** The offshore flow is of the order of centimetres per second, the rise a ten-thousandth of a metre per second.

Such a slow rise is hard to measure directly. It is inferred from surface temperature and ocean colour seen by satellite, from winds, and from sections of temperature, on which the tilted layers of the figure can be recognised.
