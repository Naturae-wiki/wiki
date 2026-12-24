---
id: fluid-dynamics/instabilities-and-turbulence/transition-to-turbulence
title: Transition to turbulence
summary: "The routes by which a laminar flow becomes irregular and chaotic as the Reynolds number grows."
prerequisites: [fluid-dynamics/viscous-fluids/reynolds-number]
tags: [fluid-dynamics, turbulence, instability, bifurcation, reynolds-number]
aliases: [transizione alla turbolenza, transizione laminare-turbolento]
references:
  - title: "Laminar–turbulent transition"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Laminar%E2%80%93turbulent_transition"
    license: "CC-BY-SA-4.0"
    note: "Checked: Reynolds's dye experiment, pipe transition from about Re = 2000 and delayed to 40000 with great care, small boundary-layer disturbances, turbulent spots."
  - title: "Tollmien–Schlichting wave"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Tollmien%E2%80%93Schlichting_wave"
    license: "CC-BY-SA-4.0"
    note: "Checked: waves in boundary layers, viscosity lets them extract energy from the main flow, growth downstream, three-dimensional breakdown into spreading spots."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Open a tap slightly and the water falls as a clear, glassy thread. Open it more and the thread becomes rough and unsteady. In 1883 Osborne Reynolds made the change visible by letting a thin line of dye into water flowing through a glass tube. At low speed the line stayed straight from end to end. Above a certain speed it burst, at some distance from the inlet, into a cloud of eddies. The smooth flow does not cease to be a solution of the equations of motion. It ceases to be the one that nature follows.

## The idea in words

Every real flow is disturbed all the time: by a rough wall, a vibration, a noise. The question is what the flow does with a disturbance. Two effects compete. Viscosity wears it down. The main flow, which has kinetic energy to spare, can feed it. The [Reynolds number](../viscous-fluids/reynolds-number.md) measures the second against the first, so at low values all disturbances die, and at high values some survive.

How they survive differs from one flow to another, and there is no single road to turbulence. It helps to keep two pictures in mind.

- **A soft slope.** Beyond a critical value, the smooth flow is unstable to even the tiniest disturbance. It is replaced by a slightly different, still orderly flow. That one becomes unstable in its turn, and so on, until the motion is chaotic.
- **A ledge.** The smooth flow remains stable to small disturbances, but a push that is large enough sends it over the edge into turbulence at once.

## When every disturbance dies

Let $\vec U(\vec r)$ be a steady flow of an incompressible fluid of kinematic viscosity $\nu$ between walls that are fixed or slide steadily along themselves, and $\vec U + \vec u$ another flow with the same boundary values, so that $\vec u = 0$ at the walls. We do *not* assume that $\vec u$ is small. Subtract the [Navier-Stokes equations](../viscous-fluids/navier-stokes-equations.md) of the two flows:

$$
\frac{\partial\vec u}{\partial t} + (\vec U\cdot\nabla)\vec u + (\vec u\cdot\nabla)\vec U + (\vec u\cdot\nabla)\vec u = -\frac1\rho\nabla p' + \nu\nabla^2\vec u,\qquad \nabla\cdot\vec u = 0,
$$

where $p'$ is the difference of the pressures. Take the scalar product with $\vec u$ and integrate over the volume. We assume that $\vec u$ and $p'$ are periodic, or vanish, in the directions without walls.

- The second and fourth terms are $\vec U\cdot\nabla(\tfrac12u^2)$ and $\vec u\cdot\nabla(\tfrac12u^2)$. Both velocities have zero divergence, so these are divergences of $\tfrac12u^2\vec U$ and $\tfrac12u^2\vec u$. Their integrals become fluxes through the boundary and vanish.
- The pressure term is $-\nabla\cdot(p'\vec u)/\rho$ and vanishes in the same way.
- In the viscous term $\vec u\cdot\nabla^2\vec u = \nabla\cdot(\dots) - \sum_{ij}(\partial u_i/\partial x_j)^2$, and only the last part survives.

With $E = \int\tfrac12u^2\,\dd V$, the kinetic energy of the disturbance per unit density, what remains is the **Reynolds-Orr equation**:

$$
\frac{\dd E}{\dd t} = -\int\sum_{ij}u_iu_j\frac{\partial U_i}{\partial x_j}\,\dd V - \nu\int\sum_{ij}\left(\frac{\partial u_i}{\partial x_j}\right)^2\dd V .
$$

The first term is the energy drawn from the main flow, and the second is the loss by friction. The nonlinear term has dropped out: it hands energy from one part of the disturbance to another, but creates none.

**A sufficient condition.** Apply this to a fluid between plates at distance $h$ that slide with relative speed $U$ (*Couette flow*). The only gradient is $\partial U_x/\partial y = U/h$. Since $|u_xu_y| \le \tfrac12(u_x^2 + u_y^2) \le \tfrac12u^2$, the first term is at most $(U/h)E$. In the second, a function that vanishes at $y = 0$ and $y = h$ satisfies $\int(\partial u/\partial y)^2\dd y \ge (\pi^2/h^2)\int u^2\,\dd y$, with equality for $\sin(\pi y/h)$. The loss is therefore at least $2\nu(\pi^2/h^2)E$. Hence

$$
\frac{\dd E}{\dd t} \le \left(\frac Uh - \frac{2\pi^2\nu}{h^2}\right)E .
$$

If $\mathrm{Re} = Uh/\nu < 2\pi^2 \approx 20$, the energy of *every* disturbance, large or small, falls to zero at least exponentially. The estimate is crude: the best possible bound is about 83. Above it a disturbance may gain energy, but this does not mean that it will do so for ever. In experiments, turbulence in this flow maintains itself only above some $1300$.

## Above the threshold: an amplitude equation

Suppose that a single form of disturbance is close to neutral, with amplitude $A \ge 0$. Landau proposed describing it by an equation in powers of $A$. For many flows symmetry forbids even powers, and then

$$
\frac{\dd A}{\dd t} = rA + bA^3 + \dots
$$

Here $r$, in $\mathrm{s^{-1}}$, is the growth rate of a very small disturbance. It is negative below a critical Reynolds number $\mathrm{Re}_\text{c}$ and positive above it. The sign of $b$ makes all the difference.

**Supercritical case, $b < 0$.** For $r > 0$ the growth stops at $A = \sqrt{r/|b|}$. Near $\mathrm{Re}_\text{c}$, where $r \propto \mathrm{Re} - \mathrm{Re}_\text{c}$, the new flow departs from the old one gradually, as $\sqrt{\mathrm{Re} - \mathrm{Re}_\text{c}}$. If $\mathrm{Re}$ is lowered it goes back by the same path.

**Subcritical case, $b > 0$.** Now the cubic term helps the disturbance, and a further term is needed to stop it. In suitable units, $\dd A/\dd t = rA + A^3 - A^5$. The steady states other than $A = 0$ satisfy

$$
A^4 - A^2 - r = 0 \quad\Rightarrow\quad A^2 = \frac{1 \pm\sqrt{1 + 4r}}{2} .
$$

For $-\tfrac14 < r < 0$ both roots are positive. The larger is stable, and the smaller is a *threshold*. At $r = -0.1$ the threshold is $A = 0.34$ and the upper state $A = 0.94$. A disturbance of $0.33$ dies, one of $0.35$ grows to $0.94$. The transition is sudden, and there is hysteresis: once established, the upper state persists until $r$ falls below $-\tfrac14$.

![Steady amplitudes of a disturbance against the control parameter; arrows show how the amplitude changes in time. Left: the smooth flow gives way gradually to a new flow. Right: to the left of r = 0 the smooth flow survives small disturbances but not those above the dashed threshold, which lead at once to the upper state](../../../figures/fluid-dynamics/instabilities-and-turbulence/gradual-and-sudden-onset.svg)

## Routes seen in real flows

**A sequence of instabilities.** Fluid between two cylinders, with the inner one turning, and a layer heated from below follow the first picture. First regular vortices or rolls appear, then these begin to oscillate, then they become irregular. Landau imagined that turbulence was the sum of very many independent oscillations, added one by one. Ruelle and Takens showed in 1971 that this is not needed: after a few steps the motion can already lie on a [strange attractor](../../mechanics/nonlinear-dynamics-and-chaos/strange-attractors.md), irregular and unpredictable. Experiments on both systems support the view that few steps are enough.

**Waves in a boundary layer.** In the laminar layer on a flat plate, very small waves travelling downstream, called *Tollmien-Schlichting waves*, begin to grow when the Reynolds number based on the displacement thickness $\delta^*$ exceeds about 520. Viscosity plays a surprising part here: it shifts the phase between the components of the velocity, and so *allows* the wave to extract energy. As the wave is carried along it grows, becomes three-dimensional and breaks down into spots of turbulence, which spread and merge. If the stream is noisy or the wall rough, disturbances are large from the start and the stage of waves is skipped (*bypass* transition).

**Pipes.** Laminar flow in a circular pipe follows the second picture in an extreme form. As far as calculations and experiments tell, it is stable to infinitely small disturbances at *every* Reynolds number. The threshold amplitude, however, becomes smaller as $\mathrm{Re}$ grows. In ordinary pipes the unavoidable disturbances exceed it above about $2000$, while with great care laminar flow has been kept up to values tens of times higher. Near the lower limit turbulence comes in isolated patches called *puffs*, tens of diameters long, carried along by the flow. A puff may decay or split into two, at unpredictable moments. Turbulence lasts if splitting is the more frequent, and experiments put the balance at $\mathrm{Re} \approx 2040$, with an uncertainty of about 20. So a critical value does exist for pipes, but it is a statistical property of many puffs, not the threshold of an instability of the smooth flow.

## Worked example: air along a plate

Air with $\nu = 1.5\times10^{-5}\unit{m^2/s}$ flows at $U = 10\unit{m/s}$ along a smooth plate. For the laminar layer, $\delta^* = 1.72\,x/\sqrt{\mathrm{Re}_x}$ with $\mathrm{Re}_x = Ux/\nu$, so $U\delta^*/\nu = 1.72\sqrt{\mathrm{Re}_x}$. It reaches 520 when

$$
\mathrm{Re}_x = \left(\frac{520}{1.72}\right)^2 = 9.1\times10^4,\qquad x = \frac{\nu\,\mathrm{Re}_x}{U} = 0.14\unit{m} .
$$

Yet the layer becomes turbulent only at $\mathrm{Re}_x$ of some hundreds of thousands. For $5\times10^5$ this is $x = 0.75\unit{m}$. Between the two points the waves are growing. Engineers often place transition where the amplitude computed by linear theory has grown by a factor of about $e^9 \approx 8000$. This is an empirical rule for quiet streams, not a law.

**A film of oil.** Oil with $\nu = 1\times10^{-4}\unit{m^2/s}$ fills a gap of $0.10\unit{mm}$ between plates sliding at $5\unit{m/s}$. $\mathrm{Re} = 5$, less than $20$: whatever shakes the machine, the film returns to laminar flow.

## Checks

- **Dimensions.** $U/h$ and $\nu/h^2$ are both in $\mathrm{s^{-1}}$. Their ratio is the Reynolds number.
- **No main flow.** With $\vec U = 0$ the Reynolds-Orr equation leaves only the loss: a fluid in a closed vessel comes to rest.
- **No viscosity.** With $\nu = 0$ the sufficient condition can never be met.

## Common mistakes and limits

- **Quoting $2000$ or $2300$ as a universal number.** It refers to pipes, with diameter and mean speed. Other flows have other values.
- **Taking "linearly stable" to mean "laminar".** The pipe is the counterexample.
- **Thinking that instability is turbulence.** The first instability often leads to a new regular flow.
- **Assuming that viscosity always stabilizes.** In boundary layers it makes the waves possible.
- **Trusting the amplitude equation far from $r = 0$.** It holds for one dominant disturbance of small amplitude. In a pipe, where $r$ stays negative and turbulence is patchy, it is only a picture.

## Connections

The page takes up the question left open by the [Reynolds number](../viscous-fluids/reynolds-number.md). The two onsets are examples of [bifurcations](../../mechanics/nonlinear-dynamics-and-chaos/bifurcations.md). Particular first instabilities have their own pages: *Kelvin-Helmholtz*, *Rayleigh-Taylor* and *Rayleigh-Bénard*. What fully developed turbulence looks like, and what is universal in it, is the subject of the *Kolmogorov cascade*.
