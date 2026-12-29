---
id: oceanography/circulation/mesoscale-eddies
title: "Mesoscale eddies and rings"
summary: "The ocean weather: eddies of tens to hundreds of kilometres, warm and cold core rings, and their role in transport."
prerequisites: [oceanography/circulation/geostrophic-currents, meteorology/weather-systems/baroclinic-instability]
tags: [mesoscale, ocean-eddies, gulf-stream-rings, rossby-radius, eddy-transport]
aliases: [vortici a mesoscala, vortici oceanici a mesoscala, anelli della corrente del Golfo]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Eddy (fluid dynamics)"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Eddy_(fluid_dynamics)"
    license: "CC-BY-SA-4.0"
    note: "Section on mesoscale ocean eddies: 10-500 km, days to months, origin in baroclinic instability or flow past obstacles, warm eddies anticyclonic and cold cyclonic, chlorophyll contrast."
  - title: "Cold core ring"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Cold_core_ring"
    license: "CC-BY-SA-4.0"
    note: "Diameter 100-300 km, lifetime of a few weeks to a year, formation from pinched Gulf Stream meanders, transport of nutrients and organisms into the Sargasso Sea."
  - title: "Rossby radius of deformation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Rossby_radius_of_deformation"
    license: "CC-BY-SA-4.0"
    note: "Baroclinic radius in the ocean above 200 km near the equator and below 10 km at high latitude; eddy size varies with latitude in the same way."
---

A map of average currents shows smooth, basin-wide gyres. A map of the currents on one particular day looks quite different: it is crowded with swirls, some turning clockwise and some anticlockwise, which drift, merge and fade over weeks and months. In many places the current of the day has little to do with the long-term average, just as today's wind may blow against the prevailing one.

These swirls are the weather of the ocean. They are the counterpart of the highs and lows on a weather map, but smaller, slower to change and much longer-lived.

## What counts as mesoscale

**Mesoscale eddies** are roughly circular currents with a diameter between about $10$ and $500\unit{km}$ that last from days to months. They are large enough for the Earth's rotation to control them, and small compared with an ocean basin. There are two main origins.

- **Instability of currents.** A strong current such as the Gulf Stream, the Kuroshio, the Agulhas Current or the [Antarctic Circumpolar Current](antarctic-circumpolar-current.md) flows along steeply tilted density layers. The tilt stores potential energy, and [baroclinic instability](../../meteorology/weather-systems/baroclinic-instability.md) releases it: small waves on the current grow into meanders, and meanders close into eddies.
- **Obstacles.** Islands and capes shed eddies in their lee, as at Madeira and the Canary Islands.

The natural size follows from a comparison of two effects. Gravity tries to flatten a tilted layer, rotation holds it in place, and the two are equally important at the **Rossby radius of deformation**. For a light layer of thickness $H$ on deep water at rest, with reduced gravity $g'=g\,\Delta\rho/\rho$ and Coriolis parameter $f$,

$$
R=\frac{\sqrt{g'H}}{|f|}.
$$

With $g'=0.020\unit{m/s^2}$ and $H=500\unit{m}$ this is $125\unit{km}$ at latitude $10^\circ$, $38\unit{km}$ at $35^\circ$ and $25\unit{km}$ at $60^\circ$. In the real ocean the layering also weakens towards the poles, and the radius ranges from more than $200\unit{km}$ near the equator to less than $10\unit{km}$ at high latitudes. Eddies are larger in the tropics for the same reason. In the atmosphere $R$ is near $1000\unit{km}$, which is why lows on a weather map are so much larger.

## Warm and cold, high and low

Consider a circular eddy in the northern hemisphere, with $r$ the distance from the centre, $\eta(r)$ the height of the sea surface and $v$ the swirl speed, positive anticlockwise. If the balance is [geostrophic](geostrophic-currents.md), $v_\text{g}=(g/f)\,\dd\eta/\dd r$. The water also needs a centripetal acceleration $v^2/r$, supplied by the difference between the pressure force and the Coriolis force:

$$
\frac{v^2}{r}+fv=g\frac{\dd\eta}{\dd r}=fv_\text{g}.
$$

This is the *gradient* balance. Since $v^2/r$ is positive in both senses of rotation, a cyclone is slower than its geostrophic speed and an anticyclone faster.

Below the surface the layers tilt the other way. If the deep water is at rest, its pressure is uniform, and the thickness anomaly $h'$ of the light layer is $h'=(g/g')\,\eta$.

- **Cold-core, cyclonic.** The surface is low and the thermocline is raised. Cold water lies nearer the surface than outside.
- **Warm-core, anticyclonic.** The surface is high and the thermocline is pushed down. A lens of warm water fills the centre.

In the southern hemisphere the senses of rotation are reversed, while cyclones are still cold and low. Some eddies whose core lies at depth do not follow this simple pairing.

## Rings of the Gulf Stream

A large meander of a jet can close on itself and pinch off. The new eddy is wrapped in a strip of the original current, and contains water from the *other* side of it. South of the Gulf Stream one finds **cold-core rings** with slope water inside, in the warm Sargasso Sea; north of it there are **warm-core rings** with Sargasso water inside. Cold-core rings are typically $100$ to $300\unit{km}$ across and last from a few weeks to a year.

**Worked example.** Take a cold ring at $35^\circ$ north ($f=8.37\times10^{-5}\unit{s^{-1}}$) with a depression $\eta=-\eta_0e^{-r^2/2L^2}$, $\eta_0=0.50\unit{m}$ and $L=60\unit{km}$; these are round values. The geostrophic speed is greatest at $r=L$:

$$
v_\text{g}=\frac{g\eta_0}{fL}e^{-1/2}=0.59\unit{m/s}.
$$

The gradient balance at that radius, $v^2/L+fv=fv_\text{g}$, gives $v=0.54\unit{m/s}$. A warm ring with the opposite height would turn at $0.69\unit{m/s}$. The water of the cold ring goes round in $2\pi L/v=8.1$ days. The thermocline is raised by $g\eta_0/g'=245\unit{m}$ at the centre.

**Checks.** The Rossby number $v/(fL)=0.11$ is small, so the geostrophic estimate is good to between ten and twenty per cent, as found. The uplift is less than the layer thickness of $500\unit{m}$, so the model is not contradicted, though the change is hardly small.

![Left: section through the cold ring of the worked example (blue) and a warm ring of opposite height (red): sea surface above, in metres, and base of the light layer below, on a different scale. Right: swirl speeds from the gradient balance, with the geostrophic speed dashed, which would be equal for both](../../../figures/oceanography/circulation/warm-and-cold-rings.svg)

## Why eddies drift west

An eddy is not simply carried by the mean current. On a sphere it moves by itself. In the two-layer model small disturbances of an ocean at rest obey conservation of potential vorticity, quoted here without proof:

$$
\frac{\partial}{\partial t}\left(\nabla^2\psi-\frac{\psi}{R^2}\right)+\beta\frac{\partial\psi}{\partial x}=0,
$$

with $\psi$ the streamfunction, $x$ east and $\beta$ the northward gradient of $f$. Insert a wave $\psi\propto\cos(kx+ly-\omega t)$: the phase moves east at the speed

$$
c=\frac\omega k=-\frac{\beta}{k^2+l^2+1/R^2}.
$$

It is negative, so the motion is westward, and never faster than $\beta R^2$. At $35^\circ$ with $R=38\unit{km}$, this limit is $1.87\times10^{-11}\times(3.78\times10^4)^2=0.027\unit{m/s}$, or $2.3\unit{km}$ per day. A strong eddy is not a small wave, but large eddies in the open ocean are observed to drift west at speeds of this order. Near a jet the current can carry them the other way.

The swirl in our ring is $20$ times faster than the drift. Such an eddy traps its core water and carries it along, whereas a weak wave lets the water pass through.

## What eddies carry

**Heat and salt.** Let a ring $200\unit{km}$ across and $500\unit{m}$ deep be on average $5\unit{K}$ colder than its new surroundings (assumed). With density $1025\unit{kg/m^3}$ and specific heat $3990\unit{J/(kg\,K)}$, its volume of $1.6\times10^{13}\unit{m^3}$ has a deficit of $3.2\times10^{20}\unit{J}$. One such ring each year sent south is equivalent to a steady northward heat flux of $1.0\times10^{13}\unit{W}$. Ten would give $0.1\times10^{15}\unit{W}$, a tenth of the heat transport estimated for the Atlantic overturning in [physical oceanography](../../geophysics/atmosphere-and-ocean/physical-oceanography.md).

**Momentum and energy.** Eddies draw potential energy from the tilted layers. In the Southern Ocean, where no mean geostrophic flow can cross the latitudes of Drake Passage above the ridges, they carry much of the heat southwards.

**Life.** Rings take organisms and nutrients into water where they would not otherwise be found. Raised layers in cyclones can bring nutrients into the light. In the subtropical North Atlantic cyclones are associated with more chlorophyll at the surface and anticyclones with less, but this is a tendency, with exceptions.

## Observing and modelling them, and common mistakes

Eddies were hard to see from ships, which cross them too slowly and too rarely. [Satellite altimetry](../observing-and-climate/satellite-altimetry.md) now maps the height of the sea surface in and around them. Thermal images show the rings, and floats caught in them record their structure below the surface.

A model must have a grid clearly finer than $R$ to produce realistic eddies by itself, which is most demanding at high latitudes. Coarser climate models represent their average effect by a formula, an important source of uncertainty in [ocean circulation models](../observing-and-climate/ocean-circulation-models.md).

- **Calling them small turbulence.** Large eddies hold a great part of the ocean's kinetic energy. They do not just diffuse; they can also strengthen a jet.
- **Assuming that a cold patch at the surface marks a cyclone.** The surface may be warmed by the Sun while the core remains cold. Sea level is a better guide.
- **Confusing swirl with drift.** Half a metre per second around the centre, a few centimetres per second for the eddy as a whole.
