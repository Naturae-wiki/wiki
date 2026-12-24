---
id: fluid-dynamics/complex-fluids-and-microfluidics/non-newtonian-fluids
title: Non-Newtonian fluids
summary: "Fluids whose viscosity depends on the rate of deformation or its history, such as polymer solutions and suspensions."
prerequisites: [fluid-dynamics/viscous-fluids/navier-stokes-equations]
tags: [fluid-dynamics, non-newtonian-fluids, viscosity, shear-thinning, complex-fluids]
aliases: [fluidi non newtoniani]
references:
  - title: "Herschel–Bulkley fluid"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Herschel%E2%80%93Bulkley_fluid"
    license: "CC-BY-SA-4.0"
    note: "Checked the meaning of the flow index (below 1 thinning, above 1 thickening), the consistency index and the yield stress."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Turn a bottle of ketchup upside down and nothing happens. Shake it, and too much comes out. Good paint runs easily under the brush, but a moment later it stays on the wall without dripping. A thick mixture of cornstarch and water can be stirred slowly with a finger and feels almost solid when struck. For water, oil or air one number, the viscosity, tells us how the fluid resists. For these materials the resistance depends on how fast they are deformed, and sometimes on what was done to them before. They are the non-Newtonian fluids.

## The idea in words

Water molecules are tiny and rearrange in about a millionth of a millionth of a second. No ordinary flow is fast enough to disturb their arrangement, and so the friction is simply proportional to the rate of shearing.

A complex fluid contains something larger: long polymer chains, droplets, grains, blood cells. These structures take a noticeable time to recover their equilibrium shape or arrangement, from milliseconds to minutes. If the flow deforms them faster than they can recover, it finds a changed material. Chains that were tangled coils become stretched and aligned, clusters break up, grains are pushed into contact. The flow changes the fluid, and the changed fluid alters the flow.

## Definition

Let the fluid move along $x$ with speed $v_x(y)$. The **shear rate** is

$$
\dot\gamma = \frac{\dd v_x}{\dd y},
$$

in $\mathrm{s^{-1}}$. It is the ratio between the sliding speed of two layers and their distance. Let $\tau$ be the shear stress, in pascals. A fluid is **Newtonian** if $\tau = \eta\dot\gamma$ with $\eta$ independent of $\dot\gamma$ and of time, as assumed in the [Navier-Stokes equations](../viscous-fluids/navier-stokes-equations.md) (and if shearing produces no other stresses). A fluid that does not behave in this way is **non-Newtonian**. We can still define an **apparent viscosity**

$$
\eta(\dot\gamma) = \frac{\tau}{\dot\gamma} ,
$$

in $\mathrm{Pa\,s}$, but now it is a function. The graph of $\tau$ against $\dot\gamma$ in steady flow is the **flow curve**. The main kinds of behaviour are these.

- **Shear-thinning** (or *pseudoplastic*): $\eta$ falls as $\dot\gamma$ grows. Polymer solutions and melts, blood, many paints.
- **Shear-thickening** (or *dilatant*): $\eta$ rises. Dense suspensions such as cornstarch in water, over a certain range of rates.
- **Yield stress**: no flow at all, or none that can be noticed, below a stress $\tau_\text{y}$. Toothpaste, mayonnaise, fresh concrete.
- **Dependence on time**: at a constant shear rate the viscosity falls slowly, and recovers at rest (*thixotropy*). More rarely it rises.
- **Viscoelasticity**: the fluid stores part of the deformation as a spring does, and gives it back.

One material can belong to several groups. Paint is shear-thinning, thixotropic and has a small yield stress.

![Left: shear stress against shear rate for four kinds of fluid, in arbitrary units. The apparent viscosity at a point is the slope of the straight line from the origin to that point, not the slope of the curve. Right: speed profiles of three power-law fluids in a pipe with the same flow rate. A shear-thinning fluid moves almost as a block in the middle, with the shearing concentrated near the walls](../../../figures/fluid-dynamics/complex-fluids-and-microfluidics/flow-curves-and-pipe-profiles.svg)

## The power-law model

Over a limited range of shear rates, often two or three factors of ten, many flow curves are close to a straight line on logarithmic axes:

$$
\tau = K\,\dot\gamma^{\,n},\qquad \eta = K\,\dot\gamma^{\,n-1}\qquad(\dot\gamma > 0).
$$

The number $n$ is the *flow index*: $n < 1$ means thinning, $n = 1$ Newtonian and $n > 1$ thickening. The *consistency* $K$ is in $\mathrm{Pa\,s}^n$, so its unit depends on $n$, and values of $K$ for different $n$ cannot be compared directly. The model is a fit and not a law of nature. For $n < 1$ it says that $\eta \to \infty$ at rest and $\eta \to 0$ in fast flow. Real polymer solutions have a constant viscosity $\eta_0$ at low rates and tend to a lower limit $\eta_\infty$ at high ones. A formula that contains this is the **Carreau model**,

$$
\eta = \eta_\infty + (\eta_0 - \eta_\infty)\left[1 + (\lambda\dot\gamma)^2\right]^{(n-1)/2} .
$$

The time $\lambda$ marks where thinning begins. For $\lambda\dot\gamma \ll 1$, $\eta \approx \eta_0$. For $\lambda\dot\gamma \gg 1$, as long as $\eta_\infty$ is still negligible, $\eta \approx \eta_0(\lambda\dot\gamma)^{n-1}$, a power law with $K = \eta_0\lambda^{n-1}$.

**In a general flow** one needs a shear rate that does not depend on the choice of axes. With $e_{ij} = \tfrac12(\partial v_i/\partial x_j + \partial v_j/\partial x_i)$, and for an incompressible fluid, one takes

$$
\dot\gamma = \sqrt{2\sum_{ij}e_{ij}^2},\qquad \tau_{ij} = 2\,\eta(\dot\gamma)\,e_{ij} .
$$

In the simple shear above, $e_{xy} = e_{yx} = \dot\gamma/2$, and the sum gives back $\dot\gamma$. This is a *generalized Newtonian fluid*. The force per unit volume is $\sum_j\partial\tau_{ij}/\partial x_j$, and it is no longer $\eta\nabla^2\vec v$, because $\eta$ varies from place to place. Such a model describes the dependence on rate, but neither memory nor elasticity.

## Flow in a pipe

Take steady laminar flow of a power-law fluid along a pipe of radius $R$, with pressure drop per unit length $G$, in $\mathrm{Pa/m}$. We assume that the fluid sticks to the wall and that its speed $v(r)$ is parallel to the axis.

**Stress.** The pressure pushes a coaxial cylinder of radius $r$ and length $L$ with the force $GL\,\pi r^2$. The friction on its side, $\tau\,2\pi rL$, balances it, since there is no acceleration:

$$
\tau = \frac{Gr}{2} .
$$

This holds for *every* fluid. The constitutive law has not been used.

**Speed.** Now insert $\tau = K(-\dd v/\dd r)^n$, where the shear rate is positive because $v$ decreases outwards:

$$
-\frac{\dd v}{\dd r} = \left(\frac{G}{2K}\right)^{1/n}r^{1/n} .
$$

Integrate from $r$ to the wall, where $v = 0$. Since $\int r^{1/n}\dd r = \frac{n}{n+1}r^{(n+1)/n}$,

$$
v(r) = \frac{n}{n+1}\left(\frac{G}{2K}\right)^{1/n}\left[R^{(n+1)/n} - r^{(n+1)/n}\right].
$$

**Flow rate.** With $q = (n+1)/n$, the integral $\int_0^R(R^q - r^q)\,2\pi r\,\dd r$ is $2\pi R^{q+2}\left(\tfrac12 - \tfrac1{q+2}\right) = \pi R^{q+2}\,\tfrac{q}{q+2}$. Here $\tfrac{q}{q+2} = \tfrac{n+1}{3n+1}$ and $R^{q+2} = R^3R^{1/n}$, so

$$
Q = \frac{n}{3n+1}\,\pi R^3\left(\frac{GR}{2K}\right)^{1/n} .
$$

The mean speed is $\bar v = Q/\pi R^2$, and the speed on the axis is $v(0) = \frac{3n+1}{n+1}\,\bar v$. For $n = 1$ this is $2\bar v$, and for $n \to 0$ it tends to $\bar v$: the fluid slides along like a plug.

**What it means.** For $n = 0.5$, $Q \propto G^2$ and $Q \propto R^5$. Doubling the pressure gives four times the flow. This is the ketchup: a little more push, much more flow.

## Worked examples

**Pumping.** A fluid with $K = 10\unit{Pa\,s^{0.5}}$, $n = 0.5$ and density $1000\unit{kg/m^3}$ flows in a pipe with $R = 1.0\unit{cm}$ under $G = 5.0\unit{kPa/m}$.

- Stress at the wall: $GR/2 = 25\unit{Pa}$. Shear rate there: $(25/10)^2 = 6.25\unit{s^{-1}}$.
- $Q = \tfrac{0.5}{2.5}\,\pi\times10^{-6}\times6.25\unit{m^3/s} = 3.9\times10^{-6}\unit{m^3/s}$, or $3.9\unit{mL/s}$.
- $\bar v = 1.25\unit{cm/s}$, and $2.1\unit{cm/s}$ on the axis.
- With the apparent viscosity at the wall, $25/6.25 = 4.0\unit{Pa\,s}$, $2\rho\bar vR/\eta \approx 0.06$. The flow is certainly laminar.

At $10\unit{kPa/m}$ the flow rate becomes $15.7\unit{mL/s}$. A Newtonian oil that gave the same flow in the first case would give only $7.9\unit{mL/s}$ in the second.

**Why paint can be both thin and thick.** Give the same law to a paint. A brush that moves at $0.10\unit{m/s}$ over a film $0.10\unit{mm}$ thick shears it at $1000\unit{s^{-1}}$, and $\eta = 10/\sqrt{1000} = 0.32\unit{Pa\,s}$. In the tin, a pigment grain of diameter $d = 10\unit{\mu m}$, denser than the liquid by $3000\unit{kg/m^3}$, exerts a stress of order $\Delta\rho\,g\,d = 0.29\unit{Pa}$. The shear rate around it is of order $(0.029)^2 = 9\times10^{-4}\unit{s^{-1}}$, where $\eta \approx 340\unit{Pa\,s}$. Stokes's formula then gives a settling speed of $5\times10^{-10}\unit{m/s}$, about $0.04\unit{mm}$ a day. This is a rough estimate, with a power law stretched over a wide range, but it shows the point: the same fluid is a thousand times thicker at rest than under the brush.

## Memory and normal stresses

If the microscopic structure needs a time $\lambda$ to relax, two dimensionless numbers tell whether it matters:

$$
\text{Weissenberg number } Wi = \lambda\dot\gamma,\qquad
\text{Deborah number } De = \frac{\lambda}{t_\text{flow}} ,
$$

where $t_\text{flow}$ is the time over which the flow changes. For $Wi \ll 1$ and $De \ll 1$ the fluid behaves as Newtonian. A polymer solution with $\lambda = 0.1\unit{s}$ behaves normally when poured at $1\unit{s^{-1}}$ and very differently when stirred at $100\unit{s^{-1}}$.

Stretched chains pull like rubber bands along the direction of flow. The stress then has a tension along the streamlines, besides the shear, which a Newtonian fluid in simple shear does not have. Around a rotating rod the streamlines are circles. Their tension squeezes the fluid inwards, and it *climbs* the rod, whereas water would be thrown outwards. For the same reason a jet of polymer often swells on leaving a nozzle.

## Checks and limiting cases

- **Dimensions.** $GR/K$ is in $\mathrm{Pa/(Pa\,s}^n) = \mathrm{s}^{-n}$. Raised to $1/n$ it is in $\mathrm{s^{-1}}$, and multiplied by $R^3$ it is a flow rate.
- **Newtonian limit.** With $n = 1$ and $K = \eta$, $Q = \pi GR^4/8\eta$, the Hagen-Poiseuille law.
- **Slow flow.** A fluid that follows the Carreau model becomes Newtonian, with viscosity $\eta_0$, as $\dot\gamma \to 0$. The power law misses this. In the pipe it is wrong near the axis, where $\dot\gamma = 0$, although this region adds little to the friction.

## Common mistakes and limits

- **Quoting "the" viscosity.** For these fluids a value means nothing without the shear rate at which it was measured.
- **Using the slope of the flow curve.** The apparent viscosity is $\tau/\dot\gamma$, not $\dd\tau/\dd\dot\gamma$.
- **Confusing thinning with thixotropy.** The first is a dependence on rate, the second on time.
- **Calling every thick liquid non-Newtonian.** Honey and glycerol are very viscous, but close to Newtonian in ordinary flows.
- **Extrapolating the power law.** Outside the measured range it can be wrong by large factors.
- **Forgetting the wall.** Some pastes slip along it, and then $v(R) = 0$ is false.

## Connections

The page drops one assumption of the [Navier-Stokes equations](../viscous-fluids/navier-stokes-equations.md), the linear relation between stress and rate of strain. The pipe flow generalizes *Poiseuille flow*. Models for memory, elasticity and yield stress, and the instruments that measure them, are the subject of *rheology*. Shear-thinning matters for blood in the smaller vessels and for the extrusion of plastics.
