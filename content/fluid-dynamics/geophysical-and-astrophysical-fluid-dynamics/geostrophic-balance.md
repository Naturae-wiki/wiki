---
id: fluid-dynamics/geophysical-and-astrophysical-fluid-dynamics/geostrophic-balance
title: Geostrophic balance
summary: "The balance between the Coriolis force and the pressure gradient that governs large-scale atmospheric and ocean flows."
prerequisites: [fluid-dynamics/geophysical-and-astrophysical-fluid-dynamics/coriolis-effect, fluid-dynamics/geophysical-and-astrophysical-fluid-dynamics/rotating-flows]
tags: [fluid-dynamics, geostrophic-balance, ocean-currents, thermal-wind, rossby-radius]
aliases: [equilibrio geostrofico, bilancio geostrofico]
references:
  - title: "Geostrophic wind"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Geostrophic_wind"
    license: "CC-BY-SA-4.0"
    note: "Flow along isobars, high pressure on the right in the north; f = 2Ω sin(latitude); failure at the equator and with friction; currents from sea surface height."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The surface of the sea is not level. Across a strong ocean current it rises by about a metre from one side to the other. On a small lake a heap of water a metre high would collapse within minutes. In the ocean it can persist for years, because the water that starts to run down the slope is turned aside by the Coriolis force until it runs *along* it. This balance of pressure and rotation is called geostrophic, and it lets us read currents and winds from a map of heights or pressures.

## The idea in words

The [Coriolis effect](coriolis-effect.md) page followed one parcel of air pushed by a constant pressure force: on average it drifts at right angles to the force. Here we look at the steady state of the whole fluid. Picture the lines of equal pressure as contour lines on a map. In a fluid without rotation the flow goes downhill, across the contours. In a rapidly rotating fluid it follows the contours, like a hiker who keeps the slope always on the same side: high pressure on the right in the northern hemisphere, on the left in the southern.

The balance is a relation between two fields, valid at each moment. It does not say which causes the other. A change in pressure alters the flow, and a change in the flow alters the pressure.

## Statement

Take local axes with $x$ to the east, $y$ to the north and $z$ up, at latitude $\lambda$, and the Coriolis parameter $f = 2\Omega\sin\lambda$ in $\mathrm{s^{-1}}$. Assume that

- the Rossby number $U/(|f|L)$ is small, for a flow of speed $U$ and horizontal size $L$, and changes in time are slow compared with $1/|f|$;
- friction is negligible, so we are away from the ground, the sea floor and the wind-stirred top layer;
- vertical velocities are small, and the fluid is in hydrostatic equilibrium, $\partial p/\partial z = -\rho g$.

In the horizontal equations of motion only the pressure force and the Coriolis force remain:

$$
-f v_y = -\frac1\rho\frac{\partial p}{\partial x},\qquad f v_x = -\frac1\rho\frac{\partial p}{\partial y} .
$$

Solving for the velocity gives the **geostrophic velocity**

$$
v_x = -\frac{1}{\rho f}\frac{\partial p}{\partial y},\qquad v_y = \frac{1}{\rho f}\frac{\partial p}{\partial x},
\qquad\text{or}\qquad \vec v_\text{g} = \frac{1}{\rho f}\,\uK\times\nabla p ,
$$

with $\rho$ in $\mathrm{kg/m^3}$, $p$ in pascals and $\vec v_\text{g}$ in $\mathrm{m/s}$.

**Along the isobars.** $\vec v_\text{g}\cdot\nabla p = 0$, so the flow is parallel to the lines of constant $p$, and its speed is $|\nabla p|/(\rho|f|)$: close lines mean fast flow.

**No divergence.** If $\rho$ and $f$ may be treated as constant, $\partial v_x/\partial x + \partial v_y/\partial y = (-\partial_x\partial_yp + \partial_y\partial_xp)/(\rho f) = 0$. The quantity $\psi = p/(\rho f)$ is a stream function. The balance alone produces no convergence and therefore no vertical motion: rising air and rain come from the small departures from it.

**Size of the pressure differences.** Reading the balance backwards, $\delta p \sim \rho|f|UL$. For a weather system with $U = 10\unit{m/s}$, $L = 1000\unit{km}$ $f = 1.03\times10^{-4}\unit{s^{-1}}$ and air of density $1.2\unit{kg/m^3}$ this gives $1.2\unit{kPa}$, or $12\unit{hPa}$. This is the order of the differences seen on ordinary weather maps.

## Slope of the sea surface

Let the surface be at height $\eta(x, y)$ above the mean level, and let the density $\rho$ be uniform near it. Atmospheric pressure is taken as uniform. Hydrostatic equilibrium gives $p = p_\text{a} + \rho g(\eta - z)$, so $\nabla p = \rho g\nabla\eta$ at every depth, and

$$
v_x = -\frac gf\frac{\partial\eta}{\partial y},\qquad v_y = \frac gf\frac{\partial\eta}{\partial x} .
$$

The density has dropped out. A satellite that measures $\eta$ with a radar thus sees the geostrophic surface current, provided that the shape the sea would have at rest (the geoid) is known.

## Change with depth: the thermal-wind relation

With uniform density the velocity is the same at every depth, as the theorem on [rotating flows](rotating-flows.md) requires. When density varies, let $\rho = \rho_0 + \rho'$, with $\rho'$ much smaller than the constant $\rho_0$, and replace $\rho$ by $\rho_0$ except where it multiplies $g$. Differentiate $\rho_0fv_y = \partial p/\partial x$ with respect to $z$, exchange the derivatives and use $\partial p/\partial z = -\rho g$:

$$
f\,\frac{\partial v_y}{\partial z} = -\frac{g}{\rho_0}\frac{\partial\rho}{\partial x},\qquad
f\,\frac{\partial v_x}{\partial z} = \frac{g}{\rho_0}\frac{\partial\rho}{\partial y} .
$$

The second equation follows in the same way. This is the **thermal-wind relation**. Horizontal differences of density are tied to a change of velocity with height. In the atmosphere they come mostly from temperature, hence the name; [atmospheric thermodynamics](../../geophysics/atmosphere-and-ocean/atmospheric-thermodynamics.md) supplies the link. Measuring temperature and salinity at several depths gives the *difference* of velocity between levels. A reference is needed for the velocity itself: often a deep level at which the water is assumed to be almost at rest.

**Two layers.** The simplest model has light water of density $\rho_1$, from the surface at $z = \eta(x)$ down to depth $h(x)$, above dense water $\rho_2$ at rest. At a point in the lower layer

$$
p = p_\text{a} + \rho_1g(\eta + h) + \rho_2g(-h - z) .
$$

If the lower layer is at rest, $\partial p/\partial x = 0$, and

$$
\frac{\dd h}{\dd x} = \frac{\rho_1}{\rho_2 - \rho_1}\frac{\dd\eta}{\dd x},\qquad
v_y = \frac gf\frac{\dd\eta}{\dd x} = \frac{g'}{f}\frac{\dd h}{\dd x},\qquad g' = g\,\frac{\rho_2 - \rho_1}{\rho_1} .
$$

Where the surface rises, the boundary between the layers sinks, hundreds of times more steeply. The quantity $g'$ is called the *reduced gravity*.

![Left: section through a current in the northern hemisphere, looking downstream. The surface rises to the right (vertical scale strongly exaggerated) and the light water is deeper there. In the light layer the pressure force to the left balances the Coriolis force to the right; in the dense layer the two slopes compensate and there is no pressure force. Right: a step in sea level released from rest in a rotating frame. It relaxes only within about one deformation radius a, where a current along the step holds the slope that remains](../../../figures/fluid-dynamics/geophysical-and-astrophysical-fluid-dynamics/geostrophic-current-and-adjustment.svg)

## How the balance is reached

Why does the heap of water not simply flatten? Take a layer of uniform density and mean depth $H$ over a flat bottom, with constant $f > 0$. At $t = 0$ it is at rest with a step in its surface: $\eta = \eta_0$ for $x > 0$ and $-\eta_0$ for $x < 0$, with $\eta_0 \ll H$. Nothing depends on $y$. For small amplitude and motion independent of depth,

$$
\frac{\partial v_x}{\partial t} - fv_y = -g\frac{\partial\eta}{\partial x},\qquad
\frac{\partial v_y}{\partial t} + fv_x = 0,\qquad
\frac{\partial\eta}{\partial t} + H\frac{\partial v_x}{\partial x} = 0 .
$$

Differentiate the second equation with respect to $x$ and replace $\partial v_x/\partial x$ by means of the third:

$$
\frac{\partial}{\partial t}\left(\frac{\partial v_y}{\partial x} - \frac{f\eta}{H}\right) = 0 .
$$

The quantity in brackets keeps its initial value at each $x$, namely $-f\eta_\text{i}/H$, where $\eta_\text{i}$ is the step. Suppose that waves carry away the unsteady part and leave a steady state, in which $v_y = (g/f)\,\partial\eta/\partial x$. Inserting this,

$$
\frac{\dd^2\eta}{\dd x^2} - \frac{\eta}{a^2} = -\frac{\eta_\text{i}}{a^2},\qquad a = \frac{\sqrt{gH}}{|f|} .
$$

The length $a$ is the **Rossby radius of deformation**: the distance covered by a long gravity wave, of speed $\sqrt{gH}$, in the time $1/|f|$. The solution that is bounded, continuous and has continuous slope at $x = 0$ is, for $x > 0$,

$$
\eta = \eta_0\left(1 - e^{-x/a}\right),\qquad v_y = \frac{g\eta_0}{fa}\,e^{-x/a} ,
$$

while for $x < 0$ $\eta$ is the opposite of its value at $-x$ and $v_y$ is the same as at $-x$. The step has softened only over a distance of about $a$. Farther away nothing has changed.

**Energy.** Per unit length along $y$, the potential energy lost is $\tfrac12\rho g\eta_0^2\int[1 - (1 - e^{-|x|/a})^2]\dd x = \tfrac32\rho g\eta_0^2a$. The kinetic energy of the current is $\tfrac12\rho H(g\eta_0/fa)^2\int e^{-2|x|/a}\dd x = \tfrac12\rho g\eta_0^2a$, since $gH = f^2a^2$. Only a third of the energy released is in the current. The rest has left with the waves.

## Worked examples

**A strong current.** At $38^\circ$ north, $f = 8.98\times10^{-5}\unit{s^{-1}}$. The sea level rises by $1.0\unit{m}$ over $100\unit{km}$ towards the east. Then

$$
v_y = \frac{9.81}{8.98\times10^{-5}}\times10^{-5}\unit{m/s} = 1.1\unit{m/s}
$$

towards the north, with the high water on its right. The Rossby number is $1.1/(8.98\times10^{-5}\times10^5) = 0.12$, so errors of the order of ten per cent are to be expected. If $\rho_1 = 1027$ and $\rho_2 = 1029\unit{kg/m^3}$, the light layer thickens by $1.0\times1027/2\unit{m} = 514\unit{m}$, say from $200$ to $714\unit{m}$. The volume carried is

$$
\int v_yh\,\dd x = \frac{g'}{2f}\left(h_2^2 - h_1^2\right) = \frac{0.0191}{2\times8.98\times10^{-5}}\left(714^2 - 200^2\right)\unit{m^3/s} = 5.0\times10^7\unit{m^3/s} .
$$

The width of the current does not enter.

**Adjustment of a shallow sea.** Let $H = 50\unit{m}$ and $f = 1.03\times10^{-4}\unit{s^{-1}}$. Long waves run at $22\unit{m/s}$ and $a = 215\unit{km}$. A step with $\eta_0 = 10\unit{cm}$ leaves a current of $g\eta_0/(fa) = 4.4\unit{cm/s}$ at its centre. A disturbance only $10\unit{km}$ wide in the same sea is much smaller than $a$, and spreads out as if there were hardly any rotation.

## Checks and limiting cases

- **Dimensions.** $(g/f)\,\partial\eta/\partial x$ is in $\mathrm{(m/s^2)\,s = m/s}$, and $\sqrt{gH}/f$ in $\mathrm{m}$.
- **Uniform density.** The thermal-wind relation gives $\partial\vec v/\partial z = 0$ for the horizontal velocity.
- **No rotation.** As $f \to 0$, $a \to \infty$, and at any fixed distance the step flattens completely. The water at the centre moves at $g\eta_0/(fa) = \eta_0\sqrt{g/H}$, whatever $f$ is, but the Coriolis force needs a time of order $1/|f|$ to turn this motion from *across* the step to *along* it. Without rotation that never happens.

## Common mistakes and limits

- **Using it near the equator.** There $f \to 0$ and the formula gives absurd speeds.
- **Using it as a forecast.** It contains no time derivative. The evolution comes from the small terms that were dropped.
- **Forgetting friction.** Near the ground and the sea floor the flow is slowed and crosses the isobars towards low pressure.
- **Forgetting curvature.** Round a tight vortex the centripetal acceleration is not negligible, and the balance has three terms.
- **Taking a slope of the surface for the whole story.** Deep down, tilted layers of density can cancel the effect of the surface, as in the two-layer example.

## Connections

The page combines the [Coriolis effect](coriolis-effect.md) with the scaling of [rotating flows](rotating-flows.md), and its thermal-wind relation replaces the Taylor-Proudman theorem when density varies. Vertical differences of density are the subject of *stratification*. Winds, friction near the ground and the jet stream are worked out in *atmospheric dynamics*, and currents in *physical oceanography*.
