---
id: aerospace-engineering/spaceflight/orbital-perturbations
title: "Orbital perturbations"
summary: "How the flattened Earth, air drag, the Moon and sunlight change an orbit, and orbits designed to use it."
prerequisites: [aerospace-engineering/spaceflight/orbital-elements]
tags: [orbital-mechanics, perturbations, sun-synchronous, atmospheric-drag, spaceflight]
aliases: [perturbazioni orbitali, orbita eliosincrona, precessione dei nodi]
references:
  - title: Nodal precession
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Nodal_precession
    license: CC-BY-SA-4.0
    note: "Checked: nodes move westward for prograde and eastward for retrograde orbits, and the 800 km, 56 degree example (period 6052.4 s, -3.683 degrees per day)."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

In the ideal two-body problem an orbit is an ellipse that keeps its shape and its place among the stars for ever. A real satellite also feels small extra forces, from hundreds to tens of millions of times weaker than the main pull. They would hardly matter if they averaged to zero over a turn. Some do not, and a low satellite makes about 15 turns a day, so tiny pushes add up. Such **orbital perturbations** turn orbital planes by degrees per day and bring satellites down. They are not only a nuisance: some very useful orbits work because of them.

## Slowly changing ellipses

At each instant the position and velocity define a set of [orbital elements](orbital-elements.md): the ellipse that the satellite would follow if the extra forces stopped at that moment. With perturbations these elements change in time. The change has two parts:

- **periodic** terms, which swing back and forth within a turn or over weeks and months;
- **secular** terms, which keep growing in the same direction.

The secular part matters most over long times. We find it by averaging the effect of the perturbation over one unperturbed orbit, which is accurate while the change per turn is small.

The right panel of the figure compares sizes. In low orbits the Earth's flattening is by far the largest disturbance outside the atmosphere. At $400\unit{km}$ it is $1.2\times10^{-2}\unit{m/s^2}$ above the equator and twice as much above the poles, against $8.7\unit{m/s^2}$ for the main attraction.

## The flattened Earth

The Earth bulges at the equator. The main correction to its gravity is measured by the dimensionless coefficient $J_2 = 1.0826\times10^{-3}$. It adds to the potential energy per unit mass, with $\mu = GM$ (in $\mathrm{m^3/s^2}$), equatorial radius $R = 6378\unit{km}$, distance $r$ from the centre and height $z$ above the equatorial plane,

$$
\Phi = \frac{\mu J_2R^2}{2r^3}\left(\frac{3z^2}{r^2} - 1\right) .
$$

It is lowest over the equator, so the bulge pulls the satellite towards the equatorial plane. This pull exerts a torque on the orbit. The satellite responds like a [gyroscope](../../mechanics/rigid-body/gyroscope.md): the orbital plane does not fall into the equator but turns sideways, about the Earth's axis.

**Derivation for a circular orbit.** Put $x$ along the ascending node. With $u$ the angle travelled from the node and $i$ the inclination,

$$
x = r\cos u, \qquad y = r\sin u\cos i, \qquad z = r\sin u\sin i .
$$

The force per unit mass is $-\nabla\Phi$. Its parts along $\vec r$ give no torque. The remaining part comes from the explicit $z^2$ and points along the axis:

$$
f_z = -\frac{\partial}{\partial z}\left(\frac{3\mu J_2R^2}{2r^5}z^2\right)_{r\ \text{fixed}} = -\frac{3\mu J_2R^2}{r^5}\,z .
$$

The torque per unit mass is $\vec r\times f_z\uK = f_z(y, -x, 0)$. Its first component is $-(3\mu J_2R^2/r^5)\,zy = -(3\mu J_2R^2/r^3)\sin i\cos i\,\sin^2u$, whose average over a turn has $\langle\sin^2u\rangle = \tfrac12$. The second contains $\sin u\cos u$ and averages to zero. So

$$
\langle\tau_x\rangle = -\frac{3\mu J_2R^2}{2r^3}\sin i\cos i, \qquad \langle\tau_y\rangle = \langle\tau_z\rangle = 0 .
$$

The angular momentum per unit mass is $\vec h = h(\sin i\sin\Omega, -\sin i\cos\Omega, \cos i)$, where $\Omega$ is the right ascension of the ascending node. Our choice of $x$ means $\Omega = 0$ at this instant, so $\dot h_x = h\sin i\,\dot\Omega$. The other components show that $h$ and $i$ have no secular change. Setting $\dot h_x = \langle\tau_x\rangle$, with $h = n_0r^2$ and $\mu = n_0^2r^3$, where $n_0$ is the mean motion,

$$
\dot\Omega = -\frac32J_2\left(\frac Rr\right)^2n_0\cos i .
$$

For an ellipse of semi-major axis $a$ and eccentricity $e$ the same averaging gives this formula with $r$ replaced by $a(1-e^2)$ in the bracket. The node moves westward when $i < 90^\circ$, eastward when $i > 90^\circ$, and stays still for a polar orbit.

The bulge also turns the ellipse within its plane. The result, quoted without proof, for the argument of perigee is

$$
\dot\omega = \frac34J_2\left(\frac{R}{a(1-e^2)}\right)^2n_0\,(5\cos^2i - 1) .
$$

It vanishes at the **critical inclination**, $\cos^2i = 1/5$, that is $63.4^\circ$ or $116.6^\circ$.

![Left: drift of the node for circular orbits at three altitudes, against inclination. Orbits drift eastward (positive) above 90 degrees. Dots mark the inclinations at which the drift follows the mean motion of the Sun, 0.986 degrees per day. Right: accelerations against altitude. The flattening curve is for points above the equator; above the poles the value is twice as large. The Moon and Sun curves are the greatest tidal terms; sunlight is for 0.02 square metres per kilogram and coefficient 1.3. GEO marks geostationary altitude.](../../../figures/aerospace-engineering/spaceflight/node-drift-and-perturbing-accelerations.svg)

## Air drag

Even at $400\unit{km}$ there is a trace of air. For a satellite of mass $m$, frontal area $A$ and drag coefficient $C_D$, in air of density $\rho$, the drag per unit mass is $\tfrac12\rho v^2B$ with $B = C_DA/m$ (in $\mathrm{m^2/kg}$). On a circular orbit the energy per unit mass is $\varepsilon = -\mu/(2a)$, and drag removes it at the rate $\tfrac12\rho v^3B$. From $\dot\varepsilon = \mu\dot a/(2a^2)$ and $v = \sqrt{\mu/a}$,

$$
\dot a = -\frac{2a^2}{\mu}\cdot\frac12\rho Bv^3 = -\rho B\sqrt{\mu a} .
$$

Meanwhile the speed changes by $\dot v = -\tfrac12\sqrt{\mu/a^3}\,\dot a = +\tfrac12\rho Bv^2$. Drag makes the satellite *faster*: it falls lower, and gravity supplies twice the energy that friction removes. On an eccentric orbit drag acts mainly near perigee, where air is densest, so the apogee comes down first and the orbit becomes rounder.

## The Moon, the Sun and sunlight

The Moon and the Sun act through the *difference* between their pull on the satellite and on the Earth, a [tidal](../../mechanics/gravitation-and-central-forces/tides.md) acceleration of at most about $2\mu'r/d^3$ for a body of parameter $\mu'$ at distance $d$. It grows with $r$, while the $J_2$ term falls as $r^{-4}$. At geostationary radius they are comparable: $7.3\times10^{-6}\unit{m/s^2}$ from the Moon, $3.3\times10^{-6}$ from the Sun and $8.3\times10^{-6}$ from the flattening. The Moon and the Sun slowly tilt geostationary orbits out of the equator.

Sunlight carries momentum. At the Earth's distance its pressure is $P = S/c = 1361/(2.998\times10^8) = 4.54\times10^{-6}\unit{Pa}$, with $S$ the solar irradiance in $\mathrm{W/m^2}$ and $c$ the speed of light. The acceleration is $C_RPA/m$, where $C_R$ lies between $1$ (absorbing) and $2$ (a mirror facing the Sun). For $A/m = 0.02\unit{m^2/kg}$ and $C_R = 1.3$ it is $1.2\times10^{-7}\unit{m/s^2}$. It mainly changes the eccentricity, and it matters most for light satellites with large panels.

## Worked example: orbits by design

**Sun-synchronous.** A camera satellite should cross each latitude at the same local solar time, to photograph under similar light. Its plane must then turn eastward with the mean Sun, $360^\circ/365.2422 = 0.9856^\circ$ per day. At $800\unit{km}$, $r = 7178\unit{km}$ and $n_0 = 1.0381\times10^{-3}\unit{rad/s}$, so

$$
\dot\Omega = -6.589^\circ\cos i\ \text{per day} \quad\Rightarrow\quad \cos i = -0.1496, \quad i = 98.6^\circ .
$$

At $500\unit{km}$ it is $97.4^\circ$. Above about $5970\unit{km}$ no circular orbit works, because even $\cos i = -1$ turns too slowly.

**Frozen perigee.** An orbit with a period of about $12$ hours ($a = 26\,562\unit{km}$) and $e = 0.74$ has its apogee near $39\,800\unit{km}$ and stays there for most of each turn. To keep the apogee over high northern latitudes, $\dot\omega$ must vanish, so $i = 63.4^\circ$. At $28.5^\circ$ the perigee would turn by $0.47^\circ$ per day, about $170^\circ$ in a year.

**Decay.** At $400\unit{km}$ assume $\rho = 3\times10^{-12}\unit{kg/m^3}$ and $B = 0.01\unit{m^2/kg}$. Then $\dot a = -1.56\times10^{-3}\unit{m/s}$, or $135\unit{m}$ per day, while the speed grows by $0.076\unit{m/s}$ per day. The descent accelerates as the air becomes denser.

## Checks, mistakes and connections

- **Dimensions.** $J_2$, $R/r$ and $\cos i$ are pure numbers, so $\dot\Omega$ has the units of $n_0$.
- **Comparison.** At $800\unit{km}$ and $i = 56^\circ$ the formula gives $-3.68^\circ$ per day, the published value for this case.
- **"The bulge pulls the orbit into the equator."** The average torque is perpendicular to $\vec h$ and to the axis, so it turns the plane at constant inclination.
- **Forgetting that angles are in radians.** With $n_0$ in $\mathrm{rad/s}$ the drift is in $\mathrm{rad/s}$ too.
- **Trusting a decay date.** The density at these heights varies several-fold with solar activity, so predictions months ahead are uncertain.

The averaged formulas leave out the periodic terms, which in low orbit shift the position by several kilometres; precise tracking needs numerical integration. Very close to the ground the slow spiral ends in [atmospheric re-entry](atmospheric-reentry.md). Keeping an orbit against perturbations takes regular small [orbital manoeuvres](orbital-manoeuvres.md), a task for which [electric propulsion](../propulsion/electric-propulsion.md) is well suited.
