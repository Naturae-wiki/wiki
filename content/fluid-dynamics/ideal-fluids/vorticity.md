---
id: fluid-dynamics/ideal-fluids/vorticity
title: Vorticity
summary: "The curl of the velocity field, measuring the local rotation of fluid elements."
prerequisites: [fluid-dynamics/ideal-fluids/euler-equation]
tags: [fluid-dynamics, vorticity, circulation, vortices, ideal-fluid]
aliases: [vorticità, vettore vorticoso]
references:
  - title: "Potential flow"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Potential_flow"
    license: "CC-BY-SA-4.0"
    note: "Checked that irrotational flow has zero circulation round contours in a simply connected region, that it need not vanish otherwise, and that vorticity matters in wakes and boundary layers."
  - title: "Vorticity"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Vorticity"
    license: "CC-BY-SA-4.0"
    note: "Checked the definition, the factor 2 to the angular velocity, vorticity in shear and free-vortex flow, constant strength along a vortex tube, and diffusion by viscosity."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Drop a small float with four arms, like a plus sign, into a river. It is carried downstream, and it may also turn as it goes. The turning is what vorticity measures. It is a local property: it tells whether the piece of fluid at a point is spinning about itself, not whether it is going round something else. A flow can run in perfect circles with no vorticity, and a flow along straight lines can be full of it.

## The idea in words

A small piece of fluid can do three things as it moves: travel, change shape, and turn. The Moon always shows the Earth the same face, so it turns once on itself in each orbit. A cabin on a Ferris wheel also goes round in a circle, but it stays upright: it travels without turning. Fluid parcels moving in circles can behave like the Moon, like the cabin, or turn at some other rate. Vorticity tells the cases apart.

## Definition

Let $\vec v(\vec r, t)$ be the velocity field in $\mathrm{m/s}$. The **vorticity** is its [curl](../../geometry/vector-and-tensor-calculus/curl.md),

$$
\vec\omega = \nabla\times\vec v,
$$

in $\mathrm{s^{-1}}$. In Cartesian components,

$$
\omega_x = \frac{\partial v_z}{\partial y} - \frac{\partial v_y}{\partial z},\qquad
\omega_y = \frac{\partial v_x}{\partial z} - \frac{\partial v_z}{\partial x},\qquad
\omega_z = \frac{\partial v_y}{\partial x} - \frac{\partial v_x}{\partial y}.
$$

In a plane flow, with $v_z = 0$ and nothing depending on $z$, only $\omega_z$ can differ from zero. A flow, or a region of it, with $\vec\omega = 0$ is called **irrotational**. On this page $\vec\omega$ always means vorticity, and an angular velocity is written $\Omega$.

## Why it is twice the angular velocity

Mark two short perpendicular segments in the fluid at one instant, one of length $\dd x$ along $x$ and one of length $\dd y$ along $y$, starting at the same point $P$. After a time $\dd t$, the far end of the first has moved up, relative to $P$, by

$$
\left[v_y(x + \dd x) - v_y(x)\right]\dd t = \frac{\partial v_y}{\partial x}\,\dd x\,\dd t .
$$

Divided by its length, this is the small angle through which the segment has turned anticlockwise. Its angular velocity is therefore $\partial v_y/\partial x$. The far end of the second segment has moved to the *right* by $(\partial v_x/\partial y)\,\dd y\,\dd t$, which is a clockwise turn, so its angular velocity is $-\partial v_x/\partial y$.

The two segments in general turn at different rates, because the element is also being deformed. The average of the two is

$$
\frac12\left(\frac{\partial v_y}{\partial x} - \frac{\partial v_x}{\partial y}\right) = \frac{\omega_z}{2} .
$$

The average is the same for any pair of perpendicular segments through $P$, because the curl is a vector and its component along $z$ does not change when the $x$ and $y$ axes are turned. So **a fluid element turns with angular velocity** $\tfrac12\vec\omega$. The float with four arms, if it is small enough and follows the fluid, shows this average directly.

## Three flows to remember

**Solid rotation.** With $v_x = -\Omega y$ and $v_y = \Omega x$, the vorticity is $\omega_z = \Omega + \Omega = 2\Omega$, the same everywhere. Every parcel turns on itself at the rate at which it goes round, like the Moon.

**Shear flow.** With $v_x = ky$ and $v_y = 0$, the vorticity is $\omega_z = -k$. The streamlines are straight and parallel, and yet a float turns clockwise at the rate $k/2$, because the fluid above it is faster than the fluid below. Flow close to a wall is of this kind.

**The free vortex.** Let the fluid move in circles with speed

$$
v_\theta = \frac{\Gamma}{2\pi r},
$$

faster towards the centre, where $\Gamma$ is a constant in $\mathrm{m^2/s}$. In plane polar coordinates, for a flow with only $v_\theta(r)$, the curl is $\omega_z = \tfrac1r\,\dd(r v_\theta)/\dd r$. Here $r v_\theta$ is constant and $\omega_z = 0$ for every $r > 0$. An arm of the float along the circle turns forwards with the flow, while an arm along the radius turns backwards, because its inner end is carried along faster. The two cancel, and the float keeps its orientation like the cabin of the Ferris wheel.

![Three flows, each with a small four-armed float at equal time intervals; the dot marks one arm. In solid rotation the float turns once per orbit. In a shear flow it moves in a straight line and turns clockwise. In a free vortex it goes round the centre and always points the same way](../../../figures/fluid-dynamics/ideal-fluids/vorticity-floats.svg)

## Circulation and vortex tubes

The global partner of vorticity is the **circulation** around a closed curve $C$,

$$
\Gamma = \oint_C\vec v\cdot\dd\vec\ell,
$$

in $\mathrm{m^2/s}$. By [Stokes' theorem](../../geometry/vector-and-tensor-calculus/stokes-theorem.md), if $S$ is a surface with edge $C$ lying entirely in the fluid, where the velocity is smooth, and its normal $\vers n$ is related to the sense of $C$ by the right-hand rule,

$$
\Gamma = \int_S\vec\omega\cdot\vers n\,\dd A .
$$

Circulation is the flux of vorticity. For the free vortex, a circle of radius $r$ gives $\oint v_\theta\,\dd\ell = 2\pi r\,\Gamma/2\pi r = \Gamma$ for every $r$, even though the vorticity vanishes at every point off the axis. All of it is concentrated on the axis, where the formula breaks down. A loop that does not go round the axis has zero circulation.

A **vortex line** is a line everywhere tangent to $\vec\omega$, and a **vortex tube** is the surface formed by all the vortex lines through a closed curve. The divergence of a curl is always zero, $\nabla\cdot\vec\omega = 0$. Apply the divergence theorem to a piece of tube between two sections. No flux crosses the sides, so the flux through both sections is the same. At any one instant, the circulation around a tube does not vary along it: where the tube is narrow, the vorticity is strong. It follows that a vortex tube cannot simply end inside the fluid.

Finally, let two layers slide over each other, with speeds $v_1$ below and $v_2$ above a thin transition zone. A narrow rectangular loop of length $\ell$ around the zone has a circulation of magnitude $|v_1 - v_2|\,\ell$, however thin the zone is. In the limit it becomes a **vortex sheet**.

## How vorticity changes in time

Start from the [Euler equation](euler-equation.md) in the form that contains the curl, for a fluid of uniform density:

$$
\frac{\partial\vec v}{\partial t} + \nabla\left(\frac{v^2}{2}\right) - \vec v\times\vec\omega = -\nabla\left(\frac p\rho + gz\right).
$$

Take the curl of both sides. The curl of a gradient is zero, so pressure and gravity disappear:

$$
\frac{\partial\vec\omega}{\partial t} = \nabla\times(\vec v\times\vec\omega).
$$

Now expand the right side with the identity

$$
\nabla\times(\vec v\times\vec\omega) = \vec v\,(\nabla\cdot\vec\omega) - \vec\omega\,(\nabla\cdot\vec v) + (\vec\omega\cdot\nabla)\vec v - (\vec v\cdot\nabla)\vec\omega .
$$

The first term is zero because $\vec\omega$ is a curl, and the second because the flow is incompressible. Moving the last one to the left gives the **vorticity equation**

$$
\frac{\mathrm{D}\vec\omega}{\mathrm{D}t} = (\vec\omega\cdot\nabla)\,\vec v .
$$

Three consequences follow.

- **Plane flow.** $\vec\omega$ is along $z$ and $\vec v$ does not depend on $z$, so the right side is zero. Each parcel keeps its vorticity for ever.
- **Irrotational parcels stay so.** If $\vec\omega = 0$ on a parcel at one time, the equation, which is linear in $\vec\omega$, keeps it zero, as long as the velocity is smooth. An ideal fluid of uniform density set in motion from rest is irrotational.
- **Stretching strengthens.** Let a vortex tube along $z$ be pulled out by a flow with $v_z = \alpha z$. The equation gives $\mathrm{D}\omega_z/\mathrm{D}t = \alpha\,\omega_z$. The length $L$ of a piece of tube also obeys $\dd L/\dd t = \alpha L$, so $\omega_z/L$ is constant. Double the length, and the vorticity doubles. This is the skater who pulls in the arms.

## Worked examples

**A model of a tornado.** Suppose that air turns like a solid within a radius $R = 50\unit{m}$ and like a free vortex outside, with greatest speed $V = 50\unit{m/s}$ at $R$. This is the *Rankine vortex*. The circulation outside the core is $\Gamma = 2\pi RV = 1.57\times10^4\unit{m^2/s}$. The vorticity in the core is $2V/R = 2.0\unit{s^{-1}}$. At $200\unit{m}$ from the axis the speed is $VR/r = 12.5\unit{m/s}$.

How low is the pressure on the axis? Take $\rho = 1.2\unit{kg/m^3}$, uniform. In both regions the acceleration towards the axis requires $\dd p/\dd r = \rho v_\theta^2/r$ at fixed height. Far away the air is at rest at pressure $p_\infty$, so

$$
p_\infty - p_\text{axis} = \rho\int_0^R\frac{V^2r}{R^2}\,\dd r + \rho\int_R^\infty\frac{V^2R^2}{r^3}\,\dd r = \tfrac12\rho V^2 + \tfrac12\rho V^2 = \rho V^2 = 3.0\unit{kPa}.
$$

Half of the drop occurs in the core and half outside.

**A stretched eddy.** An eddy in water is a column $5\unit{cm}$ long that turns once in ten seconds. An outflow below stretches it to $20\unit{cm}$. The vorticity grows by a factor of 4, so the column now turns once every $2.5\unit{s}$. Its volume is unchanged, so its radius is halved.

## Checks

- **Dimensions.** $\partial v/\partial x$ is in $\mathrm{(m/s)/m = s^{-1}}$; vorticity times area is in $\mathrm{m^2/s}$, like $\Gamma$.
- **Uniform flow** has zero vorticity, and adding a uniform velocity to any flow does not change $\vec\omega$.
- **Rotating frame.** Seen from a frame that turns at angular velocity $\vec\Omega$, the vorticity is less by $2\vec\Omega$. Air at rest relative to the Earth has, for a non-rotating observer, a vorticity of $1.46\times10^{-4}\unit{s^{-1}}$ parallel to the Earth's axis.

## Common mistakes and limits

- **Confusing vorticity with curved streamlines.** The figure shows both ways in which this fails.
- **Forgetting the factor of 2** between vorticity and angular velocity.
- **Applying Stokes' theorem across a hole.** Around a solid cylinder, or around the axis of a free vortex, the circulation can differ from zero even if the flow is irrotational at every point of the fluid.
- **Forgetting the assumptions of the vorticity equation.** If the density is not uniform, the curl of the pressure term leaves $\nabla\rho\times\nabla p/\rho^2$. It vanishes when surfaces of equal density and equal pressure coincide, and otherwise *creates* vorticity, as in a sea breeze.
- **Forgetting viscosity.** In a real fluid, vorticity also spreads by diffusion, and it is produced at solid walls, where the fluid sticks. This is why wakes and boundary layers are full of it even when the oncoming stream has none.

## Connections

The page rests on the [Euler equation](euler-equation.md), whose curl it studies. *Kelvin's and Helmholtz's theorems* restate the vorticity equation in terms of circulation: vortex lines move with an ideal fluid as if they were painted on it. Where vorticity vanishes, the velocity is a gradient, and we enter *potential flow*. The vortex sheet is the starting point of the *Kelvin-Helmholtz instability*, and the stretching of vortex tubes is one of the main processes at work in turbulence.
