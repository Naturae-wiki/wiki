---
id: oceanography/circulation/western-boundary-currents
title: "Western boundary currents"
summary: "Why the Gulf Stream and Kuroshio are narrow and fast, Stommel and Munk models, and western intensification."
prerequisites: [oceanography/circulation/ocean-gyres]
tags: [western-intensification, gulf-stream, stommel-model, munk-layer, beta-effect]
aliases: [correnti di confine occidentali, correnti al contorno occidentale, intensificazione occidentale]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Boundary current"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Boundary_current"
    license: "CC-BY-SA-4.0"
    note: "Eastern and western boundary currents compared, examples; Stommel's 1948 equations and the three cases (no rotation, constant f, varying f); Munk 1950 with lateral friction."
  - title: "Gulf Stream"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Gulf_Stream"
    license: "CC-BY-SA-4.0"
    note: "Width 100 km, depth 800-1200 m, maximum speed about 2.5 m/s, 30 Sv in the Florida Straits and 150 Sv south of Newfoundland, 0.6 Sv for the rivers entering the Atlantic."
---

The wind system over the North Atlantic is roughly symmetrical between east and west. The ocean below it is not. Along Europe and Africa the water drifts south in a broad, shallow, lazy current. Along North America it rushes north in a stream about $100\unit{km}$ wide, with surface speeds up to about $2.5\unit{m/s}$. The Kuroshio off Japan, the Agulhas Current off southern Africa and the currents off Brazil and eastern Australia are arranged in the same way: in every subtropical gyre the strong current is on the *western* side of the basin.

The coast has nothing special there. The asymmetry comes from the Earth being a rotating sphere. Water carried around a gyre gains spin from the wind and has to lose it again somewhere, and only on the western side can friction at the coast make up for both the wind and the change of latitude.

## What the current has to do

In a subtropical [gyre](ocean-gyres.md) the [Sverdrup balance](sverdrup-balance.md) sends water towards the equator over nearly the whole width of the basin. The return flow must

- carry the same volume back towards the pole, through a narrow strip;
- dispose of the anticyclonic vorticity that the wind puts in everywhere.

The second task decides the side. In the northern hemisphere the wind supplies negative (clockwise) vorticity. A column that flows north has a second problem: its planetary vorticity $f$ grows, so without help it would start to turn clockwise relative to the ground. For both reasons friction must supply *positive* vorticity.

Near a wall the northward speed $v$ falls to zero. If the wall is on the west, $v$ increases eastwards from the wall, and the drag of the wall turns the water anticlockwise: positive vorticity. If the wall is on the east, the drag has the opposite sign and makes matters worse. So a northward return current can be steady along a western wall and not along an eastern one. The same reasoning with signs reversed holds in the southern hemisphere, and for subpolar gyres, whose return currents flow towards the equator but again in the west.

## Stommel's model

In 1948 Henry Stommel added the simplest possible friction to the wind-driven ocean. Assume a steady, slow flow of uniform density in a flat-bottomed basin, on a plane where $f$ increases northwards at the constant rate $\beta$. Let $V_x$, $V_y$ be the transports per unit width, and let the bottom drag be proportional to them, with a coefficient $r$ in $\mathrm{s^{-1}}$:

$$
-fV_y=-\frac1\rho\frac{\partial P}{\partial x}+\frac{\tau_x}{\rho}-rV_x,\qquad
fV_x=-\frac1\rho\frac{\partial P}{\partial y}+\frac{\tau_y}{\rho}-rV_y .
$$

Differentiate the second with respect to $x$ and the first with respect to $y$, subtract, and use $\partial V_x/\partial x+\partial V_y/\partial y=0$. With the streamfunction defined by $V_y=\partial\psi/\partial x$, $V_x=-\partial\psi/\partial y$,

$$
\beta\frac{\partial\psi}{\partial x}+r\,\nabla^2\psi=\frac1\rho\,\mathrm{curl}_z\,\vec\tau .
$$

If $r$ is small, the friction term matters only where $\psi$ changes over a short distance. Far from the coasts the Sverdrup balance remains, with a solution $\psi_\text{S}$ that vanishes on the eastern coast. In a thin strip along a north-south coast the largest terms are the ones with the most $x$ derivatives, and the correction $\phi=\psi-\psi_\text{S}$ satisfies

$$
\beta\frac{\partial\phi}{\partial x}+r\frac{\partial^2\phi}{\partial x^2}=0
\quad\Rightarrow\quad \phi=C\,e^{-x/\delta_\text{S}},\qquad \delta_\text{S}=\frac r\beta .
$$

This decays *eastwards* only. It can join a western coast to the interior, but at an eastern coast it would grow into the ocean. Requiring $\psi=0$ at $x=0$, the western coast, gives $\psi=\psi_\text{S}(x)-\psi_\text{S}(0)\,e^{-x/\delta_\text{S}}$. Set $\beta=0$ and the asymmetry disappears: with constant $f$ the gyre is symmetrical, however fast the Earth turns.

![Left and centre: Stommel's streamlines, in the northern hemisphere, for the same wind and friction, first with a constant Coriolis parameter $f$, then with $f$ increasing northwards. Here the friction width is one fifteenth of the square basin's width. Right: northward speed across Munk's boundary layer, against distance from the coast, divided by its scale $T/(\delta_{\mathrm{M}} H)$](../../../figures/oceanography/circulation/western-intensification.svg)

## Munk's model

The Gulf Stream does not reach the bottom over much of its path, so drag on the sea floor is a doubtful brake. In 1950 Walter Munk used sideways friction instead: eddies exchange momentum horizontally, like a very large viscosity $A$ in $\mathrm{m^2/s}$. The friction term becomes $-A\nabla^4\psi$, and in the coastal strip

$$
\beta\frac{\partial\phi}{\partial x}=A\frac{\partial^4\phi}{\partial x^4}.
$$

Try $\phi=e^{kx}$: $k^3=\beta/A$, or $k\delta_\text{M}=1$ and $k\delta_\text{M}=-\tfrac12\pm\tfrac{\sqrt3}{2}\mathrm{i}$, with

$$
\delta_\text{M}=\left(\frac A\beta\right)^{1/3}.
$$

Two solutions decay eastwards. They are just enough to satisfy both conditions at the western wall, no flow through it ($\psi=0$) and no slip along it ($\partial\psi/\partial x=0$). Only one decays westwards, which is enough to bring the weak interior flow to rest at the eastern wall and no more. Let $T=\psi_\text{S}(0)>0$ be the volume that the interior carries south. In the strip $\psi_\text{S}$ is practically constant and equal to $T$. With $s=x/\delta_\text{M}$, the two conditions at the wall give

$$
\psi=T\left[1-e^{-s/2}\left(\cos\tfrac{\sqrt3}{2}s+\tfrac{1}{\sqrt3}\sin\tfrac{\sqrt3}{2}s\right)\right].
$$

Differentiate, and divide the transport by a depth $H$ to obtain the mean northward speed over that depth:

$$
v=\frac1H\frac{\partial\psi}{\partial x}=\frac{T}{\delta_\text{M}H}\,\frac{2}{\sqrt3}\,e^{-s/2}\sin\tfrac{\sqrt3}{2}s .
$$

It is zero at the coast, has a maximum of $0.55\,T/(\delta_\text{M}H)$ at $s=1.21$, and vanishes again at $s=2\pi/\sqrt3=3.63$, beyond which there is a weak countercurrent. As $s\to\infty$, $\psi\to T$: the strip returns exactly what the interior carried away.

## Worked example: the Gulf Stream

Take a width of $100\unit{km}$, a depth $H=1000\unit{m}$ and the transport observed through the Florida Straits, $T=30\unit{Sv}=30\times10^6\unit{m^3/s}$. The section has an area of $10^8\unit{m^2}$, so the mean speed is $0.30\unit{m/s}$. The Sverdrup drift in the interior, from the page on that balance, is about $4.6\unit{mm/s}$ over the same depth: the boundary current is some $65$ times faster.

**Munk's friction.** Identify the width with the first zero, $3.63\,\delta_\text{M}=100\unit{km}$. Then $\delta_\text{M}=27.6\unit{km}$, and with $\beta=1.98\times10^{-11}\unit{m^{-1}s^{-1}}$ at $30^\circ$

$$
A=\beta\delta_\text{M}^3=4.2\times10^{2}\unit{m^2/s}.
$$

The molecular viscosity of water is about $10^{-6}\unit{m^2/s}$, hundreds of millions of times smaller. Only turbulent eddies can exchange momentum at such a rate. The greatest depth-averaged speed is $0.55\times30\times10^6/(2.76\times10^4\times1000)=0.59\unit{m/s}$.

**Stommel's friction.** For $\delta_\text{S}=50\unit{km}$ we need $r=\beta\delta_\text{S}=9.9\times10^{-7}\unit{s^{-1}}$: drag that would slow a current by a factor $e$ in about $12$ days.

**Check.** The observed maximum, about $2.5\unit{m/s}$, is four times Munk's value. This is expected in part, since the real current is concentrated near the surface and $0.59\unit{m/s}$ is an average over $1000\unit{m}$. But $A$ was adjusted to give the width, so the width is not a prediction.

## What the linear models leave out

**Inertia.** Both models neglect the acceleration of the water along its path. Compare the change of relative vorticity following the flow, of order $U^2/L^2$, with the planetary term $\beta U$. For $U=1\unit{m/s}$ and $L=50\unit{km}$ they are $4\times10^{-10}$ and $2\times10^{-11}\unit{s^{-2}}$. Inertia is far from negligible. In inertial theories the water trades planetary for relative vorticity: as it moves north and $f$ grows, its relative vorticity becomes more negative, and friction acts mainly farther downstream.

**Growth and separation.** The Gulf Stream leaves the coast near $36^\circ$ north, flows into the open ocean, meanders and sheds [rings](mesoscale-eddies.md). Its transport grows to about $150\unit{Sv}$ south of Newfoundland, far above the Sverdrup value. Much of the increase is water that recirculates beside the stream, partly driven by its own eddies. Where the current separates is still difficult to reproduce in [ocean circulation models](../observing-and-climate/ocean-circulation-models.md) with a coarse grid.

**Overturning.** Part of the northward flow is the upper branch of the Atlantic *overturning circulation*, so the wind explains only part of the Gulf Stream.

**Which way?** Low-latitude western boundary currents, such as the Mindanao Current, flow towards the equator. The rule fixes the side of the strong current, not its direction.

## Observing them, and common mistakes

The stream lies along a steep slope of the sea surface, about a metre in $100\unit{km}$, as calculated in [physical oceanography](../../geophysics/atmosphere-and-ocean/physical-oceanography.md). [Satellite altimetry](../observing-and-climate/satellite-altimetry.md) follows this slope, thermal images show the warm water, and ships, moored instruments and floats give the deep structure. Across the current the balance is still [geostrophic](geostrophic-currents.md); friction and inertia matter along it.

- **Blaming the Coriolis force alone.** It is the *change* of $f$ with latitude that breaks the symmetry. Constant $f$ gives a symmetrical gyre.
- **Saying that the Earth's rotation throws the water against the western coast.** The westward shift follows from the vorticity balance; it would be the same if the wheel turned the other way, as in subpolar gyres.
- **Comparing it with a river.** The rivers entering the Atlantic together carry about $0.6\unit{Sv}$, fifty times less than the Florida Straits.
- **Taking friction for the cause of the transport.** The interior fixes the volume in these models. Friction fixes only the width.
