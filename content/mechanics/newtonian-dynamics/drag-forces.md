---
id: mechanics/newtonian-dynamics/drag-forces
title: "Drag forces"
summary: "Resistance of a fluid to a moving body: linear (viscous) and quadratic drag regimes."
prerequisites: [mechanics/newtonian-dynamics/forces-in-mechanics]
tags: [dynamics, friction, fluids]
references:
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Section \"Fluid friction\": no static fluid friction, dependence on speed, shape and area."
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 3, section \"Fluid friction\"."
aliases: [resistenza del mezzo, attrito viscoso, forze di resistenza]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A body moving through a fluid (a gas or a liquid) feels a resisting force opposite to its velocity relative to the fluid: the **drag force**. Unlike friction between solids, drag has no static part and grows with speed.

## Two regimes

The behaviour depends on the dimensionless **Reynolds number**

$$
\mathrm{Re} = \frac{\rho v L}{\eta}
$$

where $\rho$ and $\eta$ are the density and viscosity of the fluid, $v$ the speed and $L$ a size of the body.

**Linear (viscous) drag, $\mathrm{Re} \ll 1$.** Small or slow bodies in viscous fluids: dust, droplets in a cloud, bacteria, a bead in honey. The force is proportional to the velocity,

$$
\vec F_\text{D} = -b\,\vec v
$$

For a sphere of radius $r$, Stokes' law gives $b = 6\pi\eta r$.

**Quadratic drag, $\mathrm{Re} \gtrsim 10^3$.** Everyday objects in air or water: balls, cars, people. The fluid is pushed aside and a turbulent wake forms behind the body. The force is

$$
F_\text{D} = \tfrac12 C_\text{D}\,\rho A v^2
$$

opposite to $\vec v$, where $A$ is the frontal area and $C_\text{D}$ the dimensionless **drag coefficient**, which depends on the shape: about $0.47$ for a sphere, $1.0$ – $1.3$ for an upright person, $0.25$ – $0.35$ for a modern car.

![Linear and quadratic drag as functions of speed: the linear law dominates at low speeds, the quadratic law at high speeds.](../../../figures/mechanics/newtonian-dynamics/drag-regimes.svg)

## Dependence on size and shape

At high Reynolds number drag scales with the cross-sectional area, which is why streamlining and reducing the frontal area matter for vehicles. The quadratic law means that doubling the speed quadruples the force and multiplies by eight the power $F_\text{D}v$ needed to overcome it.

**Example.** A car with $C_\text{D} = 0.30$ and $A = 2.2\unit{m^2}$ at $30\unit{m/s}$ in air ($\rho = 1.2\unit{kg/m^3}$): $F_\text{D} = 0.5\cdot0.30\cdot1.2\cdot2.2\cdot900 \approx 356\unit{N}$, and the power is $\approx 10.7\unit{kW}$.

## Consequences

- A falling body reaches a [terminal velocity](terminal-velocity.md) when drag balances its weight.
- [Projectiles](../kinematics/projectile-motion.md) in air have shorter, asymmetric trajectories.
- Drag is a non-conservative force: it always removes mechanical energy.

The detailed theory of drag belongs to fluid dynamics.
