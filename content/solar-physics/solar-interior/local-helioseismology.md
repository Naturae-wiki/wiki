---
id: solar-physics/solar-interior/local-helioseismology
title: Local helioseismology
summary: How travel times, ring diagrams and holography of solar sound waves map flows and structures below the surface, around active regions and on the far side of the Sun.
prerequisites: [solar-physics/solar-interior/p-modes-and-helioseismic-inversion]
tags: [solar-physics, solar-interior, oscillations, flows]
aliases: [eliosismologia locale]
references:
  - title: Dynamics of Large-Scale Solar Flows
    author: Hideyuki Hotta, Yuto Bekki, Laurent Gizon, Quentin Noraz, Mark Rast
    url: https://doi.org/10.1007/s11214-023-01021-6
    license: CC-BY-4.0
    note: Checked speeds of the meridional flow at the surface and at depth, conflicting results on its return flow, the 0.2 s offset, the centre-to-limb effect, and the discovery of Rossby modes.
  - title: "HMI Ring Diagram Analysis: Effects of tracking, noise and resolution"
    author: Sarbani Basu, Richard S. Bogart
    url: https://arxiv.org/abs/2206.00689
    license: CC-BY-4.0
    note: Checked the method, tile sizes of 5, 15 and 30 degrees, the tracking time of 28 h 48 min, the tracking frame and the inversion for depth.
  - title: Combined Surface Flux Transport and Helioseismic Far-Side Active Region Model (FARM)
    author: Dan Yang, Stephan G. Heinemann, Robert H. Cameron, Laurent Gizon
    url: https://doi.org/10.1007/s11207-024-02405-9
    license: CC-BY-4.0
    note: Checked the origin and tests of far-side imaging, the 79-hour maps, the size threshold, the relation between phase shift and magnetic flux, and the missing polarity.
  - title: Average surface flows before the formation of solar active regions and their relationship to the supergranulation pattern
    author: A. C. Birch, H. Schunker, D. C. Braun, L. Gizon
    url: https://doi.org/10.1051/0004-6361/201935591
    license: CC-BY-4.0
    note: Checked the converging flow of about 40 m/s before emergence, the averaging over about sixty regions, and the lack of consensus from case studies.
  - title: "Astronomy 2e, The Solar Interior: Observations"
    author: Fraknoi, Morrison, Wolff et al. (OpenStax)
    url: https://github.com/openstax/osbooks-astronomy/blob/63157f370b09c06a4cc12832384aaaf4de1ced3b/modules/m59888/index.cnxml
    license: CC-BY-4.0
    note: Checked the travel time shorter by about 6 seconds through active regions and the warning of a week or more.
  - title: Helioseismology
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Helioseismology
    license: CC-BY-SA-4.0
    note: Checked the list of local methods and the principle of holography.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A global mode fills a whole shell of the Sun. Its frequency reports the average over all longitudes, and cannot tell a sunspot at one place from quiet gas at another. To see local features one must stop listening to the note and follow the wave: when did it leave here, when did it arrive there, and was it early or late? **Local helioseismology** is the family of methods that does this. It treats the oscillations as travelling waves and uses small parts of the solar disc. With it, observers map flows under the surface and find active regions on the side of the Sun that faces away from us.

## Travel time and distance

A geophysicist has earthquakes, with a definite place and moment. The Sun is shaken everywhere all the time. The way out is statistics. Record the velocity $v$ at two surface points A and B for many hours, and form the *cross-covariance*

$$
C(\tau) = \frac1{\mathcal T}\int_0^{\mathcal T}v(A,t)\,v(B,t+\tau)\,\dd t ,
$$

where $\mathcal T$ is the length of the record. Most of the motion at A and B is unrelated and averages to zero. Waves that pass through A and later come up at B do not: they give a bump at the lag $\tau$ equal to their travel time. This is **time-distance helioseismology**, introduced in 1993.

How long should the trip take? Near the surface the Sun is almost a flat adiabatic layer, in which $c^2 = \beta z$ at depth $z$, with $\beta = (\gamma-1)g = \tfrac23\times274 = 183\unit{m/s^2}$. A ray has a fixed horizontal phase speed. At the turning depth $z_\text t$ this equals the local sound speed $c_\text t$, so the angle $\psi$ between ray and vertical obeys $\sin\psi = c/c_\text t = \sqrt{z/z_\text t}$. Use $\psi$ as the parameter, running from $0$ to $\pi$ along the whole path. With $z = z_\text t\sin^2\psi$,

$$
\dd x = \tan\psi\,\dd z = 2z_\text t\sin^2\psi\,\dd\psi,\qquad
\dd t = \frac{\dd z}{c\cos\psi} = \frac{2z_\text t}{c_\text t}\,\dd\psi .
$$

The path is a cycloid. Integrating from $0$ to $\pi$ gives the distance between the end points and the travel time:

$$
\Delta = \pi z_\text t,\qquad \tau = \frac{2\pi z_\text t}{c_\text t} = \sqrt{\frac{4\pi\Delta}{\beta}} .
$$

A wave seen again at a distance $\Delta$ has been to a depth of $\Delta/\pi$. Choosing the distance chooses the depth.

![Three methods. 1: computed ray paths between two points; the longer path goes deeper, and a flow makes the trip from A to B faster than the return. 2: at a fixed frequency the waves lie on rings in the plane of horizontal wave numbers, and a flow displaces them, here exaggerated about a hundred times. 3: waves that touched a region on the far side reach the visible side after two skips, on paths computed from a simplified solar model.](../../../figures/solar-physics/solar-interior/local-helioseismology-methods.svg)

## Flows: with the wind and against it

Sound is carried by the gas. Going with a horizontal flow $U$, a ray gains the component $U\sin\psi$ along its path, so an element of length $\dd l$ takes $\dd l/(c+U\sin\psi)\approx\dd l/c-U\,\dd x/c^2$, because $\dd x = \sin\psi\,\dd l$. Going against the flow it loses as much. The difference between the two travel times is

$$
\delta\tau = 2\int\frac{U\,\dd x}{c^2} .
$$

A change in temperature, by contrast, alters both directions equally. The *difference* of the two times therefore measures flow, and their *mean* measures sound speed. For a uniform $U$ in the flat layer, $c^2 = c_\text t^2\sin^2\psi$ and

$$
\delta\tau = 2U\int_0^\pi\frac{2z_\text t\sin^2\psi}{c_\text t^2\sin^2\psi}\,\dd\psi = \frac{4\pi z_\text tU}{\beta z_\text t} = \frac{4\pi U}{\beta}.
$$

The depth has cancelled: in this layer longer paths take more time, but in faster gas that is less affected. The formula has the right dimensions, a speed over an acceleration, and vanishes for gas at rest.

**Worked example.** Take two points $\Delta = 30\,000\unit{km}$ apart, about the width of a supergranule. The ray goes down to $z_\text t = 9500\unit{km}$, where $c_\text t = \sqrt{183\times9.55\times10^6} = 4.2\times10^4\unit{m/s}$. The trip lasts $\tau = \sqrt{4\pi\times3\times10^7/183} = 1440\unit s$, or 24 minutes. Now add the poleward *meridional flow*, which at the surface is 10 to 20 m/s. For $U = 15\unit{m/s}$,

$$
\delta\tau = \frac{4\pi\times15}{183} = 1.0\unit s .
$$

One second in 24 minutes must be found in waves with a period of five minutes. It can only be done by averaging over very many pairs of points. If one pair had an uncertainty of 30 s (an illustrative figure), $30^2 = 900$ independent pairs would be needed to reach 1 s, and $90\,000$ for 0.1 s.

Deep flows are harder still. In the simplified solar model used for the figure, a ray that touches the base of the [convection zone](solar-convection-zone.md) joins points about $44^\circ$ apart and takes 86 minutes, half of them spent above $0.9R$. (The model is a little fast: sound needs 56 minutes from centre to surface in it, against 62 in the Sun.)

## Rings

The second method, **ring-diagram analysis**, is global seismology on a tile. A patch of the disc is followed as the Sun turns, and its oscillations are Fourier analysed in both horizontal directions and in time. In gas at rest, the frequency $\omega_0(k)$ of the ridge of order $n$ depends only on the size of the horizontal wave vector $\vec k$. A cut at fixed frequency shows concentric rings, one for each $n$. A flow $\vec U$ adds a Doppler term,

$$
\omega = \omega_0(k)+\vec k\cdot\vec U ,
$$

and the rings move off centre, opposite to the flow. To see why, note that $\omega_0$ grows with $k$: where the Doppler term is positive, a smaller $k$ suffices to reach the same frequency. Each ring belongs to waves of a certain depth, so inverting the displacements of many rings gives $\vec U$ as a function of depth under the tile.

The effect is small. For waves of degree $\ell = 500$, $k = \ell/R = 7.2\times10^{-7}\unit{m^{-1}}$, and $U = 20\unit{m/s}$ shifts the frequency by $kU/2\pi = 2.3\unit{\mu Hz}$. A standard tile is $15^\circ$ wide, or $180\,000\unit{km}$, and is tracked for 28 h 48 min, which resolves only $1/(1.04\times10^5\unit s) = 9.6\unit{\mu Hz}$. The displacement is measured nevertheless, because the fit uses the whole circumference of many rings.

Tile size sets a compromise. Smaller tiles, of $5^\circ$, give sharper maps but see only the shallowest layers. Tiles of $30^\circ$ reach deeper and blur more. The measured flow is relative to the frame that follows the tile, so the tracking speed must be added back.

## Seeing the far side

**Helioseismic holography** uses the recorded wave field as a hologram. Given the motion over an area of the surface, a computer runs the waves back through a solar model and works out what they were doing at any chosen point, the focus. C. Lindsey and D. C. Braun proposed in 2000 to put that point on the *far* side of the Sun.

It works because low-degree waves cross the globe in one or two skips and lose little on the way. In the simplified model of the figure, two skips of $80^\circ$ take about three and a half hours. A strong magnetic field changes the reflecting layer, and waves that bounce in an active region come back early by several seconds. As a phase this is little: a shift of 6 s in a 300 s oscillation is $2\pi\times6/300 = 0.13\unit{rad}$, or $7^\circ$. Single maps are noisy, and some projects average over 79 hours.

The method has been tested. The STEREO spacecraft and later *Solar Orbiter* looked at the far side directly and found active regions where the seismic maps had placed them. Only large ones are reliably detected, and the maps give the amount of magnetic flux but not its sign. Still, a region that will rotate into view can be announced a week or more ahead, which matters for forecasts of [space weather](../solar-activity-and-heliosphere/space-weather.md).

## Results and open questions

Near the surface, holography and the tracking of drifting granules give closely similar flows. Averaged over about sixty cases, a converging flow of some 40 m/s is found before an active region appears. Maps of flows from ring diagrams also helped to discover, in 2018, slow *Rossby waves* of the whole Sun.

At depth the picture is disputed. Gas that flows to the poles at the top must return somewhere, at no more than about 3 to 5 m/s. Some analyses find one large cell in each hemisphere, with the return flow near the base of the convection zone, others two cells on top of each other. An unexplained offset of only 0.2 s between two instruments is enough to change the answer. Another systematic error grows from the centre of the disc to its edge and must be removed before the result can be trusted.

## Common misconceptions

- **"A travel time belongs to one ray."** Waves have wavelengths of thousands of kilometres and feel a broad region around the path. Rays are a first approximation.
- **"An early wave means hot gas."** Near sunspots the field itself changes the speed and the reflection of waves. Images of the gas below spots should be read with caution.
- **"Far-side maps are photographs."** They are inferences from waves on the near side, with a resolution far below that of an image.
- **"Rising flux is seen days ahead."** Case studies of single regions have not given a consistent picture. The clear signals are averages over many.

## Connections

This page takes the ray and turning point from [p-modes and helioseismic inversion](p-modes-and-helioseismic-inversion.md) and drops the spherical average. The meridional flow it measures is an ingredient of models of the *solar dynamo*. On Earth, correlating background noise at two stations to find a travel time complements the usual [seismology of earthquakes](../../geophysics/solid-earth/earthquake-seismology.md).
