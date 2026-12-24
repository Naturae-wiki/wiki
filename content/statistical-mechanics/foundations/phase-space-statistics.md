---
id: statistical-mechanics/foundations/phase-space-statistics
title: Phase space and statistical states
summary: Describing a many-particle system by a probability distribution on its phase space.
prerequisites: []
tags: [statistical-mechanics, phase-space, ensembles, liouville]
aliases: [spazio delle fasi e stati statistici, insiemi statistici]
references:
  - title: Ensemble (mathematical physics)
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Ensemble_(mathematical_physics)
    license: CC-BY-SA-4.0
    note: Checked Gibbs's 1902 introduction of ensembles, the ensemble as a density on phase space evolving by Liouville's equation, and the h and N! factors.
  - title: Microcanonical ensemble
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Microcanonical_ensemble
    license: CC-BY-SA-4.0
    note: Checked the energy-shell definition, its thickness varying with the energy gradient, and the phase volume and its derivative.
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

A litre of air at room conditions holds about $2.5\times10^{22}$ molecules. Classical mechanics says that the positions and momenta of all of them at one instant fix the whole future, but nobody can know those numbers, and nobody would want them: thermodynamics needs only a handful of quantities such as energy, pressure and temperature. Statistical mechanics bridges the gap by replacing the unknown exact state with a probability distribution over all the states the system might be in. This page sets up that description, and the rules that the distribution must obey.

## The idea in words

The complete mechanical state of a classical system of $N$ particles, its **microstate**, is a list of $3N$ coordinates and $3N$ momenta. Collect them into one point $\Gamma = (q_1,\dots,q_{3N},p_1,\dots,p_{3N})$ of a $6N$-dimensional space, the **phase space**. As time passes, [Hamilton's equations](../../mechanics/hamiltonian-mechanics/hamiltons-equations.md) move the point along a single trajectory.

What we actually know about the system, its **macrostate**, is much less: perhaps its total energy, its volume and the number of particles. Very many microstates are compatible with that knowledge. Following Gibbs, who introduced the idea in his 1902 book on statistical mechanics, we picture a huge collection of imaginary copies of the system, an **ensemble**, each in a different microstate consistent with the macrostate. The copies form a cloud in phase space. Its density, normalized to one, is a probability distribution, and measurable quantities are averages over it.

The picture to keep in mind is that of a fluid of points flowing through phase space. Each point follows its own Hamiltonian trajectory; the cloud as a whole represents our state of knowledge.

## Precise statement

A **statistical state** of a classical system is a probability density $\rho(q,p,t)$ on phase space, with

$$
\rho \ge 0,\qquad \int \rho(q,p,t)\,\dd\Gamma = 1,\qquad \dd\Gamma = \prod_{i=1}^{3N}\dd q_i\,\dd p_i
$$

The probability that the microstate lies in a region $R$ of phase space at time $t$ is $\int_R\rho\,\dd\Gamma$. Every coordinate–momentum pair $\dd q_i\,\dd p_i$ has units of action, $\mathrm{J\,s}$, so $\rho$ has units of $(\mathrm{J\,s})^{-3N}$. The **ensemble average** of a function $A(q,p)$, such as the kinetic energy or the momentum flux on a wall, is

$$
\langle A\rangle(t) = \int A(q,p)\,\rho(q,p,t)\,\dd\Gamma
$$

A microstate is the special case in which $\rho$ is a Dirac delta at one point. To compare with quantum counting it is convenient to use the dimensionless measure $\dd\Gamma/(N!\,h^{3N})$, with $h$ the Planck constant: each cell of volume $h^{3N}$ then corresponds roughly to one quantum state, and the $N!$ removes the overcounting of permutations of identical particles.

## How a statistical state evolves

**Liouville's equation.** Each copy in the ensemble moves according to Hamilton's equations, and copies are neither created nor destroyed, so $\rho$ obeys a continuity equation in phase space. Because the Hamiltonian flow has zero divergence ([Liouville's theorem](../../mechanics/hamiltonian-mechanics/liouvilles-theorem.md)), this reduces to

$$
\frac{\partial\rho}{\partial t} + \{\rho, H\} = 0
$$

with $\{\cdot,\cdot\}$ the [Poisson bracket](../../mechanics/hamiltonian-mechanics/poisson-brackets.md). Equivalently, $\rho$ is constant along each trajectory: the cloud changes shape but never its local density.

**Equilibrium states.** A system in equilibrium is described by a **stationary** density, $\partial\rho/\partial t = 0$, which requires $\{\rho, H\} = 0$. Any function of the conserved quantities satisfies this, since $\{f(H),H\} = f'(H)\{H,H\} = 0$. For an isolated system whose only relevant conserved quantity is the energy, $\rho = f(H)$.

**The energy shell.** If the energy is known to lie between $E$ and $E + \delta E$, the simplest stationary choice gives equal weight to every phase-space volume element in that range:

$$
\rho = \begin{cases} 1/\big(\Phi(E+\delta E) - \Phi(E)\big) & E \le H \le E + \delta E\\ 0 & \text{otherwise}\end{cases}
$$

where $\Phi(E)$ is the phase volume with $H \le E$. As $\delta E \to 0$ the denominator becomes $\Phi'(E)\,\delta E$; $\Phi'(E)$ is the density of states. This is the **microcanonical ensemble**.

**Where the shell is thick.** Near a point of the surface $H = E$, the shell's thickness measured perpendicular to the surface is $\delta n = \delta E/|\nabla H|$, where $\nabla H$ is the gradient in phase space. Uniform weight in volume therefore means weight $\propto 1/|\nabla H|$ per unit area of the energy surface: the ensemble is denser where the energy changes slowly. Hamilton's equations make the speed of the phase point exactly $|\nabla H|$, since its velocity $(\partial H/\partial p, -\partial H/\partial q)$ has the same length as the gradient. So the microcanonical weight on the surface is proportional to the time a trajectory spends there each time it passes. That link between ensemble and time averages is what the page on the *ergodic hypothesis* examines.

![Left: phase plane of a harmonic oscillator in scaled units; the shell between H = E and H = E + dE is a thin ring, and the dots are spread with equal phase-space weight. Right: the resulting position distribution 1/(π√(A² − x²)), peaked at the turning points, with bars giving the share of the shell in each bin](../../../figures/statistical-mechanics/foundations/oscillator-energy-shell.svg)

## Worked example: one harmonic oscillator

Take a mass $m = 0.1\unit{kg}$ on a spring with angular frequency $\omega = 2\unit{rad/s}$, so $H = p^2/2m + \tfrac12 m\omega^2 x^2$ (see the [harmonic oscillator](../../mechanics/oscillations/harmonic-oscillator.md)), and suppose its energy is known to be $E = 0.2\unit J$ but nothing else. The amplitude is $A = \sqrt{2E/m\omega^2} = \sqrt{0.4/0.4}\unit m = 1\unit m$.

**The energy surface.** $H = E$ is an ellipse with semi-axes $A$ in $x$ and $m\omega A = 0.2\unit{kg\,m/s}$ in $p$. In the scaled variables $x/A$ and $p/(m\omega A)$ of the figure it is a circle, and the microcanonical ensemble spreads uniformly in the angle around it.

**Phase volume.** The area inside the ellipse is $\Phi(E) = \pi A\cdot m\omega A = 2\pi E/\omega = 0.628\unit{J\,s}$. Divided by $h = 6.626\times10^{-34}\unit{J\,s}$ this is about $9.5\times10^{32}$: the number of quantum states below this energy, a reminder of how classical a macroscopic oscillator is.

**Distribution of position.** Writing $x = A\cos\theta$ with $\theta$ uniform on $[0, 2\pi)$, the probability of finding the position in $\dd x$ is $P(x)\,\dd x$ with

$$
P(x) = \frac{1}{\pi\sqrt{A^2 - x^2}},\qquad |x| < A
$$

The probability of $|x| < A/2$ is $\tfrac{2}{\pi}\arcsin\tfrac12 = \tfrac13$: the oscillator spends only a third of its time in the middle half of its range, and two thirds near the turning points, where it moves slowly.

**An average.** $\langle x^2\rangle = A^2\langle\cos^2\theta\rangle = A^2/2 = 0.5\unit{m^2}$, so the mean potential energy is $\tfrac12 m\omega^2\langle x^2\rangle = \tfrac12\times0.1\times4\times0.5\unit J = 0.1\unit J$, exactly half of $E$.

## Checks

**Normalization.** $\int_{-A}^{A}\dd x/(\pi\sqrt{A^2-x^2}) = \tfrac1\pi[\arcsin(x/A)]_{-A}^{A} = 1$.

**Time average.** One oscillator followed for a full period visits the same ellipse, and since $\theta = \omega t$ advances uniformly, the fraction of time spent in $\dd x$ is again $P(x)\,\dd x$. For a one-dimensional system the microcanonical average and the time average coincide, as the shell-thickness argument predicts.

**Density of states.** $\Phi'(E) = 2\pi/\omega$, which is the period $T$. For any one-dimensional system $\Phi'(E) = \oint \dd x/|\dot x| = T(E)$, the time to go once around the orbit, so the two descriptions agree in general, not just for the oscillator.

**Dimensions.** $\Phi = 2\pi E/\omega$ has units $\mathrm{J}/\mathrm{s^{-1}} = \mathrm{J\,s}$, those of an area in the $(x,p)$ plane, and $\Phi/h$ is a pure number.

**Equal sharing.** The mean potential energy equal to $E/2$ agrees with the virial theorem for a quadratic potential, and anticipates [equipartition](../../thermodynamics/kinetic-theory-of-gases/equipartition-of-energy.md) in many-particle systems.

## Common mistakes

- **Confusing phase space with ordinary space.** A gas of $N$ molecules is one point in a $6N$-dimensional space, not $N$ points in three dimensions. The single-particle $(\vec r,\vec p)$ space, used in kinetic theory, is a different object.
- **Taking "uniform on the energy surface" literally.** The microcanonical weight is uniform in phase-space *volume* inside a thin shell; per unit area of the surface it varies as $1/|\nabla H|$.
- **Thinking the ensemble is physical.** The copies are imaginary. They encode what is known about one system; a real system follows one trajectory.
- **Expecting $\rho$ to spread out and "equilibrate" by itself.** By Liouville's theorem the fine-grained density never changes its values along trajectories, so the Gibbs entropy $-k_B\int\rho\ln\rho\,\dd\Gamma$ is constant in time. Approach to equilibrium appears only after coarse-graining, an issue for later pages.
- **Forgetting the $N!$.** Without it the entropy computed from phase volume is not extensive, the root of the Gibbs paradox discussed with the [entropy of mixing](../../thermodynamics/open-and-chemical-systems/entropy-of-mixing.md).

## Connections

The page relies on Hamiltonian mechanics: [Hamilton's equations](../../mechanics/hamiltonian-mechanics/hamiltons-equations.md), [Poisson brackets](../../mechanics/hamiltonian-mechanics/poisson-brackets.md) and [Liouville's theorem](../../mechanics/hamiltonian-mechanics/liouvilles-theorem.md), and on [probability](../../probability-and-statistics/probability/probability-axioms.md) and [random variables](../../probability-and-statistics/probability/random-variables.md). The [Poincaré recurrence theorem](../../mechanics/hamiltonian-mechanics/poincare-recurrence-theorem.md) uses the same volume-preserving flow. The next page, the *ergodic hypothesis*, asks when the time average along one trajectory equals the microcanonical average defined here. Later pages build the microcanonical, canonical and grand canonical ensembles on this framework and connect them to the [entropy](../../thermodynamics/second-law/entropy.md) and [temperature](../../thermodynamics/kinetic-theory-of-gases/temperature-and-molecular-kinetic-energy.md) of thermodynamics.
