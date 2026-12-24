---
id: mechanics/rigid-body/rotational-kinetic-energy
title: "Rotational kinetic energy"
summary: "The kinetic energy of a rotating body, (1/2) I omega^2, and work done by torques."
prerequisites: [mechanics/rigid-body/moment-of-inertia, mechanics/work-and-energy/kinetic-energy]
tags: [rigid-body, energy, rotation]
references:
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 6.3 \"Rotational Motion\"."
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Section \"Dynamics\" (rigid-body rotation)."
aliases: [energia cinetica di rotazione, energia cinetica rotazionale]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A grindstone spinning on its axle goes nowhere, yet it can throw sparks for a long time after the motor is switched off. Its center of mass is at rest, but every grain of it is moving in a circle, and moving mass has kinetic energy. **Rotational kinetic energy** is the sum of all these small energies, and for a rigid body it takes a form as simple as $\frac12mv^2$. The picture to keep in mind is a disc with speeds growing from zero at the axis to a maximum at the rim. Energy goes with the square of the speed, so most of it sits near the edge.

## Rotation about a fixed axis

Let the body turn about a fixed axis with angular velocity $\omega$, in $\mathrm{rad/s}$. A particle of mass $m_i$ at distance $r_i$ from the axis has speed $\omega r_i$, and $\omega$ is common to all. Adding the [kinetic energies](../work-and-energy/kinetic-energy.md),

$$
K = \sum_i\tfrac12 m_i(\omega r_i)^2 = \tfrac12\Big(\sum_i m_ir_i^2\Big)\omega^2 = \tfrac12 I\omega^2 ,
$$

with $I$ the [moment of inertia](moment-of-inertia.md) about the axis, in $\mathrm{kg\,m^2}$. The result is in joules, since the radian is a pure number: $\mathrm{kg\,m^2/s^2}$. This is not a new kind of energy. It is ordinary kinetic energy, counted in a convenient way.

With the angular momentum along the axis, $L = I\omega$, the same energy is $K = L^2/(2I)$. The two forms answer different questions. At a given $\omega$, the body with larger $I$ has more energy; at a given $L$, it has less. A skater who pulls in the arms keeps $L$ but reduces $I$, so the kinetic energy rises. The muscles supply the difference.

## Where in the body the energy is

For a uniform disc of radius $R$, a ring between $r$ and $r + \dd r$ has a mass proportional to $r\,\dd r$ and a squared speed proportional to $r^2$, hence an energy proportional to $r^3\,\dd r$. Integrating from the axis out to $r$, the fraction of the mass inside $r$ is $(r/R)^2$, while the fraction of the energy is $(r/R)^4$. Half of the energy therefore lies beyond

$$
r = \frac{R}{2^{1/4}} = 0.841\,R ,
$$

in an outer band that holds only $29\%$ of the mass, as the figure shows. This is why flywheels are often built with a heavy rim and a light center.

![Left: speeds in a spinning uniform disc grow in proportion to the distance from the axis. Right: fraction of the mass (dashed) and of the kinetic energy (solid) inside radius $r$. The circle at $r = 0.84R$, dashed on the left, encloses 71% of the mass but only half of the energy.](../../../figures/mechanics/rigid-body/disc-energy-by-radius.svg)

## A body that also moves

For any system the first of [Koenig's theorems](../angular-momentum/koenigs-theorems.md) says that the kinetic energy is that of the whole mass $M$ moving with the center of mass, plus the energy of the motion relative to the center of mass. For a rigid body that relative motion is a rotation, because every point has velocity $\vec\omega\times\vec r_i^{\,*}$ relative to the center of mass, with $\vec r_i^{\,*}$ its position from there. If the axis keeps a fixed direction, the calculation above applies again, with distances measured from the axis through the center of mass:

$$
K = \tfrac12 Mv_\text{cm}^2 + \tfrac12 I_\text{cm}\,\omega^2 .
$$

If the direction of the axis is not fixed, the second term becomes $\frac12\,\vec\omega\cdot\mathsf{I}\,\vec\omega$, where $\mathsf{I}$ is the [inertia tensor](inertia-tensor.md) about the center of mass.

**Check.** Let a body turn about a fixed axis at distance $d$ from its center of mass. Then $v_\text{cm} = \omega d$ and the formula gives $\frac12(Md^2 + I_\text{cm})\omega^2$. By the [parallel axis theorem](parallel-axis-theorem.md) the bracket is the moment about the actual axis, so this is $\frac12I\omega^2$ again.

## Work and power of a torque

Let external forces $\vec F_i$ act at points $\vec r_i$ of a body turning about the axis with unit vector $\vers{u}$. Each point moves with velocity $\omega\,\vers{u}\times\vec r_i$, so the total power is

$$
P = \sum_i\vec F_i\cdot(\omega\,\vers{u}\times\vec r_i) = \omega\,\vers{u}\cdot\sum_i\vec r_i\times\vec F_i = \tau\omega ,
$$

where $\tau$ is the total [torque](../angular-momentum/torque.md) about the axis, in $\mathrm{N\,m}$. The internal forces do no net work in a rigid body, since the distances between its points never change. In a time $\dd t$ the body turns by $\dd\theta = \omega\,\dd t$ and the work is $\dd W = \tau\,\dd\theta$.

With the equation of motion $\tau = I\,\dd\omega/\dd t$, the power is $I\omega\,\dd\omega/\dd t$, which is the rate of change of $\frac12I\omega^2$. Integrating over the motion gives the rotational form of the [work-energy theorem](../work-and-energy/work-energy-theorem.md):

$$
\int_{\theta_1}^{\theta_2}\tau\,\dd\theta = \tfrac12 I\omega_2^2 - \tfrac12 I\omega_1^2 .
$$

**Example.** A car engine delivering $200\unit{N\,m}$ at $3000\unit{rpm}$, that is $314\unit{rad/s}$, has a power of $200\times314 = 62.8\unit{kW}$.

## Worked example: a flywheel

A flywheel stores energy as rotation. Take a steel disc of mass $100\unit{kg}$ and radius $0.50\unit{m}$, so $I = \frac12MR^2 = 12.5\unit{kg\,m^2}$, spinning at $3000\unit{rpm}$:

$$
K = \tfrac12\,(12.5)\,(314.2)^2 = 6.17\times10^5\unit{J} \approx 0.17\unit{kWh}.
$$

A constant torque of $200\unit{N\,m}$ brings it to this speed from rest in $t = I\omega/\tau = 19.6\unit{s}$. In that time it turns through $\frac12\omega t = 3084\unit{rad}$, and the work $200\times3084 = 6.17\times10^5\unit{J}$ equals the energy stored, as it must.

Doubling the speed would store four times as much, but strength sets a limit. In a thin rim of density $\rho$ moving at speed $v$, a short piece of angle $\dd\varphi$ and cross-section $A$ has mass $\rho AR\,\dd\varphi$. It needs the centripetal force $\rho AR\,\dd\varphi\,v^2/R$. The tensions $\sigma A$ at its two ends supply $\sigma A\,\dd\varphi$, so the stress is $\sigma = \rho v^2$. The energy per kilogram of rim is then at most $\frac12v^2 = \sigma_\text{max}/(2\rho)$. For a steel that can bear $500\unit{MPa}$, with $\rho = 7850\unit{kg/m^3}$, that is about $32\unit{kJ/kg}$, or $9\unit{Wh}$ per kilogram, reached at $252\unit{m/s}$. A light, strong fiber therefore stores more per kilogram than steel does. Flywheels are valued less for the total stored than for taking in and giving back energy quickly: they smooth the pulses of piston engines, and some buses and racing cars have used them to recover braking energy.

## Energy method for a pulley

Energy conservation often gives a speed without any forces. A mass $m$ hangs from a rope wound on a disc pulley of mass $M$ and radius $R$, and falls a height $h$ from rest. With no slipping, $v = \omega R$, and

$$
mgh = \tfrac12 mv^2 + \tfrac12\cdot\tfrac12 MR^2\left(\frac vR\right)^2 \quad\Rightarrow\quad v = \sqrt{\frac{2gh}{1 + M/(2m)}} ,
$$

in agreement with $v^2 = 2ah$ and the acceleration found in [rotation about a fixed axis](fixed-axis-rotation.md). For $M\to0$ it returns the free-fall speed $\sqrt{2gh}$.

## Common mistakes

- **Using revolutions per minute** in $\frac12I\omega^2$. The factor $(2\pi/60)^2 \approx 0.011$ is not one to forget.
- **Counting the same motion twice.** Use *either* $\frac12I\omega^2$ about a fixed axis, *or* the center-of-mass split with $I_\text{cm}$. The sum $\frac12Mv_\text{cm}^2 + \frac12I\omega^2$ with $I$ about the fixed axis is wrong.
- **Splitting about another point.** Without the center of mass as reference the cross term does not vanish in general.
- **Treating torque and work as the same thing** because $\mathrm{N\,m}$ and $\mathrm{J}$ look alike. Work needs an angle turned.

## Connections

The page joins the [moment of inertia](moment-of-inertia.md) to the energy methods of mechanics. It is used at once in [rolling motion](rolling-motion.md), and in the [physical pendulum](../oscillations/physical-pendulum.md). For molecules, rotational energy is one of the shares counted by the [equipartition of energy](../../thermodynamics/kinetic-theory-of-gases/equipartition-of-energy.md).
