---
id: mechanics/nonlinear-dynamics-and-chaos/phase-space
title: Phase space
summary: The space of all instantaneous states of a system; each point fixes the future, and trajectories through it represent the possible evolutions.
prerequisites: []
tags: [dynamical-systems, phase-space, hamiltonian-mechanics]
aliases: [spazio delle fasi]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
references:
  - title: Simple Nature
    author: Benjamin Crowell
    url: https://www.lightandmatter.com/
    license: CC-BY-SA-3.0
    note: Ch. 5, microscopic entropy; checked that a monatomic gas has six phase-space dimensions per atom.
---

The phase space of a system is the set of all its possible states, where a state is the minimum information that, together with the equations of motion, determines the whole future. Representing the evolution as a curve in this space turns questions about motion into questions about geometry.

## States and dimension

A general deterministic system is described by a first-order system of ordinary differential equations

$$
\dot{\vec x} = \vec f(\vec x), \qquad \vec x\in M,
$$

where $\vec x = (x_1,\dots,x_N)$ collects the state variables, $M$ is the phase space (an open subset of $\mathbb{R}^N$ or, more generally, a manifold) and $\vec f$ is the vector field giving the velocity of the state point. A mechanical system with $n$ degrees of freedom, described by [Hamilton's equations](../hamiltonian-mechanics/hamiltons-equations.md), has the $2n$-dimensional phase space of generalised coordinates $q_i$ and conjugate momenta $p_i$, with $\dot q_i = \partial H/\partial p_i$ and $\dot p_i = -\partial H/\partial q_i$. Positions alone are not enough, because a particle at a given place can move off with any velocity. A gas of $N_a$ point atoms in three dimensions therefore has a $6N_a$-dimensional phase space. A higher-order equation is brought to this form by adding derivatives as new variables: $\ddot x = g(x,\dot x)$ becomes $\dot x = v$, $\dot v = g(x,v)$.

## Trajectories and the flow

If $\vec f$ is continuously differentiable (Lipschitz continuity is enough), the Picard–Lindelöf theorem gives a unique solution through every initial state, at least for a finite time. Two consequences follow. **Trajectories never cross**: if two met, the shared point would have two different futures. And the evolution defines a **flow** $\varphi_t: M\to M$, the map that sends an initial state to the state a time $t$ later, with $\varphi_0$ the identity and $\varphi_{t+s} = \varphi_t\circ\varphi_s$. A system whose vector field depends explicitly on time, $\dot{\vec x} = \vec f(\vec x, t)$, is made autonomous by adding $t$ as an extra coordinate with $\dot t = 1$; for a periodic dependence, $t$ can be taken modulo the period, so the phase space becomes $M\times S^1$.

The picture of all trajectories is the **phase portrait**. Its key features are fixed points, where $\vec f = 0$ ([fixed points](fixed-points.md)); closed orbits, which correspond to periodic motion ([limit cycles](limit-cycles.md) when isolated); and invariant sets such as tori or attractors. Tracing these is often more informative than any explicit solution.

## Hamiltonian versus dissipative phase spaces

The divergence $\nabla\cdot\vec f$ measures the local rate of change of phase-space volume carried by the flow. For Hamiltonian systems it is exactly zero, $\sum_i(\partial\dot q_i/\partial q_i + \partial\dot p_i/\partial p_i) = \sum_i(\partial^2 H/\partial q_i\partial p_i - \partial^2 H/\partial p_i\partial q_i) = 0$: this is [Liouville's theorem](../hamiltonian-mechanics/liouvilles-theorem.md). Moreover the energy $H$ is conserved for time-independent $H$, so each trajectory stays on a $(2n-1)$-dimensional energy surface. Dissipative systems, with friction or resistance, have $\nabla\cdot\vec f < 0$ on average: volumes shrink, and trajectories approach lower-dimensional attracting sets. This difference decides which behaviours are possible: attractors exist only in the dissipative case.

## Worked example: the harmonic oscillator

For a mass $m$ on a spring with angular frequency $\omega$, $H = p^2/(2m) + \tfrac12 m\omega^2 x^2$. Each trajectory is an ellipse $H = E$ with semi-axes $A = \sqrt{2E/(m\omega^2)}$ along $x$ and $m\omega A$ along $p$, traversed clockwise. Its enclosed area is

$$
\mathcal{A} = \pi A\cdot m\omega A = \frac{2\pi E}{\omega}.
$$

With $m = 0.5\unit{kg}$, $\omega = 2\unit{s^{-1}}$ and $A = 0.1\unit{m}$, $E = \tfrac12\cdot 0.5\cdot 4\cdot 0.01\unit{J} = 0.01\unit{J}$ and $\mathcal{A} = 2\pi\cdot 0.01/2\unit{J\,s} = 0.0314\unit{J\,s}$. **Dimensional check:** an area in the $(x,p)$ plane has dimensions $[L]\cdot[M][L][T]^{-1}$, that is $[M][L]^2[T]^{-1}$, the same as $\unit{J\,s}$, the unit of action; indeed $\mathcal{A}/2\pi$ is the action variable of the oscillator. For a plane pendulum the portrait is richer: closed curves around the bottom (libration), open curves that wrap around the angle (rotation), and the separatrix through the inverted position dividing the two.

Phase space is also the arena of statistical mechanics, where the probability of macroscopic states is computed by measuring volumes of phase space, and of numerical methods such as [symplectic integrators](../../numerical-analysis/differential-equations/symplectic-integrators.md) that are built to respect its geometry.
