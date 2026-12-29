---
id: hydrology/surface-water/flood-routing
title: "Flood routing"
summary: "How a flood wave moves and attenuates along a river and through a reservoir, Muskingum and level-pool routing."
prerequisites: [hydrology/surface-water/unit-hydrograph, structural-engineering/geotechnical-and-hydraulic-engineering/open-channel-flow]
tags: [hydrology, flood-routing, muskingum, kinematic-wave, reservoir-routing]
aliases: [propagazione delle piene, laminazione delle piene, metodo Muskingum]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Flood routing (redirect to the article on hydrological routing)"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Flood_routing"
    license: "CC-BY-SA-4.0"
    note: "Purpose of routing, attenuation and lag, storage equation, distinction between hydraulic, hydrologic and semi-distributed (Muskingum-Cunge) methods."
  - title: "Shallow water equations"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Shallow_water_equations"
    license: "CC-BY-SA-4.0"
    note: "One-dimensional Saint-Venant equations, diffusive and kinematic wave approximations and when each is valid."
---

A flood that leaves the mountains as a sharp, high pulse usually reaches the plain later, lower and longer. The water has not been lost: part of it was parked on the way. While the river rises, some of the incoming water goes into filling the channel, the floodplain or a lake, and does not leave at once. When the river falls, that stored water is given back. **Flood routing** is the calculation of this process: from the [hydrograph](hydrographs-and-baseflow.md) at an upstream section, find the one downstream.

## The storage equation

Consider a river reach or a reservoir with inflow $I(t)$, outflow $O(t)$ (m³/s) and stored volume $S(t)$ (m³). If tributaries, rain and seepage are neglected, conservation of volume requires

$$
\frac{\dd S}{\dd t} = I - O .
$$

Averaging the flows over a step $\Delta t$ gives the form used in calculations, where subscripts 1 and 2 mark its beginning and end:

$$
\frac{I_1 + I_2}{2} - \frac{O_1 + O_2}{2} = \frac{S_2 - S_1}{\Delta t} .
$$

There are two unknowns, $O_2$ and $S_2$, so a second relation is needed. **Hydrologic** routing supplies a relation between storage and flows. **Hydraulic** routing solves instead the Saint-Venant equations, which add the momentum balance and give depth and velocity all along the river, at the price of detailed data on its geometry.

## Reservoirs: level-pool routing

If the surface of a lake stays horizontal, its level $H$ fixes both the storage and the outflow over a spillway, so $S$ is a function of $O$. Collect the unknowns on the left:

$$
\frac{2S_2}{\Delta t} + O_2 = I_1 + I_2 + \left(\frac{2S_1}{\Delta t} - O_1\right) .
$$

The right side is known. Tabulate $2S/\Delta t + O$ against $O$ once for all, look up $O_2$, and go on to the next step.

One property follows without calculation. Storage, and with it the outflow, is greatest when $\dd S/\dd t = 0$, that is when $I = O$. **For an uncontrolled outlet the outflow peaks where its curve crosses the falling limb of the inflow**, and its peak is lower than that of the inflow. This is a quick test of any result. It does not hold when gates are operated.

## Rivers: the Muskingum method

In a river the surface is not level. During the rise the upstream end is higher than the downstream end, and a *wedge* of extra water lies above the *prism* that would correspond to the outflow. Assume both are proportional to flow:

$$
S = K\,O + K\,x\,(I - O) = K\,\bigl[x\,I + (1-x)\,O\bigr] .
$$

Here $K$ is a storage constant with the dimension of time and $x$ a dimensionless weight, normally between 0 and 0.5. For $x = 0$ the reach is a linear reservoir. The [Texas hydraulic design manual](https://www.txdot.gov/manuals/des/hyd/chapter-4--hydrology/section-13--hydrograph-method/reservoir-versus-channel-routing.html) gives 0 to 0.3 for natural streams, with 0.2 typical.

Insert this into the storage equation and multiply by $2\Delta t$:

$$
\Delta t\,(I_1 + I_2 - O_1 - O_2) = 2K\bigl[x(I_2 - I_1) + (1-x)(O_2 - O_1)\bigr] .
$$

Collecting the terms in $O_2$ on one side,

$$
O_2\,\bigl[2K(1-x) + \Delta t\bigr] = (\Delta t - 2Kx)\,I_2 + (\Delta t + 2Kx)\,I_1 + \bigl[2K(1-x) - \Delta t\bigr]\,O_1 ,
$$

so $O_2 = C_0 I_2 + C_1 I_1 + C_2 O_1$ with, writing $N = 2K(1-x) + \Delta t$,

$$
C_0 = \frac{\Delta t - 2Kx}{N}, \qquad
C_1 = \frac{\Delta t + 2Kx}{N}, \qquad
C_2 = \frac{2K(1-x) - \Delta t}{N} .
$$

The numerators add up to $N$, so $C_0 + C_1 + C_2 = 1$: a steady flow passes unchanged. All three are non-negative if $2Kx \le \Delta t \le 2K(1-x)$. Outside this range the method can give false dips or negative flows.

**Example.** Take $K = 6$ h, $x = 0.2$, $\Delta t = 3$ h. The allowed range is 2.4 to 9.6 h. Then $N = 12.6$ h, $C_0 = 0.0476$, $C_1 = 0.4286$, $C_2 = 0.5238$. The river starts steady at 50 m³/s, and the inflow every 3 h is 50, 100, 220, 350, 400, 350, 270, 200, 150, 110, 80, 60, then 50 m³/s. The first steps are

$$
\begin{aligned}
O(3\,\text{h}) &= 0.0476 \times 100 + 0.4286 \times 50 + 0.5238 \times 50 = 52.4 \\
O(6\,\text{h}) &= 0.0476 \times 220 + 0.4286 \times 100 + 0.5238 \times 52.4 = 80.8
\end{aligned}
$$

in m³/s. Continuing, the outflow is 153, 249, 319, 330 and 298 m³/s at 9, 12, 15, 18 and 21 h. The peak falls from 400 to 330 m³/s, an **attenuation** of 18%, and arrives 6 h later. Two checks: the volume above 50 m³/s is the same in and out, and the centre of mass of the hydrograph is delayed by 6.0 h, equal to $K$.

![The inflow of the example routed through the Muskingum reach, and through a lake of 4 km² with a free spillway 40 m wide. The outflow of the lake peaks on the inflow curve; that of the river reach does not have to.](../../../figures/hydrology/surface-water/muskingum-and-level-pool-routing.svg)

The figure also shows the same flood through a lake with vertical sides, an area of 4 km² and a free spillway with $O = 1.7\,L\,H^{3/2}$ (SI units), $L = 40$ m. The level rises by 1.8 m and the peak outflow is about 283 m³/s.

## How fast the wave travels

Consider now a wide rectangular channel with discharge per unit width $q$ and depth $h$. Continuity reads $\partial h/\partial t + \partial q/\partial x = 0$, where in this section $x$ is the distance downstream. If gravity is balanced by friction, Manning's law for [open-channel flow](../../structural-engineering/geotechnical-and-hydraulic-engineering/open-channel-flow.md) gives $q = \tfrac1n h^{5/3} S_f^{1/2}$, with $S_f$ the friction slope and $n$ the roughness.

In the **kinematic wave** the friction slope equals the bed slope $S_0$. Then $q$ depends on $h$ alone and

$$
\frac{\partial h}{\partial t} + c\,\frac{\partial h}{\partial x} = 0 ,
\qquad
c = \frac{\dd q}{\dd h} = \frac53\,\frac{q}{h} = \frac53\,v .
$$

The [characteristics](../../differential-equations/partial-differential-equations/method-of-characteristics.md) carry each depth downstream at the speed $c$, which is greater than the speed $v$ of the water. With $v = 2$ m/s, a wave crosses 40 km in 3.3 h, while the water itself needs 5.6 h. Deeper parts travel faster, so the front steepens, but the kinematic peak does not decrease as long as the profile stays smooth.

Attenuation appears when the variation of depth along the river is included, while inertia is still neglected: $S_f = S_0 - \partial h/\partial x$. For a small slope $\partial h/\partial x$, expanding the square root gives $q \approx q_0(h)\,\bigl(1 - \tfrac{1}{2S_0}\,\partial h/\partial x\bigr)$. Inserting this in continuity and keeping the leading terms,

$$
\frac{\partial h}{\partial t} + c\,\frac{\partial h}{\partial x} = \mathcal D\,\frac{\partial^2 h}{\partial x^2},
\qquad
\mathcal D = \frac{q}{2S_0} .
$$

The flood wave moves and spreads like a drifting patch of heat. Gentle rivers have a large $\mathcal D$ and flatten floods strongly; steep torrents hardly do. With $q = 5$ m²/s and $S_0 = 5\times10^{-4}$, $\mathcal D = 5000$ m²/s.

The two descriptions meet in the **Muskingum-Cunge** method, which chooses the parameters so that a reach of length $\Delta x$ has the same delay and spreading as this equation:

$$
K = \frac{\Delta x}{c}, \qquad x_\text{M} = \frac12\left(1 - \frac{q}{S_0\,c\,\Delta x}\right) .
$$

For the numbers above, with $c = 3.33$ m/s and $\Delta x = 20$ km, $K = 1.7$ h and $x_\text{M} = 0.425$. No recorded flood is needed.

## Common mistakes

- **Adding peaks of tributaries.** Their timing decides: peaks that coincide stack up, while staggered ones give a longer, lower flood. Delaying one flood can even make it coincide with another.
- **Neglecting lateral inflow.** Between two gauges the volume usually grows, and calibrating $K$ and $x$ without correcting for it distorts both.
- **Using parameters from a small flood for a large one.** The speed changes with depth, and once the floodplain is occupied storage grows sharply.
- **Muskingum where backwater rules.** Tides, dams downstream or very flat reaches need the full hydraulic equations.

Routing links the sub-basins of a rainfall-runoff model, supports flood forecasting, and measures what [reservoirs](reservoirs.md) and floodplains contribute to reducing [flood risk](floods-and-flood-risk.md).
