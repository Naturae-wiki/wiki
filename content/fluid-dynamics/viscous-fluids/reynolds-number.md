---
id: fluid-dynamics/viscous-fluids/reynolds-number
title: Reynolds number
summary: "The dimensionless ratio of inertial to viscous forces that governs the character of a flow."
prerequisites: [fluid-dynamics/viscous-fluids/navier-stokes-equations]
tags: [fluid-dynamics, viscosity, dimensional-analysis, similarity, turbulence]
aliases: [numero di Reynolds]
references:
  - title: "Reynolds number"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Reynolds_number"
    license: "CC-BY-SA-4.0"
    note: "Quantities in the definition, 1/Re as viscous coefficient of the dimensionless equation, similarity needs same shape and Re, pipe flow laminar below about 2300, Re about 5e9 for a large ship."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Honey poured from a spoon folds quietly into a smooth thread. Water from a tap opened wide breaks up into restless eddies. A swimmer glides on for metres after a stroke, while a bacterium that stops swimming halts at once. In each pair the equations are the same. What differs is the relative weight of two effects: the tendency of moving fluid to keep going, and the friction between its layers. The Reynolds number compares them in a single number without units.

## The idea in words

Take a flow with a typical speed and a typical size. Its inertia is what makes a parcel carry on in a straight line; its viscosity is what makes the parcel share its motion with its neighbours. If the flow is fast, large, and made of a dense fluid of low viscosity, inertia wins. A parcel can then travel far before friction affects it. If the flow is slow, tiny or very viscous, friction rules, and motion stops as soon as nothing drives it.

The ratio says more than which effect is larger. Two flows of the same shape and with the same Reynolds number are, under conditions given below, the *same* flow seen at different scales. That is why a small model in a wind tunnel can tell us about a full-size aircraft.

## Definition

Let $U$ be a typical speed of the flow in $\mathrm{m/s}$, $L$ a typical length in metres, $\rho$ the density in $\mathrm{kg/m^3}$, $\eta$ the dynamic viscosity in $\mathrm{Pa\,s}$ and $\nu = \eta/\rho$ the kinematic viscosity in $\mathrm{m^2/s}$. The **Reynolds number** is

$$
\mathrm{Re} = \frac{\rho UL}{\eta} = \frac{UL}{\nu} .
$$

The choice of $U$ and $L$ is a convention and has to be declared. For a pipe, $L$ is by custom the *diameter* and $U$ the mean speed; for a sphere, the diameter and the speed far away; for a wing, the length of its section along the stream.

**Reading it as a ratio.** Over a distance $L$ the velocity changes by about $U$. In the [Navier-Stokes equations](navier-stokes-equations.md) the convective term $\rho(\vec v\cdot\nabla)\vec v$ is then of order $\rho U^2/L$, and the viscous term $\eta\nabla^2\vec v$ of order $\eta U/L^2$. Their ratio is

$$
\frac{\rho U^2/L}{\eta U/L^2} = \frac{\rho UL}{\eta} = \mathrm{Re}.
$$

It is also a ratio of times. Viscosity spreads motion across $L$ in a time of order $L^2/\nu$, while the fluid crosses $L$ in a time $L/U$. The first divided by the second is again $\mathrm{Re}$.

![Reynolds numbers of some flows on a logarithmic scale, computed from the typical speeds and lengths written beside each point. They cover some fourteen powers of ten. The dashed line marks Re = 1; the change from friction to inertia is gradual and not a sharp border. The dark band shows where flow in pipes usually turns turbulent](../../../figures/fluid-dynamics/viscous-fluids/reynolds-number-scale.svg)

## Derivation: removing the units from the equations

The estimate above is rough. The exact statement comes from writing the equations with dimensionless variables. Take an incompressible fluid of uniform $\rho$ and $\eta$. Gravity is included in the pressure: with $P = p + \rho gz$ we have $-\nabla p + \rho\,\vec g = -\nabla P$. Let

$$
\vec r = L\,\vec r^{\,*},\qquad \vec v = U\,\vec v^{\,*},\qquad t = \frac LU\,t^*,\qquad P = \rho U^2\,P^* .
$$

Each derivative with respect to position brings a factor $1/L$, and each derivative with respect to time a factor $U/L$. The terms become

$$
\rho\frac{\partial\vec v}{\partial t} = \frac{\rho U^2}{L}\frac{\partial\vec v^{\,*}}{\partial t^*},\quad
\rho(\vec v\cdot\nabla)\vec v = \frac{\rho U^2}{L}(\vec v^{\,*}\cdot\nabla^*)\vec v^{\,*},\quad
\nabla P = \frac{\rho U^2}{L}\nabla^*P^*,\quad
\eta\nabla^2\vec v = \frac{\eta U}{L^2}\nabla^{*2}\vec v^{\,*}.
$$

Dividing the whole equation by $\rho U^2/L$ leaves

$$
\frac{\partial\vec v^{\,*}}{\partial t^*} + (\vec v^{\,*}\cdot\nabla^*)\vec v^{\,*} = -\nabla^*P^* + \frac{1}{\mathrm{Re}}\,\nabla^{*2}\vec v^{\,*},\qquad \nabla^*\cdot\vec v^{\,*} = 0 .
$$

The quantities $\rho$, $\eta$, $U$ and $L$ have disappeared, except in the one combination $\mathrm{Re}$.

## Dynamical similarity

Consider two flows with boundaries of the same shape, the same boundary and initial conditions in dimensionless form, and the same $\mathrm{Re}$. They obey the same dimensionless problem, so $\vec v^{\,*}(\vec r^{\,*}, t^*)$ is the same in both. (If the flow is turbulent, this applies to its averages, because the details are sensitive to minute disturbances.) The statement assumes that nothing else matters: no free surface, no compressibility, no surface tension.

**The drag on a body.** Forces come from stresses times areas. In units of $\rho U^2$ the stresses depend only on the dimensionless solution, so the steady or mean force of the flow on a body of given shape and orientation (apart from buoyancy, which was absorbed in $P$) is

$$
F = \rho U^2L^2\,f(\mathrm{Re}),
$$

with one unknown function of one variable, in place of a function of four. Two limits are instructive.

- **Small Re.** The inertial terms are negligible, and the density cannot enter the result (for a body of finite size). This requires $f \propto 1/\mathrm{Re}$, and then $F \propto \eta UL$: the force is proportional to the *speed*.
- **Large Re.** For bodies that are not streamlined, such as a sphere or a plate facing the stream, experiments show that $f$ varies little over wide ranges. Then $F \propto \rho U^2L^2$: the force is proportional to the *square* of the speed.

## Worked examples

**Testing a model car.** A car of length $4\unit{m}$ travels at $30\unit{m/s}$ in air, with $\nu = 1.5\times10^{-5}\unit{m^2/s}$. Its Reynolds number is $30\times4/(1.5\times10^{-5}) = 8\times10^6$. A model five times smaller must have the same value of $UL/\nu$. In air it would need a wind of $150\unit{m/s}$, nearly half the speed of sound, and compressibility would spoil the comparison. In water, with $\nu = 1.0\times10^{-6}\unit{m^2/s}$, the speed must be

$$
U_\text{m} = 30\unit{m/s}\times5\times\frac{1.0\times10^{-6}}{1.5\times10^{-5}} = 10\unit{m/s}.
$$

The forces are then in the ratio of the $\rho U^2L^2$:

$$
\frac{F_\text{m}}{F} = \frac{998}{1.2}\times\left(\frac{10}{30}\right)^2\times\left(\frac15\right)^2 = 3.7 .
$$

The small model feels a force 3.7 times *greater* than the car.

**Life of a bacterium.** With $L = 1\unit{\mu m}$ and $U = 30\unit{\mu m/s}$ in water, $\mathrm{Re} = 3\times10^{-5}$. How far does it coast when it stops swimming? Its density is close to that of water, so its mass is of order $\rho L^3$, and the drag is of order $\eta UL$. The deceleration is $\eta U/(\rho L^2)$, the motion lasts about $\rho L^2/\eta$, and the distance is about

$$
U\,\frac{\rho L^2}{\eta} = L\,\mathrm{Re} = 3\times10^{-11}\unit{m},
$$

less than the size of an atom. For such a creature, inertia hardly matters.

**Water and oil in a pipe.** In a pipe of $20\unit{mm}$, water exceeds $\mathrm{Re} = 2000$ as soon as its mean speed exceeds $0.10\unit{m/s}$, so ordinary water pipes are usually turbulent. An oil with $\nu = 1\times10^{-4}\unit{m^2/s}$ at $1\unit{m/s}$ has $\mathrm{Re} = 200$ and flows smoothly.

## Smooth and turbulent flow

In a pipe, flow at low Reynolds number is **laminar**: a thread of dye stays a thread. At high Reynolds number it is normally **turbulent**, with irregular eddies that mix the dye across the whole section. In ordinary pipes the change occurs from about $2000$ upwards. It is not a law of nature like a melting point. In very smooth pipes with a quiet entrance, laminar flow has been kept up to values many times higher. The threshold is different for other geometries too, and it changes with the definition of $L$.

Large $\mathrm{Re}$ does not make viscosity unimportant everywhere. The fluid still sticks to walls, so near a wall there must be a thin layer where the velocity rises from zero to about $U$. Let its thickness be $\delta$. In it, inertia $\rho U^2/L$ and friction $\eta U/\delta^2$ are comparable, and

$$
\delta \sim \sqrt{\frac{\nu L}{U}} = \frac{L}{\sqrt{\mathrm{Re}}} .
$$

This holds while the layer is laminar. For a plate $1\unit{m}$ long in a water stream of $0.1\unit{m/s}$, $\mathrm{Re} = 10^5$ and $\delta$ is of order $3\unit{mm}$.

## Checks

- **Dimensions.** $\rho UL/\eta$ is in $\mathrm{(kg\,m^{-3})(m\,s^{-1})(m)/(kg\,m^{-1}\,s^{-1})}$, a pure number, since $1\unit{Pa\,s} = 1\unit{kg\,m^{-1}\,s^{-1}}$.
- **Re to infinity.** The viscous term disappears and the [Euler equation](../ideal-fluids/euler-equation.md) is left, away from walls and wakes.
- **Re to zero.** Multiply the dimensionless equation by $\mathrm{Re}$: the left side goes to zero, and pressure and friction balance. (The natural unit of pressure is then $\eta U/L$, not $\rho U^2$.)

## Common mistakes and limits

- **Quoting a value without saying what $L$ and $U$ are.** Radius or diameter changes the number by a factor of 2.
- **Taking Re as the exact ratio of the forces.** It is an estimate of order of magnitude. In steady laminar flow in a long straight pipe every parcel moves at constant velocity, and the inertial term is *exactly zero* whatever the value of $\mathrm{Re}$. There the number tells us about the stability of the flow, not about the forces in it.
- **Treating it as a property of the fluid.** Water is at $\mathrm{Re} \sim 10^{-5}$ around a bacterium and above $10^9$ around a large ship.
- **Forgetting the other numbers.** With a free surface, gravity cannot be hidden in the pressure, and the *Froude number* $U/\sqrt{gL}$ must also match. At high speed the *Mach number* counts, and an imposed oscillation adds a ratio of times.

## Connections

The number carries the name of Osborne Reynolds, who studied the onset of turbulence in pipes in the late nineteenth century. It comes straight out of the [Navier-Stokes equations](navier-stokes-equations.md) once their units are removed. The limit of small $\mathrm{Re}$ is *Stokes flow*; at large $\mathrm{Re}$ the thin layer near a wall is the *boundary layer*, which controls *lift and drag*. What happens between smooth flow and full disorder is the subject of the *transition to turbulence*.
