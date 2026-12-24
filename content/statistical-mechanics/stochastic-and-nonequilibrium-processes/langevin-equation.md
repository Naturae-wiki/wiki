---
id: statistical-mechanics/stochastic-and-nonequilibrium-processes/langevin-equation
title: Langevin equation
summary: A stochastic equation of motion with friction and random force, describing Brownian motion.
prerequisites: [statistical-mechanics/stochastic-and-nonequilibrium-processes/brownian-motion]
tags: [statistical-mechanics, langevin-equation, brownian-motion, white-noise, stochastic-processes]
aliases: [equazione di Langevin]
references:
  - title: Langevin equation
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Langevin_equation
    license: CC-BY-SA-4.0
    note: Checked the 1908 origin, the delta-correlated Gaussian force, the short- and long-time regimes, the overdamped limit and the resistor-capacitor analogue.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The Langevin equation is Newton's second law for a particle in a fluid, with the effect of the countless surrounding molecules replaced by two simple forces: a steady friction and a random push. It describes [Brownian motion](brownian-motion.md) at all times, from the brief interval in which the particle flies almost straight to the long times in which it diffuses. It is also the starting point for modelling noise in many other systems.

## The idea in words

To follow a bead in water exactly, one would have to solve the equations of motion of every water molecule. Paul Langevin's proposal of 1908 was to keep only the bead and to describe the fluid statistically. The force of the fluid is split into two parts.

The first is systematic. A bead moving through the fluid meets more molecules at its front than at its back, so on average it feels a drag opposite to its velocity. The second is what remains after the average has been subtracted: a rapidly fluctuating force that is as likely to point one way as the other.

Friction alone would bring the bead to rest. The random force alone would heat it without limit. Together they hold it at the temperature of the fluid, and this is possible only if their strengths are related. That relation is the central result of the page.

## Precise statement

For motion along one axis, with mass $m$, position $x$, velocity $v = \dot x$ and no external force, the Langevin equation is

$$
m\,\frac{\dd v}{\dd t} = -\gamma v + \xi(t)
$$

Here $\gamma$ is the friction coefficient in $\mathrm{kg/s}$, equal to $6\pi\eta a$ for a sphere of radius $a$ in a fluid of viscosity $\eta$, and $\xi(t)$ is the **random force** in newtons. An external force $F(x)$ is simply added on the right.

Since $\xi$ is random, the equation is specified by its statistics. Averages $\langle\cdot\rangle$ are taken over many realizations of the force:

$$
\langle\xi(t)\rangle = 0,\qquad \langle\xi(t)\,\xi(t')\rangle = 2\gamma k_\text{B}T\,\delta(t-t')
$$

where $k_\text{B}$ is the Boltzmann constant, $T$ the temperature of the fluid and $\delta$ the [Dirac delta](../../analysis/distributions-and-function-spaces/dirac-delta.md). The force is also taken to be Gaussian and independent of earlier velocities. The delta function says that values at different times are uncorrelated. It idealizes a force whose correlation time, set by molecular collisions, is far shorter than any time of interest. Such a force is called **white noise**, because all frequencies contribute equally.

The ratio

$$
\tau = \frac m\gamma
$$

is the **relaxation time** of the velocity, in seconds.

![Left: one simulated component of the velocity, in units of the thermal speed, against time in units of the relaxation time τ; it keeps its sign for a time of order τ. Right: mean squared displacement on logarithmic scales, in units of the square of thermal speed times τ, with the exact result, its ballistic and diffusive limits, and averages over 4000 simulated particles; the dotted vertical line marks t = τ](../../../figures/statistical-mechanics/stochastic-and-nonequilibrium-processes/langevin-velocity-and-msd.svg)

## Derivation: the strength of the noise

Suppose first that the strength is unknown and write $\langle\xi(t)\xi(t')\rangle = \Gamma\,\delta(t-t')$. The equation is linear and of [first order](../../differential-equations/ordinary-differential-equations/first-order-odes.md) in $v$. Multiplying by the integrating factor $e^{t/\tau}/m$ and integrating from $0$ to $t$ gives

$$
v(t) = v_0\,e^{-t/\tau} + \frac1m\int_0^te^{-(t-s)/\tau}\,\xi(s)\,\dd s
$$

The velocity is the decaying memory of its initial value $v_0$ plus a sum of kicks, each forgotten at the same rate. The mean is $\langle v\rangle = v_0e^{-t/\tau}$. When the square is averaged, the cross term vanishes because $\langle\xi\rangle = 0$, and

$$
\langle v^2\rangle = v_0^2e^{-2t/\tau} + \frac{1}{m^2}\int_0^t\!\!\int_0^te^{-(2t-s-s')/\tau}\,\Gamma\,\delta(s-s')\,\dd s\,\dd s'
$$

The delta function removes one integral, and $\int_0^te^{-2(t-s)/\tau}\,\dd s = \tfrac\tau2(1-e^{-2t/\tau})$. With $\tau = m/\gamma$,

$$
\langle v^2\rangle = v_0^2e^{-2t/\tau} + \frac{\Gamma}{2m\gamma}\left(1-e^{-2t/\tau}\right)
$$

At long times $\langle v^2\rangle\to\Gamma/(2m\gamma)$, whatever the start. The [equipartition theorem](../canonical-and-grand-canonical-ensembles/equipartition-theorem.md) requires $\tfrac12m\langle v^2\rangle = \tfrac12k_\text{B}T$ in equilibrium. Therefore $\Gamma = 2\gamma k_\text{B}T$, as stated. More friction demands stronger noise. This is one form of the *fluctuation-dissipation theorem*.

## Derivation: correlation and displacement

**Velocity correlation.** Consider a particle already in equilibrium at time $0$. Multiply the solution $v(t)$ by $v_0$ and average. Because the later force is independent of $v_0$, only the first term survives:

$$
C(t) = \langle v(t)\,v(0)\rangle = \frac{k_\text{B}T}{m}\,e^{-|t|/\tau}
$$

The absolute value extends the result to negative $t$, because in equilibrium the correlation depends only on the separation of the two times.

**Mean squared displacement.** The displacement is $\Delta x = \int_0^tv(s)\,\dd s$, so $\langle\Delta x^2\rangle = \int_0^t\int_0^tC(s-s')\,\dd s\,\dd s'$. The integrand depends only on the separation $u = |s-s'|$. Points of the square with separation between $u$ and $u+\dd u$ form two strips with total area $2(t-u)\,\dd u$, hence

$$
\langle\Delta x^2\rangle = 2\int_0^t(t-u)\,C(u)\,\dd u = \frac{2k_\text{B}T}{\gamma}\left[t-\tau\left(1-e^{-t/\tau}\right)\right]
$$

This single formula contains two regimes.

- For $t\ll\tau$, expand $e^{-t/\tau}\simeq1-t/\tau+t^2/2\tau^2$. The bracket becomes $t^2/2\tau$ and $\langle\Delta x^2\rangle\simeq(k_\text{B}T/m)\,t^2$. The motion is **ballistic**: straight flight at the thermal speed.
- For $t\gg\tau$, the bracket tends to $t$ and $\langle\Delta x^2\rangle\simeq2Dt$ with $D = k_\text{B}T/\gamma$. The motion is **diffusive**, and the Einstein relation has been derived anew.

Letting $t\to\infty$ in the integral also shows that $D = \int_0^\infty C(u)\,\dd u$. The diffusion coefficient is the area under the velocity correlation, the simplest of the *Green-Kubo relations*.

## Worked example: the same bead in water and in air

Take a polystyrene sphere of radius $a = 0.50\unit{\mu m}$ and mass $m = 5.5\times10^{-16}\unit{kg}$ at $T = 298\unit K$. The thermal speed along one axis, $v_\text{th} = \sqrt{k_\text{B}T/m} = 2.7\unit{mm/s}$, does not depend on the fluid.

| | water | air |
|---|---|---|
| viscosity $\eta$ | $8.9\times10^{-4}\unit{Pa\,s}$ | $1.85\times10^{-5}\unit{Pa\,s}$ |
| friction $\gamma = 6\pi\eta a$ | $8.4\times10^{-9}\unit{kg/s}$ | $1.7\times10^{-10}\unit{kg/s}$ |
| relaxation time $\tau$ | $6.6\times10^{-8}\unit s$ | $3.2\times10^{-6}\unit s$ |
| flight distance $v_\text{th}\tau$ | $0.18\unit{nm}$ | $8.6\unit{nm}$ |
| diffusion coefficient $D$ | $4.9\times10^{-13}\unit{m^2/s}$ | $2.4\times10^{-11}\unit{m^2/s}$ |

In water the bead loses the memory of its velocity after moving less than the size of a molecule. The ballistic regime is therefore far easier to resolve in a gas, where $\tau$ is some fifty times longer. The air column is approximate: at this size the graininess of air lowers the friction by roughly $15\%$ below Stokes' law.

## The overdamped limit

When only times much longer than $\tau$ matter, the inertial term $m\,\dd v/\dd t$ is negligible after averaging over such times. With an external force $F(x)$, the equation becomes

$$
\gamma\,\frac{\dd x}{\dd t} = F(x) + \xi(t)
$$

This is the **overdamped Langevin equation**. With $F = 0$, integration gives $\langle\Delta x^2\rangle = \gamma^{-2}\cdot2\gamma k_\text{B}T\,t = 2Dt$, in agreement with the long-time result. It is the usual model for colloids, proteins and other small objects in liquids.

## Checks

**Dimensions.** The delta function of a time has units $\mathrm{s^{-1}}$, so $\gamma k_\text{B}T\,\delta(t)$ has units $\mathrm{(kg/s)(kg\,m^2/s^2)(1/s) = N^2}$, as the square of a force must.

**No friction.** As $\gamma\to0$ the noise also vanishes and $\tau\to\infty$. The particle moves at constant velocity for ever, and only the ballistic law remains.

**Simulation.** The circles in the figure come from random numbers and not from the final formula, and they follow the exact curve through both regimes. At $t = \tau$ the formula gives $2e^{-1} = 0.74$ in the units of the figure, below both limits ($1$ and $2$).

## Common mistakes

- **Choosing friction and noise independently.** For a particle in a fluid in equilibrium they are tied by $2\gamma k_\text{B}T$. An independent choice describes a system driven out of equilibrium, as in *active matter*.
- **Averaging the equation too early.** The average of the Langevin equation contains only friction and predicts rest. The physics of the noise appears in quadratic quantities such as $\langle v^2\rangle$.
- **Treating $\xi(t)$ as an ordinary function.** White noise has infinite variance at a point. Only its integrals are meaningful. In a simulation with step $\Delta t$, the impulse has standard deviation $\sqrt{2\gamma k_\text{B}T\,\Delta t}$, proportional to $\sqrt{\Delta t}$ and not to $\Delta t$.
- **Ignoring the inertia of the fluid.** In a liquid the surrounding fluid has a density similar to that of the bead and must be accelerated with it. At times comparable with $\tau$ the drag then depends on the past motion, and correlations decay more slowly than the exponential found here. The long-time value of $D$ is unaffected.

## Connections

The equation refines the diffusive picture of [Brownian motion](brownian-motion.md). The *Fokker-Planck equation* describes the same process through the probability density instead of single trajectories. *Linear response* and the *fluctuation-dissipation theorem* generalize the link between noise and friction. The same mathematics describes the voltage of a capacitor connected to a resistor, whose thermal noise plays the role of $\xi$.
