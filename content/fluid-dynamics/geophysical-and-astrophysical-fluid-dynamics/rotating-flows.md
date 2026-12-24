---
id: fluid-dynamics/geophysical-and-astrophysical-fluid-dynamics/rotating-flows
title: Rotating flows
summary: "Fluid motion in a rotating frame, with Rossby number, Taylor-Proudman rigidity and inertial waves."
prerequisites: [fluid-dynamics/geophysical-and-astrophysical-fluid-dynamics/coriolis-effect]
tags: [fluid-dynamics, rotating-frame, rossby-number, taylor-proudman-theorem, inertial-waves]
aliases: [flussi in rotazione, teorema di Taylor-Proudman, onde inerziali]
references:
  - title: "Taylor–Proudman theorem"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Taylor%E2%80%93Proudman_theorem"
    license: "CC-BY-SA-4.0"
    note: "Checked the statement and assumptions of the theorem (small Rossby number, no viscosity, constant density) and the description of Taylor columns."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Put a tank of water on a turntable, let it spin until the water turns with it, and drag a small puck slowly across the floor. One expects the water higher up to pay no attention. Instead the whole column of water above the puck, up to the surface, moves along with it, as if the puck were a tall post. Drops of dye do not spread into clouds but into vertical curtains. A fluid in rapid rotation has acquired a kind of stiffness along the axis of rotation. This page explains where the stiffness comes from, when to expect it, and which waves it carries.

## The idea in words

A fluid that turns like a rigid body looks at rest in the rotating frame, but it is full of vorticity: every parcel spins at the rate of the table. Imagine it threaded by vortex lines parallel to the axis, like the strings of a harp. A small motion that differs from one height to another would tilt or stretch these lines, and the Coriolis force reacts.

If we move slowly, the lines have time to respond as a whole and everything along a line moves together. If we shake the fluid, the lines spring back and overshoot, and the disturbance runs away as a wave. Rigid columns and waves are the slow and the fast side of the same elasticity.

## The equations and two numbers

We use the frame that turns with constant angular velocity $\vec\Omega$, along $z$, and call $\vec v$ the velocity in this frame. The fluid is incompressible, with uniform density $\rho$ and uniform kinematic viscosity $\nu$. The [Coriolis effect](coriolis-effect.md) page showed that gravity and the centrifugal force together are the gradient of a potential, $\vec g = -\nabla\Phi$, with $\Phi$ in $\mathrm{J/kg}$. With uniform density we can join it to the pressure $p$, by defining the **reduced pressure**

$$
P = p + \rho\,\Phi ,
$$

in pascals. For fluid at rest in the rotating frame $P$ is uniform. The equation of motion, with the viscous term added to the Euler equation, is

$$
\frac{\partial\vec v}{\partial t} + (\vec v\cdot\nabla)\vec v + 2\,\vec\Omega\times\vec v = -\frac1\rho\nabla P + \nu\nabla^2\vec v,\qquad \nabla\cdot\vec v = 0 .
$$

Let $U$ be a typical speed and $L$ the length over which the flow varies. The convective term is of order $U^2/L$, the viscous one $\nu U/L^2$ and the Coriolis term $2\Omega U$. Dividing the first two by the third gives

$$
Ro = \frac{U}{2\Omega L},\qquad Ek = \frac{\nu}{\Omega L^2} .
$$

The **Rossby number** $Ro$ compares inertia with rotation. (On a planet $2\Omega$ is replaced by $|f|$, which counts only the vertical part of $\vec\Omega$.) The **Ekman number** $Ek$ compares viscosity with rotation; the factor 2 is left out by convention, and some authors define it otherwise. A flow that varies over a time $T$ also has $\partial\vec v/\partial t$ of order $U/T$, small beside the Coriolis term if $2\Omega T \gg 1$.

## The Taylor-Proudman theorem

Assume that $Ro \ll 1$, that $Ek \ll 1$, and that the flow is steady or slow, $2\Omega T \gg 1$. Only two terms are left:

$$
2\,\vec\Omega\times\vec v = -\frac1\rho\nabla P .
$$

Take the [curl](../../geometry/vector-and-tensor-calculus/curl.md). The right side vanishes, because the curl of a gradient is zero and $\rho$ is uniform. For the left side, use the identity for a constant vector $\vec\Omega$,

$$
\nabla\times(\vec\Omega\times\vec v) = \vec\Omega\,(\nabla\cdot\vec v) - (\vec\Omega\cdot\nabla)\,\vec v .
$$

The first term is zero for an incompressible fluid. What remains is the **Taylor-Proudman theorem**:

$$
(\vec\Omega\cdot\nabla)\,\vec v = 0 \quad\Leftrightarrow\quad \frac{\partial\vec v}{\partial z} = 0 .
$$

*All three* components of the velocity are the same at every height along the axis. If somewhere on a vertical line there is a flat floor, on which $v_z = 0$, then $v_z = 0$ along the whole line. The motion is two-dimensional.

**The column.** Now move an obstacle of height less than the depth. At the floor the water must go round it. By the theorem it must also go round at every other height, and so it avoids an invisible cylinder that continues the obstacle upwards. This is a **Taylor column**.

![Left: a puck dragged slowly over the floor of a rotating tank, with the column of fluid above it. In the frame of the puck the water near the surface flows round the column although nothing solid is there; streamlines are drawn as in ideal plane flow. Right: directions in which inertial waves leave a small oscillating body, for three frequencies. The lower the frequency, the closer the beams are to the axis: the column is their slow limit](../../../figures/fluid-dynamics/geophysical-and-astrophysical-fluid-dynamics/taylor-column-and-inertial-beams.svg)

## Inertial waves

How does the water near the surface learn that a puck is moving below? To see it, keep the time derivative, but still assume small amplitude ($Ro \ll 1$) and negligible viscosity:

$$
\frac{\partial\vec v}{\partial t} + 2\,\vec\Omega\times\vec v = -\frac1\rho\nabla P .
$$

Take the curl as before. With the vorticity $\vec\zeta = \nabla\times\vec v$,

$$
\frac{\partial\vec\zeta}{\partial t} = 2\,(\vec\Omega\cdot\nabla)\,\vec v .
$$

Take the curl again. Since $\nabla\cdot\vec v = 0$, $\nabla\times\vec\zeta = -\nabla^2\vec v$, so

$$
-\frac{\partial}{\partial t}\nabla^2\vec v = 2\,(\vec\Omega\cdot\nabla)\,\vec\zeta .
$$

Differentiate with respect to time and insert the previous equation on the right:

$$
\frac{\partial^2}{\partial t^2}\nabla^2\vec v + 4\,(\vec\Omega\cdot\nabla)^2\,\vec v = 0 .
$$

For a plane wave $\vec v \propto e^{i(\vec k\cdot\vec r - \omega t)}$, $\nabla$ becomes $i\vec k$ and $\partial/\partial t$ becomes $-i\omega$. The equation gives $\omega^2k^2 = 4(\vec\Omega\cdot\vec k)^2$, that is

$$
\omega = 2\Omega\,|\cos\theta| ,
$$

where $\theta$ is the angle between the wavevector and the axis. These are **inertial waves**. They have unusual properties.

- **The frequency depends on the direction and not on the wavelength**, and never exceeds $2\Omega$. A body that oscillates faster than this sends out no waves of this kind.
- **Parcels move in circles.** From $\nabla\cdot\vec v = 0$, $\vec k\cdot\vec v = 0$, so the motion is at right angles to $\vec k$. There the two components are a quarter of a period out of step, and the speed is constant. For $\theta = 0$ these are the inertial circles of the previous page.
- **Energy travels at right angles to $\vec k$.** Let $\Omega_z > 0$ and take the wave with $k_z > 0$, so $\omega = 2\Omega k_z/k$. The group velocity is

$$
\vec c_\text{g} = \nabla_{\vec k}\,\omega = \frac{2\Omega}{k}\left(\uK - \cos\theta\,\vers k\right),\qquad |\vec c_\text{g}| = \frac{2\Omega\sin\theta}{k} .
$$

Its product with $\vers k$ is $\cos\theta - \cos\theta = 0$. The wave energy therefore leaves a source along lines at the angle $\beta = 90^\circ - \theta$ from the axis, with $\sin\beta = \omega/2\Omega$.

**Back to the column.** When $\omega \to 0$, $\beta \to 0$: very slow disturbances travel exactly along the axis, up and down, with speed $2\Omega/k$. The puck sends such waves, and they set the water above it in motion. The column takes at least the time $Hk/2\Omega$ to grow to a height $H$. The theorem assumes that this has already happened.

## Close to the walls: Ekman layers

Near a solid floor the velocity must fall to zero, so $\partial\vec v/\partial z = 0$ fails. In a thin layer of thickness $\delta$ viscosity is as strong as the Coriolis force: $\nu U/\delta^2 \sim \Omega U$, and

$$
\delta \sim \sqrt{\nu/\Omega} .
$$

In this **Ekman layer** the fluid is slower, the Coriolis force on it is weaker, and the pressure gradient imposed from above pushes some fluid towards low pressure. This small sideways flow matters far beyond the layer: it draws fluid from the interior or pushes fluid into it, stretching or shortening the columns. When the speed of a turntable is changed slightly, the water of depth $H$ adapts in a time of order $H/\delta$ divided by $\Omega$, that is $H/\sqrt{\nu\Omega}$, much sooner than the time $H^2/\nu$ for diffusion alone.

## Worked examples

**The tank.** Let $\Omega = 1.0\unit{rad/s}$ (9.5 turns a minute), depth $H = 0.30\unit{m}$ and a puck of radius $L = 5.0\unit{cm}$ towed at $U = 1.0\unit{mm/s}$. For water $\nu = 1.0\times10^{-6}\unit{m^2/s}$.

- $Ro = 10^{-3}/(2\times1.0\times0.050) = 0.010$ and $Ek = 10^{-6}/(1.0\times0.050^2) = 4\times10^{-4}$: the theorem applies.
- With $k \approx \pi/L = 63\unit{rad/m}$, slow waves climb at $2\Omega/k = 3.2\unit{cm/s}$ and reach the surface in about $9\unit{s}$. In that time the puck has moved $9\unit{mm}$, much less than its size.
- $\delta \approx 1.0\unit{mm}$. After a small change of speed the water adapts in about $0.30/10^{-3}\unit{s} = 5$ minutes. Diffusion alone would need about 25 hours.

Towed at $10\unit{cm/s}$ the puck has $Ro = 1$ and there is no column.

**A wave.** In the same tank a body oscillates with $\omega = 1.0\unit{rad/s}$. Then $\cos\theta = 0.5$ and $\theta = 60^\circ$, so the beams leave at $30^\circ$ from the axis. For a wavelength of $10\unit{cm}$ the crests move at $\omega/k = 1.6\unit{cm/s}$ and the energy at $2\Omega\sin\theta/k = 2.8\unit{cm/s}$.

**The core of the Earth.** Take a molten iron layer $L = 2.3\times10^6\unit{m}$ thick, with assumed values $U = 5\times10^{-4}\unit{m/s}$ and $\nu = 10^{-6}\unit{m^2/s}$. Then $Ro \approx 1.5\times10^{-6}$ and $Ek \approx 3\times10^{-15}$. Rotation dominates, and one expects structures elongated along the axis. The magnetic force, however, is not negligible there and can break the theorem.

## Checks and limiting cases

- **Dimensions.** $\Omega/k$ is in $\mathrm{s^{-1}\,m = m/s}$ and $\sqrt{\nu/\Omega}$ in $\mathrm{\sqrt{m^2} = m}$.
- **No rotation.** For $\Omega \to 0$, $\omega \to 0$: the waves disappear, since nothing pulls parcels back.
- **Vertical wavevector.** For $\theta = 0$, $\omega = 2\Omega$, the frequency $|f|$ of inertial oscillations at the pole.
- **Finite amplitude.** For a single plane wave $(\vec v\cdot\nabla)\vec v = i(\vec v\cdot\vec k)\vec v = 0$, so it solves the full equations without viscosity at any amplitude. The sum of two waves in general does not.

## Common mistakes and limits

- **Applying the theorem without its assumptions.** It needs uniform density, slow and weak relative motion, and small viscosity. In the ocean and the atmosphere differences of density let the velocity change with height.
- **Judging by the speed of rotation alone.** What counts is $U/(2\Omega L)$. The Earth turns once a day, yet its rotation controls weather systems, because they are so large.
- **Thinking that the column is glued to the puck by friction.** Pressure and Coriolis forces guide the flow. Viscosity in fact blurs the edges.
- **Confusing inertial with internal gravity waves.** Both have frequencies that depend on direction only, but here the restoring force is the Coriolis force, and slow waves go *along* the axis. In a layered fluid without rotation slow waves spread almost horizontally.

## Connections

The page builds on the [Coriolis effect](coriolis-effect.md), with viscosity as in the *Navier-Stokes equations*. The balance between Coriolis force and pressure gradient, used here to derive the theorem, becomes a tool for computing winds and currents in *geostrophic balance*, where differences of density are included. The waves are the analogue for rotation of the internal waves found in *stratification*, and in real oceans the two act together. The same stiffness shapes flow in planetary cores and in rapidly rotating stars.
