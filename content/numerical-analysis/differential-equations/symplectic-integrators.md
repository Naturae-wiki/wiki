---
id: numerical-analysis/differential-equations/symplectic-integrators
title: Symplectic integrators
summary: Time-stepping schemes that preserve the geometric structure of Hamiltonian dynamics and conserve energy over long times.
prerequisites: [numerical-analysis/differential-equations/numerical-integration-of-odes]
tags: [numerical-methods, hamiltonian-mechanics, integrators]
aliases: [integratori simplettici]
references:
  - title: "Symplectic integrator"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Symplectic_integrator"
    license: "CC-BY-SA-4.0"
    note: "Separable Hamiltonians, conserved perturbed Hamiltonian, orders of symplectic Euler and Verlet, higher-order methods."
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Follow a planet round its star for a million orbits, or a protein through a billion time steps, and a strange thing happens: a method that is *less* accurate on each step can give a far better answer. An ordinary scheme makes a small error in the energy, always with the same sign, and after many orbits the planet has drifted inward or outward. A **symplectic integrator** makes an error too, but one that comes and goes, because the scheme respects the geometry of mechanics. The picture to keep in mind is a patch of ink on the plane of position and momentum: the exact motion stirs and stretches the patch but never changes its area. A symplectic method keeps the area exactly, step by step, and this rules out the slow spiral that ruins other schemes.

## What "symplectic" means

Take one degree of freedom with position $q$ (in $\mathrm{m}$), momentum $p$ (in $\mathrm{kg\,m/s}$) and energy function $H(q, p)$. [Hamilton's equations](../../mechanics/hamiltonian-mechanics/hamiltons-equations.md) are

$$
\dot q = \frac{\partial H}{\partial p}, \qquad \dot p = -\frac{\partial H}{\partial q}.
$$

By [Liouville's theorem](../../mechanics/hamiltonian-mechanics/liouvilles-theorem.md) this motion preserves area in the $(q, p)$ plane. A numerical step of length $h$ is a map $(q, p) \mapsto (q', p')$, and it is **symplectic**, in one degree of freedom, when it does the same, that is when its Jacobian determinant is one:

$$
\frac{\partial q'}{\partial q}\frac{\partial p'}{\partial p} - \frac{\partial q'}{\partial p}\frac{\partial p'}{\partial q} = 1 .
$$

With several degrees of freedom the condition is stronger than preserving volume: the sum of the areas projected on each $(q_i, p_i)$ plane must be conserved. This is the [symplectic structure](../../mechanics/hamiltonian-mechanics/symplectic-structure.md) of phase space.

## Building the method: kick and drift

Suppose $H = p^2/(2m) + V(q)$, with mass $m$ and potential energy $V$. Each half of $H$ alone gives a motion that can be solved exactly:

- with $V$ alone, the position is frozen and the momentum changes at a constant rate, a **kick** $p' = p - h\,V'(q)$;
- with $p^2/(2m)$ alone, the momentum is frozen and the particle coasts, a **drift** $q' = q + h\,p/m$.

A kick has $\partial q'/\partial q = 1$, $\partial q'/\partial p = 0$ and $\partial p'/\partial p = 1$, so its determinant is $1$, whatever $V$ is. The same holds for a drift. Geometrically, each is a shear, which slides layers past one another without changing area. Determinants multiply when maps are composed, so *any* sequence of kicks and drifts is symplectic.

One kick followed by one drift is the **symplectic Euler** method, of order 1:

$$
p_{n+1} = p_n - h\,V'(q_n), \qquad q_{n+1} = q_n + h\,\frac{p_{n+1}}{m}.
$$

It differs from explicit Euler only in using the *new* momentum in the second formula. A symmetric arrangement, half a kick, a drift and another half kick, is the **leapfrog** or *velocity Verlet* method:

$$
\begin{aligned}
p_{n+1/2} &= p_n - \tfrac h2 V'(q_n), \\
q_{n+1} &= q_n + h\,\frac{p_{n+1/2}}{m}, \\
p_{n+1} &= p_{n+1/2} - \tfrac h2 V'(q_{n+1}).
\end{aligned}
$$

Read backwards with $-h$ it is the same method: it is time-reversible, as Newton's equations are. This symmetry removes the odd powers of $h$ from the global error, which makes the order 2. The force at the end of one step is reused at the start of the next, so each step costs a single force evaluation, against four for RK4. Longer symmetric sequences give symplectic methods of order 4 and higher.

## Why the energy does not drift

The numerical points follow, almost exactly, the motion of a *slightly different* Hamiltonian system. This **shadow Hamiltonian** has the form $\tilde H = H + h^k H_k + \dots$, where $k$ is the order of the method. The series generally does not converge, but cut off suitably it is conserved with an error that is exponentially small in $1/h$. Since $\tilde H$ stays put and $H$ differs from it by about $h^k$, the true energy can only wobble within a band of that width.

For the [harmonic oscillator](../../mechanics/oscillations/harmonic-oscillator.md) this can be seen exactly. Use units in which $m$ and the angular frequency are $1$, so $H = \tfrac12(p^2 + q^2)$ and $V' = q$. One symplectic Euler step is $p' = p - hq$, $q' = q + hp'$. Consider

$$
\tilde H = \tfrac12\left(p^2 + q^2 - h\,pq\right).
$$

After the step, $2\tilde H' = p'^2 + q'(q' - hp') = p'^2 + q'q$, since $q' - hp' = q$. Substituting $q' = q + hp'$ gives $p'(p' + hq) + q^2 = p'p + q^2$, because $p' + hq = p$. Finally $p'p + q^2 = p^2 - hpq + q^2 = 2\tilde H$. The quantity is conserved exactly, for every step. Its level curves are closed ellipses when $h < 2$, so the orbit cannot spiral.

![Left: about one period of an oscillator with $h = 0.3$; explicit Euler (circles) spirals outward while symplectic Euler (squares) stays on a closed, slightly tilted ellipse close to the exact circle. Right: energy over 125 large steps, $h = 0.8$; the leapfrog energy oscillates between 0.42 and 0.50 without drifting, while RK4 (dashed) loses energy steadily, down to 0.33.](../../../figures/numerical-analysis/differential-equations/symplectic-oscillator.svg)

## Worked example: three schemes on an oscillator

Start from $q_0 = 1$, $p_0 = 0$, so that $H = 0.5$, with $h = 0.1$ in the same units.

**Explicit Euler.** $q_1 = 1 + 0.1\times0 = 1$ and $p_1 = 0 - 0.1\times1 = -0.1$, so $H_1 = \tfrac12(0.01 + 1) = 0.505$. In general $H_{n+1} = (1 + h^2)H_n$. After $100$ steps, at $t = 10$ or about $1.6$ periods, $H = 0.5\times1.01^{100} = 1.35$. The energy has more than doubled.

**Symplectic Euler.** $p_1 = -0.1$ and $q_1 = 1 + 0.1\times(-0.1) = 0.99$, so $H_1 = \tfrac12(0.01 + 0.9801) = 0.49505$. Since $\tilde H = 0.5$ for ever and $|pq| \le H$, the energy stays between $0.5/1.05 = 0.476$ and $0.5/0.95 = 0.526$ after any number of steps.

**Leapfrog.** $p_{1/2} = -0.05$, $q_1 = 1 - 0.005 = 0.995$, $p_1 = -0.05 - 0.05\times0.995 = -0.09975$, and $H_1 = 0.499988$. Here the conserved quantity is $\tfrac12\left[p^2 + (1 - h^2/4)\,q^2\right]$, and the energy never leaves the band from $0.49875$ to $0.5$. The error is $0.25\%$, against about $5\%$ for symplectic Euler: second order against first.

**And RK4?** For small $h$ it multiplies the energy by about $1 - h^6/72$ at each step. At $h = 0.1$ that is a loss of only $0.014\%$ over $10\,000$ steps, much better than leapfrog. But the loss accumulates. At $h = 0.8$, the right panel of the figure, a third of the energy is gone after $125$ steps. The advantage of symplectic methods shows for long runs and large steps.

## A real time step

In molecular simulations the fastest motion is often the vibration of a bond to hydrogen, with a period of about $10\unit{fs}$, so $\omega = 2\pi/10 = 0.628\unit{fs^{-1}}$. In ordinary units the results above hold with $h$ replaced by the pure number $\omega h$. For leapfrog with $h = 1\unit{fs}$, $\omega h = 0.628$ and the energy of that vibration wobbles by $(\omega h)^2/4 = 9.9\%$, without drifting. The frequency comes out too high by about $(\omega h)^2/24 = 1.6\%$. Beyond $\omega h = 2$, here $h = 3.2\unit{fs}$, the ellipse opens into a hyperbola and the method is unstable.

## Common mistakes and limits

- **"Symplectic methods conserve energy exactly."** They conserve area exactly and energy only within a band.
- **"Good energy means a good trajectory."** The timing error remains. For leapfrog with $\omega h = 0.1$ the phase runs ahead by $0.42$ radians after $t = 1000/\omega$, and this grows linearly with time. In a chaotic system the computed path soon departs from the true one, although its statistics can still be right.
- **Changing the step on the fly.** Choosing $h$ from the current state at each step generally breaks the symplectic property, and the drift returns. Schemes with variable steps need special design.
- **Using the old momentum in the drift.** This one-character slip turns symplectic Euler back into explicit Euler.
- **Friction and driving.** With dissipation there is no conserved area to protect, and the argument above no longer applies. A driving force that depends only on time and position still preserves area, but the energy itself then changes.
- **Non-separable Hamiltonians.** If $H$ is not a sum of a function of $p$ and a function of $q$, simple kicks and drifts are not available, and symplectic schemes are usually implicit.

**Dimensional check.** $h\,V'$ is a time multiplied by a force, a momentum; $h\,p/m$ is a time multiplied by a velocity, a length.

## Connections

The page builds on [numerical integration of ODEs](numerical-integration-of-odes.md), where order and stability are defined. Velocity Verlet is the standard engine of [molecular dynamics](../../computational-physics/computational-methods/molecular-dynamics.md), and similar splittings are used for planetary orbits and for particle beams in accelerators. Repeated kicks and drifts are also interesting in themselves: with a sine-shaped force they give the [standard map](../../mechanics/nonlinear-dynamics-and-chaos/standard-map.md), a classic model of [Hamiltonian chaos](../../mechanics/nonlinear-dynamics-and-chaos/hamiltonian-chaos.md).
