---
id: oceanography/circulation/ekman-transport
title: "Ekman transport"
summary: "The Ekman spiral in the ocean, net transport at right angles to the wind, Ekman pumping and suction."
prerequisites: [geophysics/atmosphere-and-ocean/physical-oceanography, fluid-dynamics/geophysical-and-astrophysical-fluid-dynamics/rotating-flows]
tags: [ekman-layer, wind-stress, ekman-pumping, upwelling, coriolis]
aliases: [trasporto di Ekman, spirale di Ekman, pompaggio di Ekman]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Ekman transport"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Ekman_transport"
    license: "CC-BY-SA-4.0"
    note: "Assumptions, spiral solution, transport at 90 degrees for any stress profile, layer 10-100 m, ice drift 20-40 degrees (Nansen), observed surface angle 5-20 degrees, pumping between 20 and 50 N."
---

In the 1890s Fridtjof Nansen let his ship freeze into the Arctic ice and drift with it. He noticed that the ice did not move where the wind pushed it, but $20^\circ$ to $40^\circ$ to the right. He suspected the rotation of the Earth, and Vagn Walfrid Ekman turned the suspicion into a theory, presented in 1902.

The idea is a chain of layers. The wind drags the top sheet of water, which is turned aside by the Coriolis force. That sheet drags the one below, which is turned a little further, and so on, each layer slower than the one above. The currents form a spiral staircase. When all the steps are added up, something remarkable remains: the water as a whole moves exactly at right angles to the wind, whatever the details of the friction. And where this sideways transport piles water up or pulls it apart, water must sink or rise.

## The transport does not depend on the friction

Take $x$ east, $y$ north, $z$ up with $z=0$ at the surface, velocities $u$, $v$, and the Coriolis parameter $f=2\Omega\sin\lambda$ at latitude $\lambda$. The horizontal stress passed down through the water by turbulence has components $\tau_x(z)$, $\tau_y(z)$, in $\mathrm{N/m^2}$. At $z=0$ it equals the wind stress. Assume that

- the motion is steady, or slow compared with $1/|f|$, and slow enough for the [Rossby number](../../fluid-dynamics/geophysical-and-astrophysical-fluid-dynamics/rotating-flows.md) to be small;
- we look only at the current driven by friction. A current due to a horizontal pressure gradient is geostrophic and can be added afterwards, because the equations are linear;
- the stress vanishes at the base of the layer, $z=-h$, well above the sea floor;
- the density $\rho$ is constant.

The Coriolis force then balances the difference of stress between the top and the bottom of each sheet:

$$
-\rho f v = \frac{\partial\tau_x}{\partial z},\qquad \rho f u = \frac{\partial\tau_y}{\partial z}.
$$

Integrate from $-h$ to $0$ and write $M_x=\int u\,\dd z$ and $M_y=\int v\,\dd z$ for the volume transports per unit width, in $\mathrm{m^2/s}$. As the stress is zero at the base, only the wind stress $\tau_x$, $\tau_y$ at the surface remains:

$$
M_x = \frac{\tau_y}{\rho f},\qquad M_y = -\frac{\tau_x}{\rho f}.
$$

The product $\tau_xM_x+\tau_yM_y$ is zero, so the transport is perpendicular to the wind: to the right where $f>0$, to the left in the southern hemisphere. It is a balance of forces on the whole layer. The only horizontal force from outside is the wind stress, and the Coriolis force, which must cancel it, is perpendicular to the motion.

## The spiral

To find the current at each depth we need a law for the stress. Ekman took a constant **eddy viscosity** $A$, in $\mathrm{m^2/s}$, which describes mixing by turbulence as if it were a very strong viscosity: $\tau_x=\rho A\,\partial u/\partial z$ and likewise for $\tau_y$. Join the two components in a complex number $W=u+\mathrm{i}v$, whose argument is the direction measured anticlockwise from east. The two equations become one:

$$
A\,\frac{\dd^2W}{\dd z^2} = \mathrm{i}fW .
$$

Try $W\propto e^{mz}$. Then $m^2=\mathrm{i}f/A$. Since $(1+\mathrm{i})^2=2\mathrm{i}$, for $f>0$ the roots are $m=\pm(1+\mathrm{i})/d$ with

$$
d=\sqrt{\frac{2A}{f}} .
$$

Only the root with the plus sign fades with depth. The condition $\rho A\,\dd W/\dd z=\tau$ at $z=0$, with $\tau=\tau_x+\mathrm{i}\tau_y$, and $A=fd^2/2$ fix the amplitude:

$$
W(z) = \frac{\tau d}{\rho A(1+\mathrm{i})}\,e^{(1+\mathrm{i})z/d}
= \frac{\sqrt2\,\tau}{\rho fd}\;e^{z/d}\;e^{\mathrm{i}(z/d-\pi/4)} .
$$

Read it from left to right. The surface speed is $\sqrt2|\tau|/(\rho fd)=|\tau|/(\rho\sqrt{fA})$. The speed decays over the length $d$. The direction is $45^\circ$ to the right of the wind at the surface and turns further right by one radian every $d$. At the **Ekman depth** $D=\pi d$ the current is opposite to the surface current and has $e^{-\pi}=4\%$ of its speed.

**Check with the transport.** Integrating, $\int_{-\infty}^0W\,\dd z = W(0)\,d/(1+\mathrm{i})$. Since $W(0)=\tau(1-\mathrm{i})/(\rho fd)$ and $(1-\mathrm{i})/(1+\mathrm{i})=-\mathrm{i}$, the result is $-\mathrm{i}\tau/(\rho f)$: a turn of $90^\circ$ to the right, with no trace of $A$.

![Left: current vectors at steps of 5 metres for the worked example, an eastward wind stress of 0.1 newtons per square metre at 45 degrees north; the tips trace the Ekman spiral, and the total transport (red, not to scale) points south. Right: vertical velocity at the base of the Ekman layer for the idealised wind described in the text, easterly at 15 degrees and westerly at 45 degrees north](../../../figures/oceanography/circulation/ekman-spiral-and-pumping.svg)

**What is observed.** The clean spiral is a model result. In the sea the surface current is usually found only $5^\circ$ to $20^\circ$ from the wind, and the layer is thinner than the theory suggests. The eddy viscosity is not constant, the density layering limits the mixing, waves add a drift of their own, and other currents mask the signal. The perpendicular transport is much more robust, because its derivation needs no law of friction.

## Pumping and suction

Suppose the wind stress varies from place to place. Water is incompressible, so what enters the layer sideways must leave through its base. Integrate $\partial u/\partial x+\partial v/\partial y+\partial w/\partial z=0$ from $-h$ to $0$, neglecting vertical motion at the surface. The vertical velocity $w_\text{E}$ at the base is

$$
w_\text{E} = \frac{\partial M_x}{\partial x}+\frac{\partial M_y}{\partial y}
= \frac{\partial}{\partial x}\left(\frac{\tau_y}{\rho f}\right)-\frac{\partial}{\partial y}\left(\frac{\tau_x}{\rho f}\right).
$$

If $f$ hardly changes over the region, this is the vertical component of the curl of the wind stress divided by $\rho f$. A convergent transport gives $w_\text{E}<0$, called **Ekman pumping**; a divergent one gives $w_\text{E}>0$, **Ekman suction**.

- **Subtropics.** With easterly trade winds on the equator side and westerlies on the poleward side, the transport converges from both. Water is pumped down, roughly between $20^\circ$ and $50^\circ$ north. The surface stands higher there, the warm layer is thicker, and the surface water is poor in nutrients.
- **Subpolar regions.** Poleward of roughly the latitude where the westerlies are strongest the sign is reversed. Deep, nutrient-rich water is drawn up.
- **Equator.** The trade winds blow westwards on both sides, but $f$ changes sign, so the transport is northward in the north and southward in the south. The surface water parts and cooler water rises.
- **Coasts.** A coast blocks the transport altogether, so a wind *along* the shore raises or sinks water within a narrow band. This is treated in [upwelling](upwelling.md).

## Worked example

**Spiral.** A west wind exerts $\tau_x=0.10\unit{N/m^2}$ at $45^\circ$ north, where $f=1.03\times10^{-4}\unit{s^{-1}}$; $\rho=1025\unit{kg/m^3}$. We choose $A=0.02\unit{m^2/s}$ for the example. Then

$$
M_y=-\frac{0.10}{1025\times1.03\times10^{-4}}\unit{m^2/s}=-0.95\unit{m^2/s},
$$

southwards. The spiral has $d=\sqrt{0.04/(1.03\times10^{-4})}\unit{m}=20\unit{m}$, $D=62\unit{m}$, and a surface speed of $0.10/(1025\sqrt{1.03\times10^{-4}\times0.02})=0.068\unit{m/s}$. The depth lies within the $10$ to $100\unit{m}$ usually quoted. Spread evenly over $D$, the transport is a drift of only $1.5\unit{cm/s}$.

**Pumping.** Let the stress go smoothly from $-0.10\unit{N/m^2}$ at $15^\circ$ to $+0.10\unit{N/m^2}$ at $45^\circ$ north, as half a cosine over the distance $L=3.34\times10^6\unit{m}$. At $30^\circ$ the stress is zero and its gradient is $\pi\times0.10/L=9.4\times10^{-8}\unit{N/m^3}$. With $f=7.29\times10^{-5}\unit{s^{-1}}$,

$$
w_\text{E}=-\frac{9.4\times10^{-8}}{1025\times7.29\times10^{-5}}\unit{m/s}=-1.3\times10^{-6}\unit{m/s},
$$

about $-40\unit{m}$ per year. **Check by mass balance:** at $15^\circ$ the transport is $2.58\unit{m^2/s}$ northwards and at $45^\circ$ it is $0.95\unit{m^2/s}$ southwards. The converging $3.53\unit{m^2/s}$, spread over $L$, gives a mean of $-1.06\times10^{-6}\unit{m/s}$, or $-33\unit{m}$ per year. This agrees with the average of the curve in the figure.

## Common mistakes and where it leads

- **Mixing up surface current and transport.** One is at an angle of up to $45^\circ$, the other at $90^\circ$.
- **Taking $w_\text{E}$ for negligible.** A tenth of a metre per day is invisible to instruments that measure currents, yet over an ocean basin it moves tens of millions of cubic metres per second.
- **Using the formulas at the equator**, where $f\to0$ and the steady balance fails, or for winds that change faster than about $1/|f|$.
- **Forgetting the variation of $f$.** At $15^\circ$ in the example the curl of the stress is zero, yet $w_\text{E}=-48\unit{m}$ per year, because $M_y$ depends on $f$.

The pumping raises a hill of water, and [geostrophic currents](geostrophic-currents.md) flow around it. Squeezing the water columns beneath also pushes them towards the equator: this is the [Sverdrup balance](sverdrup-balance.md), the next step from the wind to the [ocean gyres](ocean-gyres.md). In practice winds measured by satellite give the Ekman part of the surface current, and altimetry the geostrophic part. Both build on the outline given in [physical oceanography](../../geophysics/atmosphere-and-ocean/physical-oceanography.md).
