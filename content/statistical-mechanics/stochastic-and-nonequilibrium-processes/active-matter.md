---
id: statistical-mechanics/stochastic-and-nonequilibrium-processes/active-matter
title: Active matter
summary: Systems of self-propelled units that consume energy and are intrinsically out of equilibrium.
prerequisites: [statistical-mechanics/stochastic-and-nonequilibrium-processes/langevin-equation]
tags: [statistical-mechanics, active-matter, self-propulsion, collective-motion, nonequilibrium]
aliases: [materia attiva]
references:
  - title: Active matter
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Active_matter
    license: CC-BY-SA-4.0
    note: Checked the definition, the biological and synthetic examples, the intrinsic lack of equilibrium and the 1995 date of the Vicsek model.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A flock of starlings, a swarm of bacteria and a suspension of colloidal beads that burn a fuel on one side have something in common. Each of their units takes energy from its surroundings and turns it into motion. Such systems are called active matter. They look at first like a gas or a liquid of unusually lively particles, but they do things that no system in thermal equilibrium can do, such as flowing steadily without being pushed, or separating like a liquid and its vapour without any attraction.

## The idea in words

A system can be out of equilibrium for many reasons. A fluid between a hot and a cold plate is driven from its boundaries, and it relaxes when the plates are removed. In active matter the drive acts inside each unit separately. There is no outside force that picks a direction: each particle has its own, and carries it along as it turns.

Compare a passive bead in water with a swimming one. The passive bead moves only because molecules hit it, and the same molecules slow it down. Friction and noise come from one source, and the [Langevin equation](langevin-equation.md) links their strengths through the temperature. The swimmer has in addition a propulsion that owes nothing to the temperature. Its motion is persistent: it goes straight for a while, until its axis has been turned by random rotations. This broken link between friction and fluctuations has consequences for one particle and more spectacular ones for many.

## Precise statement

The standard minimal model is the **active Brownian particle**. In two dimensions, its position $\vec r$ and the angle $\theta$ of its axis $\vers u=(\cos\theta,\sin\theta)$ obey

$$
\frac{\dd\vec r}{\dd t}=v\,\vers u+\sqrt{2D}\,\vec\eta(t),\qquad\frac{\dd\theta}{\dd t}=\sqrt{2D_\text{r}}\,\zeta(t)
$$

- $v$ is the **self-propulsion speed**, in $\mathrm{m/s}$, taken as constant.
- $D=k_\text{B}T/\gamma$ is the ordinary diffusion coefficient in $\mathrm{m^2/s}$, with $\gamma=6\pi\eta_\text{w}a$ the friction coefficient of a sphere of radius $a$ in a fluid of viscosity $\eta_\text{w}$.
- $D_\text{r}$ is the **rotational diffusion coefficient**, in $\mathrm{s^{-1}}$. If rotation is thermal, $D_\text{r}=k_\text{B}T/8\pi\eta_\text{w}a^3$ for a sphere.
- The components of $\vec\eta$ and $\zeta$ are independent Gaussian white noises of zero mean, with $\langle\zeta(t)\zeta(t')\rangle=\delta(t-t')$ and likewise for each component of $\vec\eta$.

These are Langevin equations in the overdamped limit: inertia is absent because the velocity of a micrometre-sized body in water adapts almost instantly. The time

$$
\tau=\frac{1}{D_\text{r}}
$$

is the **persistence time** of the direction, not to be confused with the velocity relaxation time $m/\gamma$ of the Langevin page. The distance $v\tau$ is the **persistence length**.

## Derivation: from swimming to diffusion

**Memory of the direction.** The angle performs an ordinary diffusion, so its change $\Delta\theta$ in a time $t$ is Gaussian with variance $2D_\text{r}t$. For a Gaussian variable of zero mean, $\langle\cos\Delta\theta\rangle=e^{-\langle\Delta\theta^2\rangle/2}$. Therefore

$$
\langle\vers u(t)\cdot\vers u(0)\rangle=\langle\cos\Delta\theta\rangle=e^{-D_\text{r}t}=e^{-t/\tau}
$$

**Mean squared displacement.** The displacement is $\Delta\vec r=v\int_0^t\vers u\,\dd s$ plus the thermal part, which is independent of $\vers u$ and contributes $4Dt$ in two dimensions. The square of the first part is a double integral of the correlation just found. Pairs of times with separation between $s$ and $s+\dd s$ have total weight $2(t-s)\,\dd s$, so

$$
\langle|\Delta\vec r|^2\rangle=4Dt+2v^2\int_0^t(t-s)e^{-s/\tau}\,\dd s=4Dt+2v^2\tau^2\left(\frac t\tau-1+e^{-t/\tau}\right)
$$

For $t\ll\tau$ the bracket is about $t^2/2\tau^2$ and the active part is $v^2t^2$, straight swimming. For $t\gg\tau$ the whole expression tends to $4D_\text{eff}t$ with

$$
D_\text{eff}=D+\frac{v^2\tau}{2}
$$

At long times the swimmer is again a random walker, but one with steps of the size of the persistence length.

![Left: a simulated active sphere wanders over about 200 micrometres in 40 s, while a passive one stays within a few micrometres. Right: mean squared displacement on logarithmic axes; simulations (symbols) follow the formulas (curves), and the active sphere passes from the law v²t² to a diffusion about a thousand times faster than that of the passive one](../../../figures/statistical-mechanics/stochastic-and-nonequilibrium-processes/active-particle-motion.svg)

## Worked example: a swimming bead

Take a sphere of radius $a=1.0\unit{\mu m}$ in water at $T=298\unit K$, with $\eta_\text{w}=0.89\times10^{-3}\unit{Pa\,s}$, swimming at $v=10\unit{\mu m/s}$. This speed is of the order reached by bacteria and synthetic swimmers.

- $D=0.245\unit{\mu m^2/s}$ and $D_\text{r}=0.184\unit{s^{-1}}$.
- Persistence time $\tau=5.4\unit s$ and persistence length $v\tau=54\unit{\mu m}$.
- $D_\text{eff}=0.245+\tfrac12(10)^2(5.44)=272\unit{\mu m^2/s}$, about $1100$ times $D$.

**An effective temperature?** For a passive particle the Einstein relation gives $T=\gamma D/k_\text{B}$. Inserting $D_\text{eff}$ would give $3.3\times10^5\unit K$, in a sample that is at room temperature. The number is a way of describing how fast the bead spreads, not a temperature. In a trap or against a wall the same bead would need a different value, or none would work.

**Energy.** Dragging the bead at speed $v$ dissipates $\gamma v^2=1.7\times10^{-18}\unit W$, about $400\,k_\text{B}T$ every second. This must be supplied all the time. Real swimmers use much more, since their engines are inefficient.

## Position follows speed

In equilibrium, positions follow the Boltzmann distribution. It contains energies and the temperature, never the friction: a bead is as likely to be found in a viscous region as in a thin one. Swimmers behave differently. Suppose that their speed depends on the place, $v(\vec r)$, for instance because of uneven light or fuel, and neglect $D$.

Let $\rho$ be the number density and $\vec w$ the density of orientation, the sum of $\vers u$ over the particles in a unit area. Particles are carried along their axes, so the current is $\vec j=v\vec w$. The orientation is transported in the same way and destroyed by rotation at the rate $1/\tau$:

$$
\frac{\partial\vec w}{\partial t}=-\frac12\nabla(v\rho)-\frac{\vec w}{\tau}
$$

The factor $\tfrac12$ is the average of $\cos^2\theta$, valid when directions are almost evenly distributed. If everything varies slowly over times $\tau$ and lengths $v\tau$, the left side is negligible and $\vec w=-\frac\tau2\nabla(v\rho)$. The current is

$$
\vec j=-\frac{v\tau}{2}\nabla(v\rho)
$$

In a steady state without current $v\rho$ is constant, so

$$
\rho\propto\frac1v
$$

Swimmers accumulate where they are slow. For constant $v$ the formula reduces to $\vec j=-\frac{v^2\tau}{2}\nabla\rho$, ordinary diffusion with the coefficient found above.

## Condensation without attraction

Let the speed now fall where it is crowded, because particles block each other. A simple choice is $v(\rho)=v_0(1-\rho/\rho_*)$, with $\rho_*$ the density at which motion stops. Then $\nabla(v\rho)=(v+\rho\,\dd v/\dd\rho)\nabla\rho$ and

$$
\vec j=-\frac{v\tau}{2}\left(v+\rho\frac{\dd v}{\dd\rho}\right)\nabla\rho=-\frac{v_0^2\tau}{2}\left(1-\frac{\rho}{\rho_*}\right)\left(1-\frac{2\rho}{\rho_*}\right)\nabla\rho
$$

For $\rho>\rho_*/2$ the coefficient of $\nabla\rho$ becomes positive, so particles flow towards the denser regions. A small excess grows: slow particles gather, and gathering makes them slower. The uniform state splits into a dense and a dilute phase. This is **motility-induced phase separation**. In equilibrium the separation of a fluid into a dense and a dilute fluid requires an attraction, and here there is none. The neglected thermal diffusion opposes the instability, so it occurs only when swimming dominates strongly.

## Flocking

If neighbours align, the whole system can move together. In the model of Tamás Vicsek and coworkers (1995) particles move at constant speed, and at each step each one takes the mean direction of its neighbours plus a random angle, uniform between $-\eta\pi$ and $\eta\pi$, where $\eta$ is a pure number unrelated to the noise $\vec\eta$ above. The order parameter is $\varphi=\frac1N\big|\sum_i\vers u_i\big|$.

![Left: at weak noise the particles of the Vicsek model move in nearly the same direction and gather in dense groups. Centre: at strong noise directions are random. Right: the order parameter falls from 1 to nearly 0 as the noise grows](../../../figures/statistical-mechanics/stochastic-and-nonequilibrium-processes/vicsek-flocking.svg)

With $800$ particles the simulation gives $\varphi=0.97$ at $\eta=0.1$ and $0.035$ at $\eta=0.8$. The second value is what random directions give in a finite sample, $\sqrt{\pi/4N}=0.031$, within a small correction. Order in two dimensions is remarkable. In equilibrium, arrows with short-range alignment cannot keep a common direction in a plane at any temperature above zero. John Toner and Yuhai Tu showed in 1995 that motion changes this: moving particles keep meeting new neighbours, which spreads the information about the direction faster than diffusion would.

## Checks

**Dimensions.** $v^2\tau$ is $[L]^2[T]^{-2}[T]=[L]^2[T]^{-1}$, a diffusion coefficient.

**Passive limit.** For $v=0$ the mean squared displacement is $4Dt$ and the drag power is zero.

**No turning.** For $\tau\to\infty$ the active part is $v^2t^2$ at all times.

## Common mistakes

- **Calling anything that moves active.** Grains carried by a flowing river are driven from outside. Activity means that each unit has its own energy supply and direction.
- **Treating activity as a higher temperature.** This works for the spreading of a free particle. It fails for $\rho\propto1/v$: a passive bead does not gather where it moves slowly, whatever the temperature.
- **Mixing dimensions.** In three dimensions $\tau=1/2D_\text{r}$ and $D_\text{eff}=D+v^2\tau/3$.
- **Reading a smooth curve as a continuous transition.** In a small Vicsek system the order changes gradually. Large simulations show dense moving bands near the onset and a discontinuous change.
- **Forgetting the fluid.** A real swimmer sets the water in motion and acts on its neighbours through it. The models here ignore this.

## Connections

The page extends the [Langevin equation](langevin-equation.md) by a force that does not satisfy its relation between noise and friction. Passive [Brownian motion](brownian-motion.md) is the limit $v=0$. The density equations are a first example of the *Fokker-Planck* description applied to swimmers, and the violation of equilibrium can be measured by comparing fluctuations with the *linear response*. In biology the same ideas describe tissues and the filaments of the cell skeleton, where the active units are elongated and pull or push on each other.
