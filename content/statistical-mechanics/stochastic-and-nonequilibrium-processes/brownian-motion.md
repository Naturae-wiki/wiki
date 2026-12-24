---
id: statistical-mechanics/stochastic-and-nonequilibrium-processes/brownian-motion
title: Brownian motion
summary: The random motion of a particle suspended in a fluid, caused by molecular collisions.
prerequisites: [statistical-mechanics/kinetic-theory/maxwell-boltzmann-distribution]
tags: [statistical-mechanics, brownian-motion, diffusion, stochastic-processes]
aliases: [moto browniano]
references:
  - title: Brownian motion
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Brownian_motion
    license: CC-BY-SA-4.0
    note: Checked the history (Brown 1827, Einstein 1905, Smoluchowski 1906, Perrin 1908 and 1926), the square-root law, the sedimentation argument and the 2010 velocity measurement.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A grain of dust or a plastic bead about a micrometre across, watched in water through a microscope, never comes to rest. It jitters and wanders without any preferred direction, and it does so for as long as anyone cares to look. This is Brownian motion. It is the visible trace of molecular motion, and it turns a measurement made with a microscope and a clock into a measurement of the Boltzmann constant.

## The idea in words

The molecules of a fluid strike a suspended particle from all sides. On average the blows cancel, but at any instant slightly more momentum arrives from one side than from the other. The particle receives an endless series of tiny random kicks, and the fluid also resists its motion, so each push is soon forgotten and replaced by another in an unrelated direction. The result is a **random walk**: many small independent steps that add up to a displacement growing only as the square root of time.

The botanist Robert Brown described the motion in 1827, while studying pollen in water. He found the same jitter with powdered glass and rock, which ruled out a living cause. Albert Einstein in 1905 and Marian Smoluchowski in 1906 explained it as an effect of molecules. Jean Perrin's experiments, begun in 1908, confirmed Einstein's formula and helped to settle the debate on the reality of atoms. Perrin received the 1926 Nobel Prize in Physics.

![Left: simulated path in the plane of a bead of radius 0.50 μm in water, sampled every 0.1 s for 30 s, with the root-mean-square distance (dashed circle). Right: probability density of its displacement along one axis after 1 s, 4 s and 16 s; when the time is multiplied by four, the width doubles](../../../figures/statistical-mechanics/stochastic-and-nonequilibrium-processes/brownian-path-and-spreading.svg)

## Precise statement

Let $x(t)$ be the displacement of the particle along one axis, in metres, after a time $t$ in seconds, starting from $x = 0$. Angle brackets denote an average over many identical particles, or over many repetitions with the same particle. In a fluid at rest, far from walls, and for times much longer than the memory of the velocity (discussed below),

$$
\langle x\rangle = 0,\qquad \langle x^2\rangle = 2Dt
$$

The constant $D$, in $\mathrm{m^2/s}$, is the **diffusion coefficient**. The three axes are independent, so the squared distance in space grows as $\langle r^2\rangle = 6Dt$, and in the plane seen through a microscope as $4Dt$.

Einstein's second result fixes $D$. If the fluid resists a slow motion at velocity $v$ with a force $-\gamma v$, where $\gamma$ is the **friction coefficient** in $\mathrm{kg/s}$, then

$$
D = \frac{k_\text{B}T}{\gamma}
$$

Here $k_\text{B}$ is the Boltzmann constant and $T$ the absolute temperature. This is the **Einstein relation**. For a sphere of radius $a$ in a liquid of viscosity $\eta$ (in $\mathrm{Pa\,s}$), Stokes' law for [viscous drag](../../mechanics/newtonian-dynamics/drag-forces.md) gives $\gamma = 6\pi\eta a$, and the result is the **Stokes-Einstein formula**

$$
D = \frac{k_\text{B}T}{6\pi\eta a}
$$

## Derivation of the square-root law

Choose a time interval $\theta$ long enough for the displacements in successive intervals to be independent, yet short on the scale of observation. Let $\varphi(\Delta)\,\dd\Delta$ be the probability that the particle moves by an amount between $\Delta$ and $\Delta+\dd\Delta$ during $\theta$. The function $\varphi$ is normalized, and it is even because no direction is preferred.

Let $P(x,t)$ be the probability density of finding the particle at $x$ at time $t$. To be at $x$ at time $t+\theta$, it must have been at some $x-\Delta$ at time $t$ and then moved by $\Delta$:

$$
P(x,t+\theta) = \int_{-\infty}^{\infty}P(x-\Delta,t)\,\varphi(\Delta)\,\dd\Delta
$$

Expand the left side to first order in $\theta$ and the right side to second order in $\Delta$:

$$
P + \theta\,\frac{\partial P}{\partial t} \simeq P\int\varphi\,\dd\Delta - \frac{\partial P}{\partial x}\int\Delta\,\varphi\,\dd\Delta + \frac12\frac{\partial^2P}{\partial x^2}\int\Delta^2\varphi\,\dd\Delta
$$

The first integral is $1$ and the second vanishes by symmetry. The terms $P$ cancel, leaving the [diffusion equation](../../differential-equations/partial-differential-equations/heat-equation.md)

$$
\frac{\partial P}{\partial t} = D\,\frac{\partial^2P}{\partial x^2},\qquad D = \frac{\langle\Delta^2\rangle}{2\theta}
$$

Higher terms of the expansion are negligible once $P$ varies slowly over the length of a single step. For a particle that starts at $x = 0$ the solution is a [Gaussian](../../probability-and-statistics/probability/gaussian-distribution.md):

$$
P(x,t) = \frac{1}{\sqrt{4\pi Dt}}\,\exp\!\left(-\frac{x^2}{4Dt}\right)
$$

Its variance can be found without knowing this formula. Multiply the diffusion equation by $x^2$ and integrate by parts twice; the boundary terms vanish because $P$ decays rapidly at large distance:

$$
\frac{\dd\langle x^2\rangle}{\dd t} = D\int x^2\,\frac{\partial^2P}{\partial x^2}\,\dd x = D\int2P\,\dd x = 2D
$$

Hence $\langle x^2\rangle = 2Dt$. The Gaussian form also follows from the [central limit theorem](../../probability-and-statistics/probability/central-limit-theorem.md), since the total displacement is a sum of many independent steps. The detailed shape of $\varphi$ leaves no trace except through its variance.

## Derivation of the Einstein relation

The value of $D$ follows from an argument about equilibrium. Suppose a constant force $F$ along $x$, for example gravity reduced by buoyancy, acts on every particle of a dilute suspension closed at the bottom by a wall. Let $n(x)$ be the number of particles per unit volume.

Two currents flow. The force drives a drift at the velocity $F/\gamma$ for which friction balances it, giving a current per unit area $nF/\gamma$. Diffusion carries particles from high to low density, giving a current $-D\,\dd n/\dd x$. In equilibrium the net current is zero:

$$
\frac{nF}{\gamma} = D\,\frac{\dd n}{\dd x}
$$

Equilibrium statistical mechanics independently gives $n(x)$. The potential energy is $-Fx$, so the Boltzmann factor requires $n(x)\propto e^{Fx/k_\text{B}T}$, and therefore $\dd n/\dd x = nF/(k_\text{B}T)$. Substituting this, the factor $nF$ cancels and $D = k_\text{B}T/\gamma$.

The force has disappeared from the answer, so the relation also holds without it. The physical content is that the same collisions which make the particle wander also produce the drag that slows it. This is the first example of a *fluctuation-dissipation theorem*.

## Worked example: a micrometre bead

Take a polystyrene bead of radius $a = 0.50\unit{\mu m}$ in water at $T = 298\unit K$, where $\eta = 8.9\times10^{-4}\unit{Pa\,s}$. Then $\gamma = 6\pi\eta a = 8.39\times10^{-9}\unit{kg/s}$, $k_\text{B}T = 4.12\times10^{-21}\unit J$ and

$$
D = \frac{4.12\times10^{-21}\unit J}{8.39\times10^{-9}\unit{kg/s}} = 4.9\times10^{-13}\unit{m^2/s} = 0.49\unit{\mu m^2/s}
$$

The root-mean-square displacement along one axis, $\sqrt{2Dt}$, is $0.99\unit{\mu m}$ after one second, $7.7\unit{\mu m}$ after one minute and $59\unit{\mu m}$ after one hour. The motion is easy to see through a microscope, but it is a very poor way of travelling far.

**Reading the formula backwards.** All the quantities other than $k_\text{B}$ can be measured, so $k_\text{B} = 6\pi\eta aD/T$. Dividing the molar gas constant $R$, known from macroscopic gases, by $k_\text{B}$ gives the Avogadro constant $N_\text{A} = R/k_\text{B}$. This is how observations of visible grains count molecules.

## What is the speed of the particle?

The Maxwell-Boltzmann distribution applies to the bead as well as to a molecule. With density $1050\unit{kg/m^3}$ its mass is $m = 5.5\times10^{-16}\unit{kg}$, so its root-mean-square speed is $\sqrt{3k_\text{B}T/m} = 4.7\unit{mm/s}$. Nothing like this is seen in a video. At thirty frames per second the typical displacement between frames, divided by the interval, suggests only $5\unit{\mu m/s}$ along one axis. With a thousand frames per second the same procedure gives $31\unit{\mu m/s}$.

The apparent speed $\sqrt{2Dt}/t = \sqrt{2D/t}$ depends on the interval $t$ because the path between two frames is itself a random walk. The true velocity keeps its direction only for a time of order $m/\gamma = 6.6\times10^{-8}\unit s$, so the law $\langle x^2\rangle = 2Dt$ is valid only for $t\gg m/\gamma$. The *Langevin equation* describes both regimes. The instantaneous velocity of a Brownian particle was measured in 2010, for a glass microsphere held by a laser in air, and it followed the Maxwell-Boltzmann distribution.

## Checks

**Dimensions.** $k_\text{B}T/\gamma$ has units $\mathrm{(kg\,m^2/s^2)/(kg/s) = m^2/s}$, as a diffusion coefficient must.

**Limits.** As $T\to0$, or as the viscosity grows without bound, $D\to0$ and the motion stops. As $a$ grows, $D$ falls as $1/a$, which is why the motion of a pebble is never noticed.

**Consistency.** In the figure the peak of the density falls from $0.40$ to $0.20$ to $0.10\unit{\mu m^{-1}}$ as the width doubles twice, so the area stays equal to one.

## Common mistakes

- **Taking $\langle x\rangle = 0$ to mean that the particle stays put.** The average over many particles is zero because left and right are equally likely. Each single particle does move away.
- **Doubling the distance when the time doubles.** To go twice as far typically takes four times as long.
- **Attributing each visible jerk to one molecular collision.** A single molecule changes the velocity of the bead by a negligible amount. A visible displacement is the sum of an enormous number of impacts.
- **Expecting the mass to appear in $D$.** At long times only size, viscosity and temperature matter. Two beads of equal radius but different density diffuse equally fast.
- **Using the wrong factor.** It is $2Dt$ on a line, $4Dt$ in a plane and $6Dt$ in space.
- **Applying Stokes-Einstein everywhere.** It assumes a rigid sphere that is large compared with the fluid molecules, a dilute suspension and distant walls. Near a wall the friction rises and $D$ falls.

## Connections

This page rests on the thermal motion described by the *Maxwell-Boltzmann distribution* and on the mathematics of [stochastic processes](../../probability-and-statistics/stochastic-processes/stochastic-processes.md). The *Langevin equation* adds the forces explicitly and resolves the short-time motion. The *Fokker-Planck equation* generalizes the diffusion equation to particles in a potential, and the *master equation* treats random jumps between discrete states.
