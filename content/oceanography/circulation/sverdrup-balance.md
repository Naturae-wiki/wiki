---
id: oceanography/circulation/sverdrup-balance
title: "Sverdrup balance"
summary: "How wind-stress curl drives meridional transport in the ocean interior through the beta effect."
prerequisites: [oceanography/circulation/ekman-transport, oceanography/circulation/geostrophic-currents]
tags: [wind-driven-circulation, beta-effect, wind-stress-curl, vorticity, ocean-gyres]
aliases: [bilancio di Sverdrup, trasporto di Sverdrup, relazione di Sverdrup]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Sverdrup balance"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Sverdrup_balance"
    license: "CC-BY-SA-4.0"
    note: "Assumptions, curl derivation, streamfunction from the eastern boundary, 1947 paper and countercurrent, comparison with Argo currents, limits at western boundaries and in the Southern Ocean."
  - title: "Gulf Stream"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Gulf_Stream"
    license: "CC-BY-SA-4.0"
    note: "30 Sv through the Florida Straits, 150 Sv after passing south of Newfoundland; Sverdrup transport equatorward in the subtropical Atlantic."
---

Over most of the subtropical North Atlantic and North Pacific the water drifts slowly southwards. No wind pushes it that way: the winds there blow mainly from east or west. The cause is subtler. The winds twist the ocean, and on a rotating sphere a twisted column of water escapes by changing its latitude.

In short: a column of water at rest on the Earth spins with the ground beneath it, faster near the poles than near the equator. If the wind tries to slow its spin, the column can avoid turning relative to the ground by moving to where the ground itself spins more slowly, that is, towards the equator. The balance found by Harald Sverdrup in 1947 states how much water must move for a given twist. It connects two things that can be mapped separately: the wind, and the transport of the ocean from top to bottom.

## Assumptions

Axes point east ($x$), north ($y$) and up ($z$), with velocities $u$, $v$, $w$. The Coriolis parameter is $f=2\Omega\sin\lambda$ at latitude $\lambda$. Its rate of change northwards is

$$
\beta=\frac{\dd f}{\dd y}=\frac{2\Omega\cos\lambda}{R},
$$

with $R=6.37\times10^6\unit{m}$ the Earth's radius. At $30^\circ$ $\beta=1.98\times10^{-11}\unit{m^{-1}s^{-1}}$. We assume

1. a steady state, meaning an average over years;
2. small velocities over large distances, so that the acceleration of the water along its path is negligible beside the Coriolis term;
3. no friction except the wind stress $(\tau_x,\tau_y)$ at the surface;
4. a flat bottom, or a deep layer at rest, so that no force and no vertical flow act at the lower limit;
5. density replaced by a constant $\rho$ except in the weight.

## Derivation

Integrate the horizontal equations of motion over the whole depth. Let $V_x=\int u\,\dd z$ and $V_y=\int v\,\dd z$ be the transports per unit width, in $\mathrm{m^2/s}$, and $P=\int p\,\dd z$ the integrated pressure. They contain both the geostrophic and the [Ekman](ekman-transport.md) part:

$$
-fV_y=-\frac1\rho\frac{\partial P}{\partial x}+\frac{\tau_x}{\rho},\qquad
fV_x=-\frac1\rho\frac{\partial P}{\partial y}+\frac{\tau_y}{\rho}.
$$

Integrated conservation of volume, with no flow through the top or the bottom, is $\partial V_x/\partial x+\partial V_y/\partial y=0$.

The pressure is hard to measure, so we eliminate it. Differentiate the second equation with respect to $x$, the first with respect to $y$, and subtract. The pressure terms cancel. On the left, remember that $f$ depends on $y$:

$$
f\left(\frac{\partial V_x}{\partial x}+\frac{\partial V_y}{\partial y}\right)+\beta V_y
=\frac1\rho\left(\frac{\partial\tau_y}{\partial x}-\frac{\partial\tau_x}{\partial y}\right).
$$

The bracket on the left is zero. What remains is the **Sverdrup balance**:

$$
\beta V_y=\frac1\rho\,\mathrm{curl}_z\,\vec\tau,\qquad
\mathrm{curl}_z\,\vec\tau=\frac{\partial\tau_y}{\partial x}-\frac{\partial\tau_x}{\partial y}.
$$

The Coriolis parameter itself has dropped out; its gradient has not. The relation therefore has no singularity at the equator, unlike the geostrophic and Ekman formulas taken separately. Nothing about how the current is distributed in depth is needed, and nothing is learned about it.

## The same result by squeezing columns

The mechanism is clearer below the wind-stirred layer. There the flow is [geostrophic](geostrophic-currents.md), with $fu_\text{g}=-\partial_yp/\rho$ and $fv_\text{g}=\partial_xp/\rho$. Cross-differentiate and use $\partial_xu_\text{g}+\partial_yv_\text{g}=-\partial_zw$:

$$
\beta v_\text{g}=f\,\frac{\partial w}{\partial z}.
$$

A column that is squashed ($\partial w/\partial z<0$) moves towards the equator; a stretched one moves towards the pole. This is conservation of [vorticity](../../fluid-dynamics/ideal-fluids/vorticity.md) for a slow column: squashed, it widens and must spin more slowly, and it does so by going where $f$ is smaller. Integrate from the resting depth, where $w=0$, to the base of the Ekman layer, where $w=w_\text{E}$:

$$
\beta V_\text{g}=fw_\text{E}.
$$

Now add the Ekman transport $-\tau_x/(\rho f)$. Writing out $w_\text{E}$ with $f$ inside the derivative,

$$
\frac f\beta\left[\frac{\mathrm{curl}_z\vec\tau}{\rho f}+\frac{\beta\tau_x}{\rho f^2}\right]-\frac{\tau_x}{\rho f}=\frac{\mathrm{curl}_z\vec\tau}{\rho\beta}.
$$

The two derivations agree. The Sverdrup transport is the *sum* of the two parts, not the geostrophic one alone.

## From the transport to a map of the gyre

As the transport has no divergence, it can be drawn with a streamfunction $\psi$, in $\mathrm{m^3/s}$, such that $V_y=\partial\psi/\partial x$ and $V_x=-\partial\psi/\partial y$. The difference of $\psi$ between two points is the volume flowing between them. No water crosses the eastern coast $x=x_\text{e}$, so we set $\psi=0$ there and integrate westwards:

$$
\psi(x,y)=-\frac{1}{\rho\beta}\int_x^{x_\text{e}}\mathrm{curl}_z\vec\tau\;\dd x'.
$$

Why start in the east? A first-order equation accepts one condition only, so $\psi$ cannot be made zero on the western coast as well. In the real ocean the mismatch is removed by a narrow current along the *western* side, where friction or inertia, neglected here, become important. The Sverdrup balance fixes how much water that current must return, not its width or speed. The reason for the choice of side is given in [western boundary currents](western-boundary-currents.md).

![Left: idealised west-east wind stress, from easterly trade winds at 15 degrees to westerlies at 45 degrees north. Right: the streamfunction calculated from it in a basin 6000 km wide, in sverdrups. Water flows along the contours, with arrows showing the direction. The contours reach the western edge, where the balance fails and a boundary current must close them](../../../figures/oceanography/circulation/sverdrup-gyre.svg)

## Worked example: a subtropical gyre

Take the idealised wind used for Ekman transport: $\tau_x$ rises as half a cosine from $-0.10\unit{N/m^2}$ at $15^\circ$ to $+0.10\unit{N/m^2}$ at $45^\circ$ north, over $3.34\times10^6\unit{m}$. At $30^\circ$ $\mathrm{curl}_z\vec\tau=-\partial\tau_x/\partial y=-9.4\times10^{-8}\unit{N/m^3}$, so

$$
V_y=-\frac{9.4\times10^{-8}}{1025\times1.98\times10^{-11}}\unit{m^2/s}=-4.6\unit{m^2/s}.
$$

Over a basin $6000\unit{km}$ wide the southward transport is $4.6\times6\times10^6\unit{m^3/s}=28\times10^6\unit{m^3/s}$, or $28$ sverdrups ($1\unit{Sv}=10^6\unit{m^3/s}$).

**Checks.**

- *Column argument.* The Ekman pumping at $30^\circ$ is $-1.26\times10^{-6}\unit{m/s}$, and $fw_\text{E}/\beta=7.29\times10^{-5}\times(-1.26\times10^{-6})/(1.98\times10^{-11})=-4.6\unit{m^2/s}$. The two are equal because $\tau_x=0$ at that latitude.
- *Speed.* Spread over a depth of $1000\unit{m}$, the drift is $4.6\unit{mm/s}$, some $145\unit{km}$ per year. It is far too slow to be seen as a current by eye, but the ocean is wide.
- *Observation.* The Gulf Stream carries about $30\unit{Sv}$ through the Florida Straits. The agreement in order of magnitude is encouraging, but not a proof, since the wind here is invented and part of that flow belongs to the overturning circulation. Farther along its path, south of Newfoundland, the transport reaches about $150\unit{Sv}$, well beyond what this estimate accounts for.

## How well it works, and common mistakes

Sverdrup's aim was to explain the equatorial countercurrent, which flows *eastwards* a few degrees north of the equator, against the trade winds. The easterly winds have a minimum there, between the trade-wind belts of the two hemispheres. The curl is positive on the northern side of the minimum and negative on the southern side, and the balance does give an eastward flow between two westward ones. Modern winds measured by satellite, averaged over 1991-2000, reproduce the pattern and the size of the currents of the tropical and subtropical North Pacific obtained from drifting floats, though more smoothly.

It is a poor guide in other regions. In the Southern Ocean no eastern coast exists at the latitudes of Drake Passage from which to integrate. Near western boundaries, and where these currents leave the coast, friction, inertia and eddies matter. Where a current reaches a sloping bottom, assumption 4 fails.

- **Thinking that the strength of the wind is enough.** A uniform wind, however strong, has no curl and gives no Sverdrup transport.
- **Expecting the flow to follow the wind.** In the example the southward drift is strongest near $30^\circ$, where the wind vanishes.
- **Applying it from day to day.** It describes a mean state; the deep ocean adjusts to changes of wind over years.
- **Getting the sign wrong.** Negative curl means equatorward flow in the northern hemisphere. In the southern hemisphere $\beta$ is still positive, and a subtropical gyre has positive curl and northward flow.

The next steps are the closed [ocean gyres](ocean-gyres.md) and the boundary currents that complete them.
