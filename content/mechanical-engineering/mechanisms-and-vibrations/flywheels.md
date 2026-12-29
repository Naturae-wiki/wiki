---
id: mechanical-engineering/mechanisms-and-vibrations/flywheels
title: "Flywheels"
summary: "Smoothing speed by storing kinetic energy: sizing a flywheel and the stress that limits its speed."
prerequisites: [mechanics/rigid-body/rotational-kinetic-energy, structural-engineering/strength-of-materials/axial-loading]
tags: [flywheel, energy-storage, rotating-machines, hoop-stress]
aliases: [volano, grado di irregolarità, regolazione del moto periodico]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Flywheel"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Flywheel
    license: CC-BY-SA-4.0
    note: "Compared: energy ½Iω², inertia of thin rim and disc, stress ρr²ω², energy per mass proportional to σ/ρ, mass near the rim, pulsed loads. Not covered: sizing by speed fluctuation."
---

A punching press works in short bursts. For most of each cycle it needs almost nothing, then for an instant it needs a very large torque. A motor able to supply that peak would be idle most of the time. A heavy wheel on the shaft solves the problem: while the load is light the motor speeds the wheel up a little, and during the punch the wheel slows down and gives the energy back. This is a **flywheel**. It works like a water tank between an irregular demand and a steady supply, with [rotational kinetic energy](../../mechanics/rigid-body/rotational-kinetic-energy.md) in place of water and speed in place of level. The same idea serves piston engines, where the torque is irregular on the supply side. Two questions decide the design: how much inertia keeps the speed steady enough, and how fast the wheel can turn before it breaks.

## Energy balance over a cycle

Let $I$ be the moment of inertia of the wheel about its axis (in $\mathrm{kg\,m^2}$), $\theta$ the shaft angle (in $\mathrm{rad}$) and $\omega$ the angular speed (in $\mathrm{rad/s}$). The driving torque $\tau_\text{m}$ acts forwards and the load torque $\tau_\text{L}$ backwards, both in $\mathrm{N\,m}$. The work done by the net torque between two angles equals the change of kinetic energy:

$$
\int_{\theta_1}^{\theta_2} (\tau_\text{m} - \tau_\text{L})\,\dd\theta = \tfrac12 I\omega_2^2 - \tfrac12 I\omega_1^2 .
$$

In steady periodic running the speed returns to the same value after each cycle, so the integral over a complete cycle is zero: the *mean* torques are equal. Within the cycle they are not. While $\tau_\text{m} > \tau_\text{L}$ the wheel accelerates; while $\tau_\text{m} < \tau_\text{L}$ it slows down. The speed is therefore at a maximum or a minimum where the two torque curves cross.

The **energy fluctuation** $\Delta E$ (in $\mathrm{J}$) is the difference between the largest and the smallest kinetic energy in the cycle. When the curves cross only twice per cycle, it is simply the area between them on one side. With more crossings, the areas must be added with their signs, one after another, and $\Delta E$ is the highest running total minus the lowest.

![Left: a press driven by a constant motor torque. The load torque acts between 150 and 210 degrees; the shaded area is the energy the flywheel must supply. Below, the resulting speed for a coefficient of fluctuation of 0.10. Right: an element of a thin rotating rim, exaggerated in thickness. The tension $\sigma S$ on its two ends has an inward resultant, which gives the centripetal acceleration $a$.](../../../figures/mechanical-engineering/mechanisms-and-vibrations/flywheel-torque-and-rim.svg)

## Sizing the inertia

Define the average speed and the **coefficient of speed fluctuation**, a pure number:

$$
\bar\omega = \frac{\omega_\text{max} + \omega_\text{min}}2, \qquad
C_s = \frac{\omega_\text{max} - \omega_\text{min}}{\bar\omega} .
$$

The energy fluctuation is a difference of squares, which factorises:

$$
\Delta E = \tfrac12 I(\omega_\text{max}^2 - \omega_\text{min}^2)
= I\,\frac{\omega_\text{max} + \omega_\text{min}}2\,(\omega_\text{max} - \omega_\text{min})
= I\,\bar\omega\cdot C_s\bar\omega .
$$

The inertia required is therefore

$$
I = \frac{\Delta E}{C_s\,\bar\omega^2} .
$$

With $\bar\omega$ defined as above, no approximation has been made. The machine sets $\Delta E$, and the user sets the largest acceptable $C_s$. A press tolerates a large value; an electrical generator needs a much smaller one, because its frequency follows its speed.

**The effect of speed.** $I$ falls as $1/\bar\omega^2$. If gears make the flywheel turn four times faster than the machine shaft, the same regulation needs sixteen times less inertia. Fast shafts are the right place for a flywheel, as long as the gears can carry the peak torque that then passes through them.

**The effect of shape.** For a thin rim of mass $m$ and mean radius $r$, $I = mr^2$. A uniform disc of outer radius $R$ has $I = \tfrac12 mR^2$. For a given mass and outer radius it pays to put the material near the edge.

## The stress that limits the speed

Consider a thin rim of density $\rho$ (in $\mathrm{kg/m^3}$), cross-section $S$ (in $\mathrm{m^2}$) and mean radius $r$, free to expand. A small element spans the angle $\dd\theta$ and has mass $\rho S r\,\dd\theta$. It moves in a circle, so it needs an inward force equal to its mass times $\omega^2 r$. Nothing holds it but the neighbouring material, which pulls on each end with a tension $\sigma S$, where $\sigma$ is the normal stress, uniform over the section as in [axial loading](../../structural-engineering/strength-of-materials/axial-loading.md). Each pull is tangent to the rim and is tilted inwards by $\dd\theta/2$ from the tangent at the middle of the element. The inward resultant is $2\sigma S\sin(\dd\theta/2) = \sigma S\,\dd\theta$ for a small angle. Newton's second law gives

$$
\sigma S\,\dd\theta = \rho S r\,\dd\theta\;\omega^2 r
\quad\Longrightarrow\quad
\sigma = \rho\,\omega^2 r^2 = \rho v^2 ,
$$

with $v = \omega r$ the rim speed. The section $S$ has cancelled: **a thicker rim is not a stronger one**, because it adds load and strength in the same proportion. The stress is a tension along the circumference, like the hoop stress in a [thin-walled pressure vessel](../../structural-engineering/strength-of-materials/thin-walled-pressure-vessels.md).

If the allowable stress is $\sigma_\text{a}$, the greatest rim speed is $v_\text{max} = \sqrt{\sigma_\text{a}/\rho}$, whatever the radius. All the mass moves at $v$, so the greatest kinetic energy per unit mass is

$$
\frac{E}{m} = \tfrac12 v_\text{max}^2 = \frac12\,\frac{\sigma_\text{a}}{\rho} .
$$

The energy per kilogram depends on the *ratio* of strength to density, not on density alone. Other shapes change the factor $\tfrac12$. For a solid disc of uniform thickness and Poisson's ratio $0.3$, elasticity theory gives a greatest stress $\tfrac{3.3}{8}\rho\omega^2R^2$ at the centre, and the factor becomes $0.61$.

## Worked example

A press uses $6000\unit{J}$ per cycle, one cycle per turn of its shaft, at an average $240\unit{rpm}$ ($\bar\omega = 25.13\unit{rad/s}$). The load torque is constant during $60^\circ$ of rotation and zero elsewhere. The motor torque is taken as constant.

**Torques and power.** The motor torque is $6000/(2\pi) = 955\unit{N\,m}$. The load acts for one sixth of the turn, so its torque is six times larger, $5730\unit{N\,m}$. At $4$ cycles per second the motor supplies $24\unit{kW}$ on average. Without a flywheel it would have to supply about $144\unit{kW}$ during the punch.

**Energy fluctuation.** During the punch the motor still delivers one sixth of the energy. The wheel supplies the rest: $\Delta E = 6000\cdot\tfrac56 = 5000\unit{J}$.

**Inertia.** We accept $C_s = 0.10$, so the speed varies between $228$ and $252\unit{rpm}$. Then

$$
I = \frac{5000}{0.10\cdot25.13^2} = 79.2\unit{kg\,m^2} .
$$

A rim of mean radius $0.50\unit{m}$ needs $m = 79.2/0.25 = 317\unit{kg}$. The kinetic energy at average speed is $25.0\unit{kJ}$, of which one fifth is exchanged in each cycle.

**Stress.** The rim speed is $12.6\unit{m/s}$. For cast iron, with $\rho = 7200\unit{kg/m^3}$, $\sigma = 7200\cdot12.57^2 = 1.14\unit{MPa}$, which is very small. The stress does not limit this wheel; space and weight do.

**A faster wheel.** On a shaft turning four times faster the inertia drops to $4.95\unit{kg\,m^2}$, and at the same radius the mass drops to $19.8\unit{kg}$. The stress is multiplied by sixteen, to $18.2\unit{MPa}$.

**Storing energy.** Take steel with an allowable stress of $400\unit{MPa}$ and $\rho = 7850\unit{kg/m^3}$. A thin rim can reach $226\unit{m/s}$ and store $25.5\unit{kJ/kg}$, or $7.1\unit{W\,h/kg}$. A carbon-fibre rim wound along the circumference, with an assumed $1500\unit{MPa}$ and $1600\unit{kg/m^3}$, reaches $968\unit{m/s}$ and $469\unit{kJ/kg}$, about eighteen times more. These figures count the rim alone, not the hub, the bearings or the casing.

## Checks, mistakes and limits

- **Dimensions.** $\rho v^2$ is in $\mathrm{(kg/m^3)(m^2/s^2)} = \mathrm{J/m^3} = \mathrm{Pa}$. $\Delta E/\bar\omega^2$ is in $\mathrm{J\,s^2} = \mathrm{kg\,m^2}$.
- **Limiting cases.** If the torques match at every instant, $\Delta E = 0$ and no flywheel is needed. As $C_s \to 0$, $I \to \infty$: perfectly constant speed is not reachable this way.
- **"A flywheel adds power."** It only moves energy in time. The average power still comes from the motor, and friction makes the bill slightly higher.
- **Confusing $\Delta E$ with the stored energy.** Here the wheel stores $25\unit{kJ}$ but exchanges $5\unit{kJ}$. The two are related by $\Delta E = 2C_s\cdot\tfrac12 I\bar\omega^2$.
- **"Heavier is safer."** Added rim thickness does not reduce $\rho v^2$. Lower speed or a better ratio $\sigma_\text{a}/\rho$ does.

The motor torque was assumed constant. A real motor gives more torque when it slows down, which reduces the fluctuation somewhat. The rim formula ignores spokes, which hold the rim back locally and bend it, and it fails for thick rims, where the stress varies through the thickness. A small hole at the centre of a solid disc doubles the greatest stress there. Repeated starts and stops cause [fatigue](../../materials-engineering/mechanical-behaviour/fatigue-of-materials.md), so the allowable stress must be well below the static strength. A burst wheel throws fragments at about the rim speed, and fast flywheels therefore run inside strong casings.

A flywheel is a first remedy for irregular torque, such as that of the [slider-crank mechanism](slider-crank-mechanism.md), and it needs careful [balancing](balancing-of-machines.md). It does not remove the shaking forces of the pistons. As a device in its own right it is one form of [energy storage](../../energy-engineering/renewable-energy-and-storage/energy-storage.md).
