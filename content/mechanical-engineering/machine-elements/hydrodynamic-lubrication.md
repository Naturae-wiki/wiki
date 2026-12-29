---
id: mechanical-engineering/machine-elements/hydrodynamic-lubrication
title: "Hydrodynamic lubrication"
summary: "How a moving oil film carries load: the Reynolds equation, journal bearings and the Stribeck curve."
prerequisites: [fluid-dynamics/viscous-fluids/navier-stokes-equations, fluid-dynamics/viscous-fluids/poiseuille-and-couette-flow]
tags: [lubrication, bearings, viscosity, reynolds-equation, tribology]
aliases: ["lubrificazione idrodinamica", "equazione di Reynolds della lubrificazione", "curva di Stribeck"]
references:
  - title: "Fluid bearing"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Fluid_bearing"
    license: "CC-BY-SA-4.0"
    note: "Checked in words: wedge drawn in by rotation, need for converging films of micrometre size, effect of load and speed on film thickness, high friction at start and stop, half-frequency whirl."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A heavy shaft can turn for years in a plain metal sleeve without touching it. No pump needs to lift it. The shaft lifts itself: its surface drags oil along, the oil is pulled into a gap that becomes narrower, and there it has too little room. Pressure builds up and pushes the surfaces apart. This is **hydrodynamic lubrication**. It needs three things: a viscous fluid, motion, and a film that converges in the direction of motion. The film is only some micrometres to some tens of micrometres thick, yet it can carry pressures of many atmospheres. The page derives the equation of such films, applies it to a flat pad and to a shaft in a sleeve, and shows what happens when the speed is too low.

## The Reynolds equation

Let the lower surface, $y = 0$, slide along $x$ with speed $U$ (in $\mathrm{m/s}$). The upper surface, $y = h(x)$, is at rest. The fluid has constant density and constant viscosity $\eta$ (in $\mathrm{Pa\,s}$), and the film is very wide along $z$. Because $h$ is thousands of times smaller than the length $L$ of the film, the [Navier-Stokes equations](../../fluid-dynamics/viscous-fluids/navier-stokes-equations.md) simplify:

- the slopes are small, so the velocity is almost along $x$, and velocity changes much faster across the film than along it;
- the pressure $p$ is practically constant across the film;
- inertia is negligible when $(\rho Uh/\eta)(h/L) \ll 1$.

What remains is $\eta\,\partial^2v/\partial y^2 = \dd p/\dd x$, the equation of [Poiseuille and Couette flow](../../fluid-dynamics/viscous-fluids/poiseuille-and-couette-flow.md). With $v(0) = U$ and $v(h) = 0$,

$$
v = U\left(1 - \frac yh\right) - \frac{1}{2\eta}\frac{\dd p}{\dd x}\,y\,(h - y) .
$$

Integrating over the thickness gives the flow per unit width, in $\mathrm{m^2/s}$:

$$
q = \int_0^h v\,\dd y = \frac{Uh}{2} - \frac{h^3}{12\eta}\frac{\dd p}{\dd x} .
$$

The oil cannot accumulate, so in steady flow $\dd q/\dd x = 0$. This is the one-dimensional **Reynolds equation**:

$$
\frac{\dd}{\dd x}\left(h^3\frac{\dd p}{\dd x}\right) = 6\eta U\frac{\dd h}{\dd x} .
$$

If oil can also escape sideways, the term $\partial(h^3\,\partial p/\partial z)/\partial z$ is added on the left. The right-hand side is the source of pressure. If the gap is constant it vanishes, and with equal pressure at both ends $p$ is zero everywhere: parallel surfaces carry no load in this model.

Integrate once, and call $h^*$ the thickness where the pressure is greatest, so that $q = Uh^*/2$:

$$
\frac{\dd p}{\dd x} = 6\eta U\,\frac{h - h^*}{h^3} .
$$

Pressure rises where the film is thicker than $h^*$ and falls where it is thinner. The velocity profiles in the figure show how the flow stays the same. In the wide part the pressure holds the oil back, and in the narrow part it pushes the oil out.

![A plane pad above a moving surface, for the worked example: U = 5 m/s, oil of 0.030 Pa s, film from 66 to 30 micrometres (heights greatly stretched). Top: gauge pressure along the film. Bottom: film shape and velocity profiles, hollow before the pressure maximum, straight at it, and full after it.](../../../figures/mechanical-engineering/machine-elements/slider-bearing-pressure.svg)

## The plane pad

Let $h$ fall linearly from $h_1$ at the inlet to $h_2$ at the outlet, over a length $L$, and let $m = h_1/h_2$. Pressures are measured from the surroundings, so $p = 0$ at both ends. Use $h$ as the variable, with $\dd x = -L\,\dd h/(h_1 - h_2)$:

$$
p = -\frac{6\eta UL}{h_1 - h_2}\int_{h_1}^{h}\left(\frac1{h'^2} - \frac{h^*}{h'^3}\right)\dd h' .
$$

The condition $p(h_2) = 0$ fixes $h^* = 2h_1h_2/(h_1 + h_2)$, and the result can be written

$$
p = \frac{6\eta UL}{h_1^2 - h_2^2}\,\frac{(h_1 - h)(h - h_2)}{h^2} .
$$

It is zero at both ends and positive between them. Integrating along the pad gives the load $W'$ per unit width, in $\mathrm{N/m}$:

$$
W' = \frac{\eta UL^2}{h_2^2}\,\kappa(m), \qquad
\kappa(m) = \frac{6}{(m - 1)^2}\left[\ln m - \frac{2(m - 1)}{m + 1}\right] .
$$

The factor $\kappa$ goes to zero for $m = 1$ and has a flat maximum, $0.160$, near $m = 2.2$. More important is the factor $1/h_2^2$: if the load quadruples at the same $m$, the film becomes half as thick. The film acts as a spring that stiffens as it is compressed, and this makes it stable against changes of load.

**Example.** Take $\eta = 0.030\unit{Pa\,s}$, $U = 5.0\unit{m/s}$, $L = 50\unit{mm}$, $h_2 = 30\unit{\mu m}$ and $m = 2.2$. Then

$$
W' = \frac{0.030\cdot5.0\cdot0.050^2}{(30\times10^{-6})^2}\cdot0.160 = 6.7\times10^4\unit{N/m} .
$$

The mean pressure is $1.34\unit{MPa}$, and the maximum is $2.13\unit{MPa}$, where $h^* = 41\unit{\mu m}$. Integrating the shear stress on the moving surface gives a drag of $188\unit{N/m}$. The friction coefficient is $188/66\,800 = 0.0028$, far below typical values for dry metals.

## The journal bearing

A shaft of radius $R$ (the journal) turns with angular speed $\omega$ in a sleeve whose radius is larger by the **clearance** $c$, typically about a thousandth of $R$. Under load its centre moves off by $e = \varepsilon c$, where $\varepsilon$, between 0 and 1, is the **eccentricity ratio**. Measuring the angle $\theta$ from the widest gap in the direction of rotation,

$$
h = c\,(1 + \varepsilon\cos\theta), \qquad h_\text{min} = c\,(1 - \varepsilon) .
$$

The gap converges for $0 < \theta < \pi$, and there pressure builds up. In the diverging half the oil film usually breaks up, and we set $p = 0$ there. For a short sleeve, of length $L$ up to about half the diameter, most oil that escapes leaves sideways. Keeping only the $z$ term of the Reynolds equation, with $U = \omega R$, $\dd x = R\,\dd\theta$ and $p = 0$ at $z = \pm L/2$, two integrations over $z$ give

$$
p = \frac{3\eta U}{Rc^2}\,\frac{\varepsilon\sin\theta}{(1 + \varepsilon\cos\theta)^3}\left(\frac{L^2}{4} - z^2\right) .
$$

Adding the components of this pressure over the converging half gives the load $W$ (in $\mathrm{N}$) and the angle $\varphi$ between the load and the line of centres:

$$
W = \frac{\eta UL^3}{4c^2}\,\frac{\varepsilon\sqrt{16\varepsilon^2 + \pi^2(1 - \varepsilon^2)}}{(1 - \varepsilon^2)^2}, \qquad
\tan\varphi = \frac{\pi\sqrt{1 - \varepsilon^2}}{4\varepsilon} .
$$

The shaft does not sink straight down. It moves sideways too, so the thinnest film is beyond the lowest point in the sense of rotation.

![Left: section of a journal bearing with the clearance greatly enlarged. The shaft turns anticlockwise, the load W points down and the eccentricity ratio is 0.61, as in the example. The pressure (outer curve) acts in the converging gap, before the point of least film thickness. Right: sketch of the Stribeck curve with its three regimes.](../../../figures/mechanical-engineering/machine-elements/journal-bearing-and-stribeck.svg)

**Example.** Let $R = 25\unit{mm}$, $L = 25\unit{mm}$, $c = 50\unit{\mu m}$ and $\eta = 0.030\unit{Pa\,s}$, at $50$ revolutions per second, so $U = 7.85\unit{m/s}$. Solving for $\varepsilon$ numerically:

| $W$ | $\varepsilon$ | $h_\text{min}$ | $\varphi$ |
|---|---|---|---|
| $1.0\unit{kN}$ | $0.48$ | $26\unit{\mu m}$ | $55^\circ$ |
| $2.0\unit{kN}$ | $0.61$ | $19\unit{\mu m}$ | $45^\circ$ |
| $4.0\unit{kN}$ | $0.72$ | $14\unit{\mu m}$ | $37^\circ$ |

Oil warmed until its viscosity halves has the same effect as doubling the load. For a centred shaft the friction force is $\eta(U/c)\,2\pi RL = 18.5\unit{N}$, which dissipates $145\unit{W}$. At $W = 2.0\unit{kN}$ the eccentricity raises this estimate by $1/\sqrt{1 - \varepsilon^2} = 1.26$, to $184\unit{W}$. This heat warms the oil, so real design repeats the calculation until viscosity and temperature agree.

## The Stribeck curve

Divide the centred friction force by $W = 2RLP$, where $P$ is the load per projected area, and use $U = 2\pi NR$ with $N$ in revolutions per second. The friction coefficient is

$$
f = 2\pi^2\,\frac{\eta N}{P}\,\frac Rc .
$$

So in the full-film regime friction *rises* with the dimensionless group $\eta N/P$. In the example it is $9.4\times10^{-7}$ and $f = 0.009$. Measured friction plotted against this group is the **Stribeck curve**. Moving left along it, the film thins until the highest roughness peaks touch: this is **mixed** lubrication, and friction rises sharply. Further left, in **boundary** lubrication, the load rests on solid contacts protected only by thin layers of additives.

The minimum lies near the point where contact begins. Designers stay to its right, for a reason of stability. There a small rise in temperature lowers $\eta$, hence friction and heating, and the disturbance corrects itself. To its left, thinner oil means more friction and more heat.

## Checks, mistakes and limits

- **Dimensions.** $\eta UL^2/h_2^2$ is in $\mathrm{Pa\,s\cdot(m/s)} = \mathrm{N/m}$, a force per unit width.
- **Centred shaft.** For $\varepsilon \to 0$, $W \to 0$: a perfectly centred shaft carries no load.
- **"The oil pump carries the load."** In these bearings the pump only supplies oil. Bearings lifted by pump pressure exist and are called hydrostatic.
- **"Thicker oil is always better."** It gives a thicker film but more heating.
- **Forgetting starts and stops.** At zero speed there is no film. Much of the wear occurs then, unless oil is supplied under pressure.
- **Using the short-bearing formula for a long sleeve.** It ignores the resistance to flow around the shaft and overestimates the load.
- **Ignoring dynamics.** A lightly loaded shaft can circle in its film at about half its rotation speed, an instability called whirl.

In [rolling bearings](rolling-bearings.md) and [gear teeth](gears-and-gear-trains.md) the pressure is so high that the metal deforms and the oil becomes much more viscous, which extends this theory to *elastohydrodynamic* lubrication. The clearance $c$, here measured on the radius, is set by [tolerances and fits](tolerances-and-fits.md), where $c$ is the difference of the diameters, and film stiffness affects the critical speeds treated in [shaft design](shaft-design.md).
