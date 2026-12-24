---
id: fluid-dynamics/viscous-fluids/navier-stokes-equations
title: Navier-Stokes equations
summary: "The equations of motion of a viscous fluid, adding viscous stress to the Euler equation."
prerequisites: [fluid-dynamics/ideal-fluids/euler-equation]
tags: [fluid-dynamics, viscosity, equations-of-motion, stress, newtonian-fluid]
aliases: [equazioni di Navier-Stokes]
references:
  - title: "Navier–Stokes equations"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Navier%E2%80%93Stokes_equations"
    license: "CC-BY-SA-4.0"
    note: "Checked the dates of Navier and Stokes, the three assumptions on the stress, the limits of the Stokes hypothesis, viscosity as diffusion of momentum, and the Clay prize."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Stir a cup of tea and take the spoon out. After a while the tea is still again. The Euler equation cannot explain this: in an ideal fluid the layers slide over each other without friction, and the tea would turn for ever. In a real fluid each layer drags its neighbours along. The Navier-Stokes equations are the Euler equation with this drag included, and they describe most everyday flows, from honey on a spoon to the air around a car.

## The idea in words

Think of a stream whose upper layers move faster than the lower ones. A fast layer pulls the slower one below it forwards, and the slow one holds the fast one back. The friction between two layers is stronger when the speed changes more abruptly from one to the next.

Now take one layer and add up the pull from above and the drag from below. If the speed grows evenly with height, the two are equal and opposite and nothing happens to the layer. There is a net force only if the speed profile is *curved*. A layer that is slower than the average of its neighbours is pulled forwards, and one that is faster is held back. Viscosity evens out differences of velocity, much as conduction evens out differences of temperature.

## Friction in a simple shear flow

Let the fluid move along $x$ with a speed $v_x(y)$ that depends only on the height $y$. For many fluids, among them water, air and thin oils, the tangential force per unit area that the fluid above a horizontal surface exerts on the fluid below it is

$$
\tau = \eta\,\frac{\dd v_x}{\dd y} .
$$

This is **Newton's law of viscosity**. The coefficient $\eta$ is the **dynamic viscosity**, in $\mathrm{Pa\,s}$. At $20\,^\circ\mathrm{C}$ it is about $1.0\times10^{-3}\unit{Pa\,s}$ for water and $1.8\times10^{-5}\unit{Pa\,s}$ for air.

Take a box with horizontal faces of area $A$ at heights $y$ and $y + \dd y$. The fluid above pulls the top face with $\tau(y + \dd y)A$. By Newton's third law, the fluid below pulls the bottom face with $-\tau(y)A$. The sum, divided by the volume $A\,\dd y$, is the viscous force per unit volume:

$$
\frac{\tau(y + \dd y) - \tau(y)}{\dd y} \to \frac{\dd\tau}{\dd y} = \eta\,\frac{\dd^2v_x}{\dd y^2}
$$

if $\eta$ is uniform. The second derivative is the curvature of the profile, as expected.

![Left: a fluid flows over a wall at rest, faster with height. The fluid above pulls the box forwards, the fluid below holds it back; the backward stress is larger because the profile is steeper there, so the net viscous force on the box is backwards. Right: water at rest above a plate that starts to move at time zero with speed U. The motion spreads upwards by viscosity: slowly, and ever more slowly](../../../figures/fluid-dynamics/viscous-fluids/viscous-stress-and-momentum-diffusion.svg)

## Statement

For an **incompressible Newtonian** fluid of uniform density $\rho$ and uniform viscosity $\eta$, the **Navier-Stokes equations** are

$$
\rho\left[\frac{\partial\vec v}{\partial t} + (\vec v\cdot\nabla)\,\vec v\right] = -\nabla p + \eta\,\nabla^2\vec v + \rho\,\vec g, \qquad \nabla\cdot\vec v = 0 .
$$

Here $\vec v$ is the velocity in $\mathrm{m/s}$, $p$ the pressure in pascals and $\vec g$ the gravitational acceleration in $\mathrm{m/s^2}$. The left side is mass per unit volume times the acceleration of a parcel, as in the [Euler equation](../ideal-fluids/euler-equation.md). The new term contains the [Laplacian](../../geometry/vector-and-tensor-calculus/laplacian.md) of each Cartesian component of the velocity. Dividing by $\rho$ brings in the **kinematic viscosity**

$$
\nu = \frac{\eta}{\rho},
$$

in $\mathrm{m^2/s}$: about $1.0\times10^{-6}$ for water and $1.5\times10^{-5}$ for air. Water is the more viscous of the two, but air, being so light, is slowed more by its own friction.

## Derivation for a general flow

**Stress and force.** Let $\sigma_{ij}$ be the component along $i$ of the force per unit area on a surface with normal along $j$, exerted by the fluid on the side to which the normal points. On a box with sides $\dd x_1, \dd x_2, \dd x_3$, the two faces perpendicular to $j$ contribute the difference $\sigma_{ij}(x_j + \dd x_j) - \sigma_{ij}(x_j)$ times their area. Adding the three pairs, the force per unit volume along $i$ is

$$
f_i = \sum_j\frac{\partial\sigma_{ij}}{\partial x_j} .
$$

We split off the pressure, $\sigma_{ij} = -p\,\delta_{ij} + \tau_{ij}$, with $\delta_{ij}$ equal to 1 for $i = j$ and 0 otherwise. The first part gives $-\nabla p$. The second, $\tau_{ij}$, is the **viscous stress**.

**What the viscous stress can depend on.** Three assumptions define a Newtonian fluid.

1. Friction needs relative motion, so $\tau_{ij}$ depends not on $\vec v$ but on its derivatives $\partial v_i/\partial x_j$, all taken at the same point and time.
2. The dependence is linear.
3. The fluid is isotropic: it has no preferred direction of its own.

A fluid that turns like a solid has no friction either. For a rotation about $z$ at angular speed $\Omega$, $v_x = -\Omega y$ and $v_y = \Omega x$, so $\partial v_x/\partial y + \partial v_y/\partial x = 0$, although each derivative is different from zero. Only the symmetric combinations can therefore appear. The most general linear and isotropic expression built from them is

$$
\tau_{ij} = \eta\left(\frac{\partial v_i}{\partial x_j} + \frac{\partial v_j}{\partial x_i} - \frac23\,\delta_{ij}\,\nabla\cdot\vec v\right) + \zeta\,\delta_{ij}\,\nabla\cdot\vec v .
$$

The first bracket is written so that its diagonal terms add up to zero; it describes changes of shape. The second term resists changes of volume, and $\zeta$ is the **bulk viscosity**. In the shear flow above only $\partial v_x/\partial y$ is not zero, and $\tau_{xy} = \eta\,\dd v_x/\dd y$, as it should be.

**Taking the divergence.** With $\eta$ and $\zeta$ uniform,

$$
\sum_j\frac{\partial\tau_{ij}}{\partial x_j} = \eta\left[\nabla^2v_i + \frac{\partial}{\partial x_i}(\nabla\cdot\vec v) - \frac23\frac{\partial}{\partial x_i}(\nabla\cdot\vec v)\right] + \zeta\,\frac{\partial}{\partial x_i}(\nabla\cdot\vec v),
$$

where the second term comes from exchanging the order of the derivatives, $\sum_j\partial_j\partial_iv_j = \partial_i(\nabla\cdot\vec v)$. In vector form,

$$
\vec f_\text{visc} = \eta\,\nabla^2\vec v + \left(\zeta + \tfrac13\eta\right)\nabla(\nabla\cdot\vec v).
$$

This is the force for a compressible fluid. When $\nabla\cdot\vec v = 0$ only $\eta\,\nabla^2\vec v$ is left. Adding it to the pressure force and the weight in Newton's second law gives the equations stated above.

## The boundary condition: no slip

The new term contains second derivatives, one order more than the Euler equation, so one more condition is needed at a wall. Experiment supplies it: at ordinary scales, a viscous fluid *sticks* to a solid surface. At a wall,

$$
\vec v = \vec v_\text{wall},
$$

for the tangential components as well as the normal one. This is the **no-slip condition**. It holds however small $\eta$ is, and so a real fluid with very low viscosity still behaves differently from an ideal one close to a surface. At a free surface in contact with air, whose drag is usually negligible, the condition is instead that the tangential stress vanishes.

## Worked examples

**A film of water running down a wall.** A film of uniform thickness $h$ flows steadily down a vertical wall. Let $y$ be the distance from the wall and $v(y)$ the downward speed. Every parcel moves in a straight line at constant speed, so its acceleration is zero. The pressure is atmospheric throughout. What is left is

$$
0 = \eta\,\frac{\dd^2v}{\dd y^2} + \rho g .
$$

Integrating once, with no stress at the free surface $y = h$, gives $\eta\,\dd v/\dd y = \rho g(h - y)$. Integrating again, with $v(0) = 0$,

$$
v(y) = \frac{g}{\nu}\left(hy - \frac{y^2}{2}\right).
$$

For $h = 0.10\unit{mm}$ the speed at the surface is $gh^2/2\nu = 4.9\unit{cm/s}$, and the mean over the thickness, two thirds of it, is $3.3\unit{cm/s}$. The stress on the wall is $\rho gh = 0.98\unit{Pa}$, exactly the weight of the film per unit area: friction carries it all.

**How fast motion spreads.** Water is at rest above a large plate that suddenly starts to move along itself at speed $U$. The velocity is along the plate and depends only on the height $y$ and on $t$. Then the convective term vanishes, the pressure plays no part, and

$$
\frac{\partial v}{\partial t} = \nu\,\frac{\partial^2v}{\partial y^2} .
$$

This is the [heat equation](../../differential-equations/partial-differential-equations/heat-equation.md), with $\nu$ in place of the thermal diffusivity. The motion reaches a height of order $\sqrt{\nu t}$, which in water is $1\unit{mm}$ after one second and only $10\unit{mm}$ after a hundred. To diffuse across $L = 10\unit{cm}$ takes a time of order $L^2/\nu = 10^4\unit{s}$, almost three hours. Stirred tea stops much sooner, because the vessel's bottom and walls also set up slow secondary currents that carry the fluid to the thin layers where friction acts.

## Where the energy goes

Multiply the viscous force by the velocity to obtain its power per unit volume:

$$
\sum_{ij}v_i\frac{\partial\tau_{ij}}{\partial x_j} = \sum_{ij}\frac{\partial(v_i\tau_{ij})}{\partial x_j} - \sum_{ij}\tau_{ij}\frac{\partial v_i}{\partial x_j} .
$$

The first term on the right only passes energy from one place to another: integrated over a vessel with fixed walls it vanishes, since $\vec v = 0$ there. The second is a loss. For an incompressible fluid, using the symmetry of $\tau_{ij}$,

$$
\sum_{ij}\tau_{ij}\frac{\partial v_i}{\partial x_j} = \frac{\eta}{2}\sum_{ij}\left(\frac{\partial v_i}{\partial x_j} + \frac{\partial v_j}{\partial x_i}\right)^2 \ge 0 .
$$

This is the mechanical energy turned into heat per unit volume and time. It is never negative, provided $\eta > 0$: viscosity can only dissipate.

## Checks and limiting cases

- **Dimensions.** $\eta\,\nabla^2\vec v$ is in $\mathrm{(Pa\,s)(m\,s^{-1})/m^2 = Pa/m}$, the same as $\nabla p$.
- **No viscosity.** With $\eta = 0$ the Euler equation returns. The limit is subtle, however, because the no-slip condition is lost with the last term.
- **Fluid at rest, or moving uniformly.** All viscous terms vanish and the pressure is hydrostatic.
- **Solid rotation.** With $v_x = -\Omega y$, $v_y = \Omega x$ the second derivatives are zero: no friction, as assumed.

## Common mistakes and limits

- **Thinking that viscous force is proportional to velocity.** It depends on how the velocity *varies in space*. A uniform stream feels no friction, however fast it is.
- **Using $\eta\,\nabla^2\vec v$ when $\eta$ varies.** If the viscosity changes from place to place, for instance with temperature, it must stay inside the derivative.
- **Setting $\zeta = 0$ without thought.** This is the *Stokes hypothesis*. It is good for dilute monatomic gases and generally wrong for other fluids. In incompressible flow it makes no difference.
- **Applying the equations to every fluid.** Blood, paints and polymer solutions do not obey the linear law; they are *non-Newtonian*. In very rarefied gases, where molecules travel far between collisions, the description by smooth fields fails.
- **Believing that turbulence needs other equations.** Turbulent flow of an ordinary fluid is thought to be contained in these. It is hard to compute because of the nonlinear term and the range of scales, not because a force is missing.

## Connections

Claude-Louis Navier found the equations in 1822, and George Stokes put them on their modern footing between 1842 and 1850. Whether smooth initial data in three dimensions always give a solution that stays smooth is still unknown, and the Clay Mathematics Institute offers a million dollars for the answer.

The page completes the [Euler equation](../ideal-fluids/euler-equation.md) with friction, while the [continuity equation](../ideal-fluids/continuity-equation.md) is unchanged. In a few simple geometries the equations can be solved exactly, as in *Poiseuille and Couette flow*. Comparing the size of the convective term with that of the viscous term gives the *Reynolds number*, which says when friction dominates (*Stokes flow*) and when it is confined to a thin *boundary layer*.
