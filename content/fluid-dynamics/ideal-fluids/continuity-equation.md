---
id: fluid-dynamics/ideal-fluids/continuity-equation
title: Continuity equation
summary: "The local statement of mass conservation in a flowing fluid, linking density change to the flux of mass."
prerequisites: [fluid-dynamics/fluid-statics/pressure]
tags: [fluid-dynamics, conservation-laws, mass-conservation, incompressible-flow, flow-rate]
aliases: [equazione di continuità, legge di Leonardo]
references:
  - title: Continuity equation
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Continuity_equation
    license: CC-BY-SA-4.0
    note: Checked the integral and differential forms, the fluid case with mass flux density times velocity, the role of sources and sinks, and the zero divergence of an incompressible flow.
  - title: Incompressible flow
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Incompressible_flow
    license: CC-BY-SA-4.0
    note: Checked the form with the material derivative, the difference between incompressible flow and uniform density, and the usual limit of Mach number 0.3.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Put your thumb over the end of a garden hose and the water shoots out faster. The thumb only makes the opening smaller. As long as the tap keeps delivering the same amount of water each second, that same amount must leave through the smaller opening, and it can do so only by moving faster. The continuity equation is this piece of bookkeeping written for every point of a fluid: mass is neither created nor destroyed, so if the density at a place changes, mass must have flowed in or out.

## The idea in words

Imagine a small wire cage held still in a stream. Fluid passes freely through its sides. If more mass enters per second than leaves, mass piles up inside and the density there grows; if more leaves than enters, the density falls; if the two balance, it stays the same. There is no fourth possibility, because fluid does not appear from nothing.

This is a statement about *where the mass goes*, not about *why it moves*. It says nothing of forces, and it holds for water, air, honey or interstellar gas, with or without friction.

## Statement

Describe the fluid by two fields: the density $\rho(\vec r, t)$, in $\mathrm{kg/m^3}$, and the velocity $\vec v(\vec r, t)$, in $\mathrm{m/s}$, of the fluid that is at the point $\vec r$ at time $t$. Mass conservation is expressed by the **continuity equation**

$$
\frac{\partial\rho}{\partial t} + \nabla\cdot(\rho\,\vec v) = 0 .
$$

The vector $\vec j = \rho\,\vec v$ is the **mass flux density**, in $\mathrm{kg\,m^{-2}\,s^{-1}}$: the mass that crosses a unit area perpendicular to the flow in unit time. Its [divergence](../../geometry/vector-and-tensor-calculus/divergence.md) is the net outflow of mass per unit volume and unit time.

## Derivation

**Mass through a surface.** Consider a small flat surface of area $\dd A$ with unit normal $\vers n$. During $\dd t$, the fluid that crosses it is what was in the slanted cylinder with base $\dd A$ and side $\vec v\,\dd t$. The height of the cylinder is $\vec v\cdot\vers n\,\dd t$, so its volume is $\vec v\cdot\vers n\,\dd t\,\dd A$, and the mass crossing per unit time is $\rho\,\vec v\cdot\vers n\,\dd A$. It is positive if the fluid goes to the side towards which $\vers n$ points.

**Balance for a fixed volume.** Take any volume $V$ fixed in space, with closed boundary $S$ and outward normal $\vers n$. The mass inside changes only through what crosses $S$:

$$
\frac{\dd}{\dd t}\int_V \rho\,\dd V = -\oint_S \rho\,\vec v\cdot\vers n\,\dd A .
$$

The minus sign is there because an outward flux reduces the mass inside. This is the **integral form**.

**From the volume to the point.** Since $V$ does not move, the time derivative can be taken inside the integral, where it becomes $\partial\rho/\partial t$. The [divergence theorem](../../geometry/vector-and-tensor-calculus/divergence-theorem.md) changes the surface integral into a volume integral:

$$
\int_V\left[\frac{\partial\rho}{\partial t} + \nabla\cdot(\rho\,\vec v)\right]\dd V = 0 .
$$

This is true for *every* volume $V$. If the bracket were positive at some point, by continuity it would be positive in a small ball around it, and the integral over that ball would not vanish. The same goes for a negative value. So the bracket is zero everywhere, which is the continuity equation.

## Following the fluid

The product rule gives $\nabla\cdot(\rho\,\vec v) = \vec v\cdot\nabla\rho + \rho\,\nabla\cdot\vec v$, so that

$$
\frac{\mathrm{D}\rho}{\mathrm{D}t} = \frac{\partial\rho}{\partial t} + \vec v\cdot\nabla\rho = -\rho\,\nabla\cdot\vec v .
$$

The combination $\mathrm{D}\rho/\mathrm{D}t$ is the **material derivative**, the rate of change of density seen by an observer carried along by the fluid: the density changes both because time passes and because the observer moves to places where $\rho$ is different. (See [Lagrangian and Eulerian descriptions](../../continuum-mechanics/continuum-kinematics/lagrangian-and-eulerian-descriptions.md).) A parcel of fluid keeps its mass, so its density falls exactly as its volume grows, and $\nabla\cdot\vec v$ *is* the rate of growth per unit volume.

**Incompressible flow.** If each parcel keeps its density as it moves, $\mathrm{D}\rho/\mathrm{D}t = 0$ and therefore

$$
\nabla\cdot\vec v = 0 .
$$

This is an excellent approximation for liquids. It also works for gases in steady flow that is slow compared with sound, if they are not strongly heated or cooled on the way; the usual limit is a Mach number (speed divided by the speed of sound) of about $0.3$. The density need not be the same *everywhere*: with fresh water lying over salt water, each parcel can keep its own density.

## Steady flow in a pipe

In a **steady** flow nothing changes in time at a fixed point, so $\partial\rho/\partial t = 0$. Take as $V$ the part of a pipe between a section of area $A_1$ and one of area $A_2$. No fluid crosses the wall, so the integral form leaves only the two ends:

$$
\rho_1 A_1 v_1 = \rho_2 A_2 v_2 ,
$$

where $v$ is the mean speed over the section, and the density is taken as uniform across it. The quantity $\dot m = \rho A v$, in $\mathrm{kg/s}$, is the **mass flow rate**. If the density is also the same at both sections, it cancels:

$$
A_1 v_1 = A_2 v_2 = Q ,
$$

with $Q$ the **volume flow rate**, in $\mathrm{m^3/s}$. The same holds for a *stream tube*, an imaginary tube whose sides are everywhere parallel to the velocity: nothing crosses its sides either. Where the tube narrows, a flow of uniform density is faster.

![Top: a pipe that narrows to half its diameter, with steady incompressible flow from left to right. The shaded slugs entered at equal time intervals and all have the same volume, so they become four times longer in the narrow part. Bottom: the mean speed along the pipe, which rises from the inlet value to four times as much because the area falls to a quarter](../../../figures/fluid-dynamics/ideal-fluids/converging-pipe-continuity.svg)

## Worked examples

**A garden hose.** A hose of inner diameter $19\unit{mm}$ delivers $18\unit{L/min} = 3.0\times10^{-4}\unit{m^3/s}$ and ends in a nozzle of diameter $6\unit{mm}$. The areas are $A = \pi d^2/4 = 2.84\times10^{-4}\unit{m^2}$ and $2.83\times10^{-5}\unit{m^2}$, so

$$
v_1 = \frac{Q}{A_1} = 1.06\unit{m/s},\qquad v_2 = \frac{Q}{A_2} = 10.6\unit{m/s}.
$$

The ratio of speeds is $(19/6)^2 = 10.0$: the square of the ratio of diameters, not the ratio itself.

**Air heated in a duct.** Air enters a duct of constant section at $15\,^\circ\mathrm{C}$ and $5.0\unit{m/s}$, and leaves at $80\,^\circ\mathrm{C}$, at nearly the same pressure. For an ideal gas at fixed pressure $\rho \propto 1/T$, with $T$ the absolute temperature. With $A_1 = A_2$,

$$
v_2 = v_1\,\frac{\rho_1}{\rho_2} = 5.0\unit{m/s}\times\frac{353\unit{K}}{288\unit{K}} = 6.1\unit{m/s}.
$$

The duct does not narrow, yet the air speeds up. Mass flow is conserved; volume flow is not.

**A gas expanding uniformly.** Let $\vec v = a\,\vec r$, with constant $a$ in $\mathrm{s^{-1}}$: every parcel moves away from the origin at a speed proportional to its distance. Then $\nabla\cdot\vec v = 3a$. If the density is uniform, $\nabla\rho = 0$ and the equation reduces to $\dd\rho/\dd t = -3a\rho$, so $\rho = \rho_0 e^{-3at}$. Check: distances grow as $e^{at}$, so volumes grow as $e^{3at}$, and the mass, density times volume, stays constant.

## Checks

- **Dimensions.** $\partial\rho/\partial t$ is in $\mathrm{kg\,m^{-3}\,s^{-1}}$; $\nabla\cdot(\rho\,\vec v)$ is in $\mathrm{(kg\,m^{-3})(m\,s^{-1})/m}$, the same.
- **Fluid at rest.** With $\vec v = 0$ the density at each point is constant in time.
- **Isolated fluid.** If nothing crosses the boundary of $V$, the integral form says that the total mass is constant.
- **Uniform pipe, uniform density.** $A_1 = A_2$ gives $v_1 = v_2$. Friction cannot make water slow down along a full pipe of constant section; it lowers the [pressure](../fluid-statics/pressure.md) along the pipe instead.

## Common mistakes

- **Using $A_1v_1 = A_2v_2$ for any flow.** It needs equal density at the two sections, and a flow that is steady or incompressible. For gases with large changes of temperature or pressure, in steady flow, use $\rho A v$.
- **Reading $\nabla\cdot\vec v = 0$ as "$\vec v$ is constant".** In the pipe of the figure the velocity grows along the axis while the fluid also moves in towards the axis; the two contributions to the divergence cancel.
- **Confusing steady with incompressible.** Steady means $\partial/\partial t = 0$ at fixed points. Incompressible means that each parcel keeps its density. Either can hold without the other.
- **Taking continuity as the cause of the acceleration.** It fixes how fast the fluid must go, but the force that speeds it up is a difference of pressure, which needs an equation of motion.
- **Forgetting sources.** If mass is injected inside the region, or if $\rho$ stands for the density of one chemical species that reacts, a source term appears on the right side.

## Connections

One scalar equation cannot determine both $\rho$ and the three components of $\vec v$. The missing information is Newton's second law for a fluid, the *Euler equation*, together with a relation between [pressure](../fluid-statics/pressure.md) and density. Combined along a streamline, continuity and *Bernoulli's equation* explain how a flow meter with a narrowed throat works. The same mathematical form expresses every local conservation law: replace mass by [electric charge](../../electromagnetism/electrostatics-in-vacuum/electric-charge.md) and $\rho\,\vec v$ by the current density, and the equation is that of charge conservation.
