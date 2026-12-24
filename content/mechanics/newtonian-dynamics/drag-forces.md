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
  - title: "Drag coefficient"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Drag_coefficient"
    license: "CC-BY-SA-4.0"
    note: "Definition, reference area, and values for a sphere, a person and a flat plate."
  - title: "Stokes' law"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Stokes%27_law"
    license: "CC-BY-SA-4.0"
    note: "What the drag on a small sphere depends on, and validity at low Reynolds number."
aliases: [resistenza del mezzo, attrito viscoso, forze di resistenza]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Put your hand out of the window of a moving car. At walking pace you feel nothing; on the motorway the air pushes it back hard. A body that moves through a gas or a liquid has to drag some of the fluid along and shove the rest aside, and the fluid pushes back. This is the **drag force**. The two pictures to keep in mind are a spoon in honey, where the fluid sticks and shears, and a bus in air, where the fluid is thrown out of the way. The first gives a force proportional to the speed, the second one proportional to its square. This page explains where the two laws come from and how to tell which one applies.

## Direction, and how it differs from friction

Let $\vec v$ be the velocity of the body *relative to the fluid*. The drag points opposite to it. Two features distinguish drag from [friction between solids](kinetic-friction.md):

- it grows with speed, while sliding friction is nearly constant;
- it vanishes at zero speed, with no static part. However small a push, it will move a boat on still water, slowly.

A force of the fluid perpendicular to $\vec v$, such as that on a wing, is called *lift* and is a separate matter.

## Two mechanisms, two laws

Consider a body of size $L$, in metres, moving at speed $v$ through a fluid of density $\rho$, in $\mathrm{kg/m^3}$, and **viscosity** $\eta$, in $\mathrm{Pa\,s}$. The viscosity measures how hard it is to shear the fluid: a layer whose speed changes by $v$ over a thickness $L$ transmits a stress, a force per unit area, of $\eta v/L$.

**Viscous drag.** The fluid touching the body moves with it, and fluid at a distance of about $L$ hardly moves. The stress $\eta v/L$ acts on a surface of about $L^2$, so the force is of order $\eta L v$: proportional to the speed,

$$
\vec F_\text{D} = -b\,\vec v ,
$$

with $b$ in $\mathrm{kg/s}$. The estimate cannot supply the numerical factor. For a sphere of radius $r$ the full calculation by Stokes gives $b = 6\pi\eta r$.

**Inertial drag.** In a time $\Delta t$ a body with frontal area $A$ sweeps out a volume $Av\,\Delta t$, containing a mass $\rho Av\,\Delta t$ of fluid. If this fluid is set moving with a speed of about $v$, it receives a momentum of about $\rho Av^2\,\Delta t$. Force is momentum per unit time, so the force is of order $\rho Av^2$. The exact value is written

$$
F_\text{D} = \tfrac12\,C_\text{D}\,\rho A v^2 ,
$$

where the pure number $C_\text{D}$, the **drag coefficient**, contains the effect of the shape. The factor $\tfrac12$ is a convention. As a vector, $\vec F_\text{D} = -\tfrac12C_\text{D}\rho A\,|\vec v|\,\vec v$.

## Which law applies: the Reynolds number

Both mechanisms are always present. Their ratio decides which one matters. With $A \sim L^2$,

$$
\frac{\rho L^2v^2}{\eta Lv} = \frac{\rho v L}{\eta} = \mathrm{Re} ,
$$

the **Reynolds number**. It is dimensionless: $[M][L]^{-3}\cdot[L][T]^{-1}\cdot[L]$ divided by $[M][L]^{-1}[T]^{-1}$ is a pure number. For a sphere, $L$ is taken as the diameter $d = 2r$.

- For $\mathrm{Re} \ll 1$ the drag is **linear**. This is the world of dust, cloud droplets and bacteria, or of a bead in honey.
- For $\mathrm{Re}$ above about $10^3$ it is close to **quadratic**, with a nearly constant $C_\text{D}$. This is the world of balls, birds, people and cars in air.
- In between, neither simple law holds and $C_\text{D}$ has to be taken from measurements.

Both regimes can be shown on one graph by *defining* $C_\text{D}$ as $2F_\text{D}/(\rho Av^2)$ at any speed. In the viscous regime a sphere, with $A = \pi r^2$, then has

$$
C_\text{D} = \frac{2\cdot6\pi\eta r v}{\rho\,\pi r^2v^2} = \frac{12\,\eta}{\rho v r} = \frac{24}{\mathrm{Re}} .
$$

![Drag coefficient of a smooth sphere against the Reynolds number, both on logarithmic scales (solid: the empirical fit of Clift and Gauvin; dashed: Stokes' law). In the viscous range the coefficient falls as 24/Re, so the force is proportional to the speed. Between about 1000 and 200 000 it stays near 0.4 to 0.5, so the force grows as the square of the speed. The dots are three spheres in air.](../../../figures/mechanics/newtonian-dynamics/sphere-drag-coefficient.svg)

In terms of force the two laws look like this. For a given sphere they would cross where $24/\mathrm{Re}$ equals the plateau value of about $0.45$, that is near $\mathrm{Re} \approx 50$.

![Linear and quadratic drag as functions of speed: the linear law gives the larger force at low speeds, the quadratic law at high speeds.](../../../figures/mechanics/newtonian-dynamics/drag-regimes.svg)

## Shape and the drag coefficient

At high Reynolds number the flow cannot close smoothly behind a blunt body. It separates and leaves a turbulent, low-pressure wake, and the difference in pressure between front and back is most of the drag. Streamlining means giving the body a long tail so that the flow stays attached and the wake is thin. Typical values, referred to the frontal area, are

| Body | $C_\text{D}$ |
|---|---|
| sphere, before the transition | $0.47$ |
| smooth sphere, after it | about $0.1$ |
| upright person | $1.0$ – $1.3$ |
| flat plate facing the flow | $1.28$ |
| modern car | $0.25$ – $0.35$ |

The two values for a sphere are not a mistake. Around $\mathrm{Re} \approx 3\times10^5$ the thin layer of fluid next to the surface becomes turbulent, follows the surface further round, and the wake suddenly shrinks. The dimples of a golf ball trigger this at a lower speed.

## Worked example: a car and a cyclist

**A car** with $C_\text{D} = 0.30$ and $A = 2.2\unit{m^2}$ drives at $30\unit{m/s}$ in air, with $\rho = 1.2\unit{kg/m^3}$ and $\eta = 1.8\times10^{-5}\unit{Pa\,s}$. With $L \approx 1.5\unit{m}$ the Reynolds number is $3\times10^6$, so the drag is quadratic:

$$
F_\text{D} = \tfrac12\cdot0.30\cdot1.2\cdot2.2\cdot30^2 = 356\unit{N}, \qquad P = F_\text{D}v = 10.7\unit{kW}.
$$

At $15\unit{m/s}$ the force is four times smaller, $89\unit{N}$, and the [power](../work-and-energy/power.md) eight times smaller, $1.3\unit{kW}$: force goes as $v^2$ and power as $v^3$. The energy spent per kilometre goes as the force, so halving the speed divides it by four.

**A cyclist** with $C_\text{D}A = 0.30\unit{m^2}$ rides at $8.0\unit{m/s}$. In still air the drag is $11.5\unit{N}$ and the power $92\unit{W}$. Against a wind of $5.0\unit{m/s}$ the speed relative to the air is $13\unit{m/s}$, the drag $30.4\unit{N}$, and the power needed over the ground $30.4\cdot8.0 = 243\unit{W}$. The relative velocity sets the force, but the velocity over the ground sets the power that the rider supplies.

## Common mistakes and limits

- **Using the speed over the ground.** Drag depends on the velocity relative to the fluid. A balloon carried by a steady wind feels no drag.
- **Treating $C_\text{D}$ as a constant of the shape.** It also depends on $\mathrm{Re}$, strongly outside the plateau.
- **Applying Stokes' law to everyday objects.** For the car it would give a force tens of thousands of times too small.
- **Splitting quadratic drag into independent components.** The horizontal component is $-\tfrac12C_\text{D}\rho A\,|\vec v|\,v_x$, and $|\vec v|$ contains $v_y$ too. A [projectile](../kinematics/projectile-motion.md) in air therefore has no simple formula and is computed numerically.
- **"Drag always slows things down."** It reduces the velocity *relative to the fluid*. A wind can set a leaf moving.

In still fluid the drag takes [mechanical energy](../work-and-energy/work-of-non-conservative-forces.md) from the body at the rate $F_\text{D}v$. The laws above are for steady motion in a wide, uniform fluid. Near walls, close to the speed of sound, or during rapid acceleration, other effects enter.

## Connections

This page builds on [forces in mechanics](forces-in-mechanics.md). A falling body on which drag balances the weight has reached its [terminal velocity](terminal-velocity.md). Linear drag gives the [damped oscillator](../oscillations/damped-oscillator.md) its exponential decay.
