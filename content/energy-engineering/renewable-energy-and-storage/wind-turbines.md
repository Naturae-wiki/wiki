---
id: energy-engineering/renewable-energy-and-storage/wind-turbines
title: "Wind turbines"
summary: "The Betz limit, power curve, tip-speed ratio, wind statistics and capacity factor."
prerequisites: [fluid-dynamics/ideal-fluids/bernoullis-principle, aerospace-engineering/aerodynamics/airfoils]
tags: [wind-power, betz-limit, capacity-factor, renewable-energy]
aliases: [turbine eoliche, limite di Betz, curva di potenza di un aerogeneratore]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Betz's law"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Betz%27s_law"
    license: CC-BY-SA-4.0
    note: "Checked: limit 16/27 or 59.3%, assumptions of the ideal disc, rotor speed as the mean of upstream and downstream speeds, large turbines reach power coefficients of 0.45 to 0.50."
---

A wind turbine takes energy from moving air by slowing it down. It cannot take everything. If the air stopped behind the rotor it would pile up there, and the oncoming wind would flow round the machine instead of through it. If the air were hardly slowed, it would leave with nearly all its energy. The best rotor is a compromise between these extremes, and the surprising result is that the optimum does not depend on the shape of the blades. The second fact to keep in mind is that the power of the wind grows with the cube of its speed. A turbine therefore earns much of its energy in a limited number of windy hours.

## Power in the wind

Through an area $A$ (in $\mathrm{m^2}$) facing a wind of speed $v$ passes the mass $\rho Av$ per second, where $\rho$ is the air density. Each kilogram carries the [kinetic energy](../../mechanics/work-and-energy/kinetic-energy.md) $\tfrac12v^2$, so the power is

$$
P_w = \tfrac12\rho Av^3 .
$$

The **power coefficient** of a turbine is $C_P = P/P_w$, with $A$ the area swept by the blades. Doubling the wind speed gives eight times the power, and doubling the diameter gives four times.

## The Betz limit

Replace the rotor by a thin **actuator disc** that slows the air evenly and lets the pressure jump. Assume steady, incompressible flow without friction or rotation. Let the speed be $v$ far upstream, $u$ at the disc and $v_2$ far downstream. Continuity requires the tube of air passing through the disc to widen as the air slows.

The thrust $F$ on the disc can be found in two ways.

**From momentum.** The pressure far upstream and far downstream is atmospheric, $p_0$. The force equals the momentum lost by the air per second:

$$
F = \rho Au\,(v - v_2) .
$$

**From pressure.** [Bernoulli's equation](../../fluid-dynamics/ideal-fluids/bernoullis-principle.md) holds on each side of the disc, but not across it, because the disc removes energy. Let $p_+$ and $p_-$ be the pressures just ahead of and just behind it. The speed $u$ is the same on both faces. Then

$$
p_0 + \tfrac12\rho v^2 = p_+ + \tfrac12\rho u^2, \qquad p_- + \tfrac12\rho u^2 = p_0 + \tfrac12\rho v_2^2 .
$$

Adding the two equations gives $p_+ - p_- = \tfrac12\rho\,(v^2 - v_2^2)$, and $F = A(p_+ - p_-)$. Equating the two expressions for $F$ and dividing by $\rho A(v - v_2)$,

$$
u = \frac{v + v_2}{2} .
$$

Half of the slowing happens before the disc and half after. Define the **induction factor** $a$ by $u = v(1 - a)$. Then $v_2 = v(1 - 2a)$ and $F = 2\rho Av^2a(1 - a)$. The power extracted is the force times the speed of the air at the disc, $P = Fu$, so

$$
C_P = \frac{2\rho Av^3a(1 - a)^2}{\tfrac12\rho Av^3} = 4a(1 - a)^2 .
$$

The derivative is $4(1 - a)(1 - 3a)$. It vanishes at $a = 1/3$, where

$$
C_{P,\max} = 4\cdot\frac13\cdot\frac49 = \frac{16}{27} = 0.593 .
$$

This is the **Betz limit**. The air passes the disc at $\tfrac23v$ and ends at $\tfrac13v$. Large modern turbines reach $C_P$ of about $0.45$ to $0.50$ at their best.

![Flow through an ideal rotor at the Betz optimum, a = 1/3. Top: the tube of air widens from two thirds of the disc area to twice the disc area. Bottom: the speed falls smoothly, while the pressure rises ahead of the disc, jumps down across it and recovers behind it. The variation along the axis is that of a simple vortex model.](../../../figures/energy-engineering/renewable-energy-and-storage/actuator-disc-stream-tube.svg)

## Blades and the tip-speed ratio

The disc says nothing about how the force is made. Each blade section is an [airfoil](../../aerospace-engineering/aerodynamics/airfoils.md) that moves across the wind. At radius $r$ on a rotor turning at angular speed $\Omega$, it meets air arriving at $v(1 - a)$ along the axis and $\Omega r$ from the direction of motion (neglecting rotation of the wake). The relative wind makes the angle $\phi$ with the plane of rotation, where

$$
\tan\phi = \frac{v(1 - a)}{\Omega r} .
$$

Lift is perpendicular to this relative wind, so a component $L\sin\phi$ drives the rotor. Drag opposes it with $D\cos\phi$. The angle depends on the **tip-speed ratio**

$$
\lambda = \frac{\Omega R}{v} ,
$$

with $R$ the rotor radius. For $\lambda = 7.5$ and $a = 1/3$, $\phi$ is $24^\circ$ at a fifth of the radius, $10^\circ$ at mid-span and $5^\circ$ at the tip. This is why blades are twisted.

If $\lambda$ is too small, the blades put a strong swirl into the wake and may stall. If it is too large, $\phi$ becomes so small that drag cancels much of the useful lift. $C_P$ has its peak in between, for three-bladed rotors typically near $\lambda = 7$ to $8$. To stay there the rotor must turn faster in stronger wind, so many turbines run at variable speed through power electronics.

## Worked example: a rotor of 100 m

Let the diameter be $100\unit{m}$, so $A = 7854\unit{m^2}$, with $\rho = 1.225\unit{kg/m^3}$, $C_P = 0.45$ at $\lambda = 7.5$, and a rated power of $2.5\unit{MW}$. At $v = 8.0\unit{m/s}$:

- The wind carries $P_w = \tfrac12 \times 1.225 \times 7854 \times 8.0^3 = 2.46\unit{MW}$. Betz allows $1.46\unit{MW}$, and the rotor gives $1.11\unit{MW}$.
- The angular speed is $\Omega = 7.5 \times 8.0/50 = 1.2\unit{rad/s}$, or $11.5$ turns per minute. The tip moves at $60\unit{m/s}$.
- The torque is $P/\Omega = 0.92\unit{MN\,m}$. Such a slow, strong rotation needs a [gearbox](../../mechanical-engineering/machine-elements/gears-and-gear-trains.md) or a special large generator.

**The power curve** has four regions. Below the **cut-in** speed, here $3\unit{m/s}$, the turbine stands idle. Above it the power follows the cube law with constant $C_P$, until the rated power is reached at

$$
v_r = \left(\frac{2P_r}{\rho AC_P}\right)^{1/3} = 10.5\unit{m/s} .
$$

From there the blades are turned about their long axis (**pitch control**) to shed the excess, and the power stays constant. At the **cut-out** speed, here $25\unit{m/s}$, the turbine stops to protect itself.

![Left: power curve of the example turbine, compared with the power in the wind and with the Betz limit. Right: a year with a mean speed of 7 m/s and a Rayleigh distribution; the dashed curve is the time spent at each speed and the solid curve the energy produced at each speed. Most energy comes from winds stronger than the most frequent ones.](../../../figures/energy-engineering/renewable-energy-and-storage/power-curve-and-wind-distribution.svg)

## Wind statistics and capacity factor

The wind speed over a year is often described by a **Weibull distribution**. Its simplest common case, the **Rayleigh distribution**, needs only the mean speed $\bar v$:

$$
f(v) = \frac{\pi v}{2\bar v^2}\exp\left(-\frac{\pi v^2}{4\bar v^2}\right) .
$$

Here $f(v)\,\dd v$ is the fraction of time spent between $v$ and $v + \dd v$. The mean of the cube is $\int_0^\infty v^3f\,\dd v = (6/\pi)\,\bar v^3 = 1.91\,\bar v^3$. The mean power in the wind is thus almost twice the power at the mean speed.

The mean output is $\bar P = \int_0^\infty P(v)f(v)\,\dd v$, and the **capacity factor** is $\bar P/P_r$. Numerical integration for the example gives:

| Mean speed $\bar v$ | Mean power | Capacity factor | Energy per year |
|---|---|---|---|
| 6 m/s | 0.72 MW | 0.29 | 6.3 GWh |
| 7 m/s | 0.97 MW | 0.39 | 8.5 GWh |
| 8 m/s | 1.18 MW | 0.47 | 10.4 GWh |

At $\bar v = 7\unit{m/s}$ the turbine runs at rated power $17\%$ of the time, and those hours supply $44\%$ of the energy. Simply inserting $7\unit{m/s}$ in the power curve would give $0.74\unit{MW}$, too low by $23\%$.

## Checks, mistakes and limits

- **Limits.** For $a = 0$ the air is not slowed and $C_P = 0$. For $a = 1/2$ the air stops far downstream and $C_P = 1/2$, below the maximum. For larger $a$ the model predicts reversed flow in the wake and fails.
- **Dimensions.** $\rho Av^3$ is $\mathrm{(kg/m^3)\,m^2\,(m^3/s^3) = kg\,m^2/s^3 = W}$.
- **"Three thin blades miss most of the wind."** The blades cover a small part of the disc, but they move fast and act on all the air that passes through it.
- **Reading a high capacity factor as high efficiency.** A small generator on a large rotor has a high capacity factor but discards more strong wind.
- **Applying Betz to every device.** The limit is for a single open disc in free wind, per unit of rotor area. A duct that gathers air from a larger area can exceed it per unit of rotor area.
- **Real sites.** Nearby turbines stand in each other's slow, turbulent wakes. Air density falls with height, and faults and maintenance reduce the yield.

The energy balance without pressures is on the page about the [physics of energy](../../geophysics/climate-and-energy/physics-of-energy.md). Variable output leads to [energy storage](energy-storage.md), and the yearly energy enters the [levelised cost of energy](levelised-cost-of-energy.md).
