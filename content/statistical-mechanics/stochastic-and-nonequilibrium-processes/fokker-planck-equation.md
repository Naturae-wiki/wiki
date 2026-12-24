---
id: statistical-mechanics/stochastic-and-nonequilibrium-processes/fokker-planck-equation
title: Fokker-Planck equation
summary: The equation for the probability density of a diffusing variable under drift and noise.
prerequisites: [statistical-mechanics/stochastic-and-nonequilibrium-processes/langevin-equation]
tags: [statistical-mechanics, fokker-planck-equation, diffusion, stochastic-processes, probability-current]
aliases: [equazione di Fokker-Planck]
references:
  - title: Fokker–Planck equation
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Fokker%E2%80%93Planck_equation
    license: CC-BY-SA-4.0
    note: Checked the 1914, 1917 and 1931 dates, the names Smoluchowski, Kolmogorov forward and Klein-Kramers equation, and the extra drift for state-dependent noise.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A particle pushed by random forces has no predictable path, but the probability of finding it in a given place evolves in a perfectly predictable way. The Fokker-Planck equation is the law of that evolution. It replaces an infinite collection of noisy trajectories by a single smooth partial differential equation.

## The idea in words

The [Langevin equation](langevin-equation.md) follows one particle at a time. Release a thousand beads at the same point, each with its own random kicks, and a thousand different trajectories result. Seen from a distance, they form a cloud, and the cloud does two things. It **drifts** as a whole under the systematic forces, and it **spreads** because of the noise. The Fokker-Planck equation contains one term for each effect.

In a confining potential the two effects compete. The force pushes the cloud towards the minimum of the potential, and diffusion spreads it out again. When they balance, the cloud stops changing and takes the form of the Boltzmann distribution, although each bead keeps moving.

Adriaan Fokker in 1914 and Max Planck in 1917 introduced the equation in physics. Andrey Kolmogorov found it independently in 1931, and mathematicians call it the *Kolmogorov forward equation*.

## Precise statement

Let $P(x,t)$ be the probability density of a random variable $x$ at time $t$, so that $P\,\dd x$ is the probability of finding it between $x$ and $x+\dd x$. In one dimension the Fokker-Planck equation is

$$
\frac{\partial P}{\partial t} = -\frac{\partial}{\partial x}\big[A(x)\,P\big] + \frac{\partial^2}{\partial x^2}\big[B(x)\,P\big]
$$

The **drift coefficient** $A$ and the **diffusion coefficient** $B\ge0$ are defined by the change $\Delta x$ of the variable in a short time $\Delta t$, starting from the value $x$:

$$
A(x) = \lim_{\Delta t\to0}\frac{\langle\Delta x\rangle}{\Delta t},\qquad B(x) = \lim_{\Delta t\to0}\frac{\langle\Delta x^2\rangle}{2\Delta t}
$$

If $x$ is a position, $A$ is in $\mathrm{m/s}$ and $B$ in $\mathrm{m^2/s}$. Some books include the factor $\tfrac12$ in the equation and not in the definition of $B$.

The equation is a conservation law for probability,

$$
\frac{\partial P}{\partial t} = -\frac{\partial J}{\partial x},\qquad J = AP - \frac{\partial}{\partial x}(BP)
$$

where $J(x,t)$ is the **probability current**, the net probability crossing the point $x$ per unit time. If $J$ vanishes at the boundaries, the total probability stays equal to one.

**Smoluchowski equation.** The most important case is an overdamped particle with friction coefficient $\gamma$ in a potential energy $U(x)$, in a fluid at temperature $T$. Then $A = -U'(x)/\gamma$ and $B = D = k_\text{B}T/\gamma$, where $U' = \dd U/\dd x$ and $k_\text{B}$ is the Boltzmann constant:

$$
\frac{\partial P}{\partial t} = \frac1\gamma\frac{\partial}{\partial x}\big[U'(x)\,P\big] + D\,\frac{\partial^2P}{\partial x^2}
$$

## Derivation from the Langevin equation

**Step 1: the coefficients.** Integrate the overdamped equation $\gamma\dot x = -U'(x)+\xi(t)$ over a short time $\Delta t$:

$$
\Delta x = -\frac{U'(x)}{\gamma}\,\Delta t + \frac1\gamma\int_t^{t+\Delta t}\xi(s)\,\dd s + \dots
$$

The dots stand for corrections due to the change of $U'$ during the step, which do not affect the limits below. The random force has zero mean and $\langle\xi(s)\xi(s')\rangle = 2\gamma k_\text{B}T\,\delta(s-s')$, so the integral has zero mean and variance $2\gamma k_\text{B}T\,\Delta t$. Therefore

$$
\langle\Delta x\rangle = -\frac{U'}{\gamma}\,\Delta t,\qquad \langle\Delta x^2\rangle = \frac{2k_\text{B}T}{\gamma}\,\Delta t + O(\Delta t^2)
$$

This gives the values of $A$ and $B$ stated above. Since $\Delta x$ is of order $\sqrt{\Delta t}$, the third and higher moments are smaller than $\Delta t$ and contribute nothing in the limit.

**Step 2: the average of any function.** Let $f(x)$ be a smooth function that vanishes at large $|x|$. Expanding $f(x+\Delta x)$ to second order and averaging over the noise and then over $x$ gives

$$
\frac{\dd\langle f\rangle}{\dd t} = \int\left[A\,f' + B\,f''\right]P\,\dd x
$$

**Step 3: integration by parts.** Move the derivatives from $f$ to the other factors, once in the first term and twice in the second. The boundary terms vanish, and the left side is $\int f\,\partial_tP\,\dd x$:

$$
\int f\,\frac{\partial P}{\partial t}\,\dd x = \int f\left[-\frac{\partial}{\partial x}(AP) + \frac{\partial^2}{\partial x^2}(BP)\right]\dd x
$$

This holds for every $f$, so the two factors multiplying $f$ must be equal. That is the Fokker-Planck equation.

## Equilibrium and the approach to it

In a confining potential the stationary solution has zero current. For the Smoluchowski equation $J = 0$ reads $D\,P' = -U'P/\gamma$, or $\dd\ln P/\dd x = -U'/(k_\text{B}T)$. Its solution is the Boltzmann distribution

$$
P_\text{eq}(x) = \frac{1}{Z}\,e^{-U(x)/k_\text{B}T}
$$

with $Z$ the normalization constant. The friction cancels: it sets how fast equilibrium is reached, not what equilibrium is.

To see that the density does approach it, define the free-energy functional $\mathcal F = \int\left(UP + k_\text{B}T\,P\ln P\right)\dd x$, up to a constant that keeps the argument of the logarithm dimensionless. With $\mu = U + k_\text{B}T\ln P$, the current can be written $J = -(P/\gamma)\,\partial\mu/\partial x$. Using $\partial_tP = -\partial_xJ$, conservation of probability and one integration by parts,

$$
\frac{\dd\mathcal F}{\dd t} = \int\mu\,\frac{\partial P}{\partial t}\,\dd x = \int J\,\frac{\partial\mu}{\partial x}\,\dd x = -\gamma\int\frac{J^2}{P}\,\dd x\le0
$$

The free energy decreases until the current is zero everywhere, as the second law requires for a system in contact with a heat bath.

## Worked example: a bead in an optical trap

A focused laser beam holds a bead with a harmonic potential $U = \tfrac12\kappa x^2$ of stiffness $\kappa$. The drift $A = -\kappa x/\gamma$ is linear, and the resulting motion is called the **Ornstein-Uhlenbeck process**. For a bead released at $x_0$ the solution is a Gaussian at all times. Its mean and variance follow from Step 2 with $f = x$ and $f = x^2$, functions for which the boundary terms still vanish because $P$ decays quickly:

$$
\frac{\dd\langle x\rangle}{\dd t} = -\frac\kappa\gamma\langle x\rangle,\qquad \frac{\dd\langle x^2\rangle}{\dd t} = -\frac{2\kappa}\gamma\langle x^2\rangle + 2D
$$

With the relaxation time $\tau_\text{r} = \gamma/\kappa$, the solutions are

$$
\langle x\rangle = x_0\,e^{-t/\tau_\text{r}},\qquad \sigma^2 = \langle x^2\rangle-\langle x\rangle^2 = \frac{k_\text{B}T}{\kappa}\left(1-e^{-2t/\tau_\text{r}}\right)
$$

Take a bead of radius $0.50\unit{\mu m}$ in water at $298\unit K$, for which $\gamma = 8.39\times10^{-9}\unit{kg/s}$, in a trap with $\kappa = 1.0\times10^{-5}\unit{N/m}$. Then $\tau_\text{r} = 0.84\unit{ms}$ and the equilibrium width is $\sqrt{k_\text{B}T/\kappa} = 20.3\unit{nm}$. Release the bead at $x_0 = 60\unit{nm}$, where its potential energy is $4.4\,k_\text{B}T$.

| time | mean | standard deviation $\sigma$ |
|---|---|---|
| $0.1\,\tau_\text{r} = 0.084\unit{ms}$ | $54.3\unit{nm}$ | $8.6\unit{nm}$ |
| $0.5\,\tau_\text{r} = 0.42\unit{ms}$ | $36.4\unit{nm}$ | $16.1\unit{nm}$ |
| $\tau_\text{r} = 0.84\unit{ms}$ | $22.1\unit{nm}$ | $18.9\unit{nm}$ |
| $3\,\tau_\text{r} = 2.5\unit{ms}$ | $3.0\unit{nm}$ | $20.3\unit{nm}$ |

![Left: probability density of the position of a trapped bead released at 60 nm, at 0.1, 0.5 and 1 relaxation times and in equilibrium; it drifts to the centre while it broadens. Right: mean position and band of one standard deviation from the same solution, with the trajectories of three simulated beads](../../../figures/statistical-mechanics/stochastic-and-nonequilibrium-processes/fokker-planck-trapped-bead.svg)

## Checks

**Dimensions.** $\partial_x(AP)$ has units $\mathrm{m^{-1}\cdot(m/s)\cdot m^{-1}}$ and $\partial_x^2(BP)$ has $\mathrm{m^{-2}\cdot(m^2/s)\cdot m^{-1}}$. Both equal $\mathrm{m^{-1}s^{-1}}$, the units of $\partial_tP$.

**No force.** With $U' = 0$ the equation reduces to the [diffusion equation](../../differential-equations/partial-differential-equations/heat-equation.md). In the trap at $t\ll\tau_\text{r}$, expanding the exponential gives $\sigma^2\simeq2(k_\text{B}T/\kappa)(t/\tau_\text{r}) = 2Dt$: the bead has not yet felt the restoring force.

**No noise.** With $B = 0$ only the drift remains. The density is carried along the deterministic motion $\dot x = A(x)$ and does not diffuse.

**Velocity instead of position.** For the free Langevin equation the variable is $v$, with $A = -\gamma v/m$ and $B = \gamma k_\text{B}T/m^2$ for mass $m$. Zero current gives $P\propto e^{-mv^2/2k_\text{B}T}$, the Maxwell-Boltzmann distribution of one velocity component.

## Common mistakes

- **Placing $B$ outside the derivatives.** When $B$ depends on $x$, $\partial_x^2(BP)$ differs from $B\,\partial_x^2P$ and from $\partial_x(B\,\partial_xP)$.
- **Overlooking the meaning of state-dependent noise.** A Langevin equation whose noise strength depends on $x$ is ambiguous until a rule is given for evaluating that strength during a kick. The Itô and Stratonovich rules give different drift terms. In this page the noise is constant and the question does not arise.
- **Equating stationary with equilibrium.** On a ring, or with a source and a sink, a stationary density can carry a constant current $J\ne0$. Equilibrium requires $J = 0$.
- **Reading $J = 0$ as absence of motion.** Beads cross every point continually, equally often in both directions.
- **Using it for large jumps.** The derivation requires changes that shrink with $\Delta t$. A variable that jumps by finite amounts needs a *master equation*.

## Connections

This page builds on the [Langevin equation](langevin-equation.md) and generalizes the diffusion law of [Brownian motion](brownian-motion.md). For position and momentum together, without the overdamped approximation, it becomes the Klein-Kramers equation. *Fluctuation theorems* use it to study the work done on small systems, and the *master equation* is its counterpart for discrete states.
