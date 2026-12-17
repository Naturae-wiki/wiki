---
id: numerical-analysis/differential-equations/symplectic-integrators
title: Symplectic integrators
summary: Time-stepping schemes that preserve the geometric structure of Hamiltonian dynamics and conserve energy over long times.
prerequisites: [numerical-analysis/differential-equations/numerical-integration-of-odes]
tags: [numerical-methods, hamiltonian-mechanics, integrators]
aliases: [integratori simplettici]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

For long simulations of conservative systems, a high-order scheme such as RK4 still lets the energy drift steadily. Symplectic integrators accept lower order in exchange for an exact preservation of the phase-space structure, which keeps the energy error bounded for exponentially long times.

## Hamiltonian flow and symplectic maps

A Hamiltonian system $H(q, p)$ evolves as $\dot q = \partial H/\partial p$, $\dot p = -\partial H/\partial q$. Its time evolution map preserves phase-space area (and volume in higher dimensions, Liouville's theorem) and, more strongly, the symplectic two-form $\dd q \wedge \dd p$. A numerical one-step map $(q_n, p_n) \mapsto (q_{n+1}, p_{n+1})$ is symplectic if it has the same property. Such a map is the exact flow of a nearby "shadow" Hamiltonian $\tilde H = H + h^k H_k + \dots$ (where $k$ is the order of the method, an asymptotic series that is close to $H$ for small $h$). The numerical solution therefore conserves $\tilde H$ and the true energy merely oscillates around its initial value with amplitude $O(h^k)$.

## Symplectic Euler and leapfrog

For a separable Hamiltonian $H = p^2/(2m) + V(q)$, the symplectic Euler method updates one variable using the already updated other:

$$
p_{n+1} = p_n - h\,V'(q_n), \qquad q_{n+1} = q_n + h\,\frac{p_{n+1}}{m}
$$

It has order $1$. A symmetric splitting, the velocity Verlet or leapfrog scheme, uses half steps in $p$:

$$
\begin{aligned}
p_{n+1/2} &= p_n - \tfrac h2 V'(q_n), \\
q_{n+1} &= q_n + h\,\frac{p_{n+1/2}}{m}, \\
p_{n+1} &= p_{n+1/2} - \tfrac h2 V'(q_{n+1})
\end{aligned}
$$

This has order $2$, is time reversible, and needs one new force evaluation per step. Higher-order symplectic methods are built by composing leapfrog steps with suitably chosen step lengths.

## Worked example: harmonic oscillator

Take $H = (p^2 + q^2)/2$ with $m = 1$ and $V = q^2/2$, so the energy $E = (p^2 + q^2)/2$ should stay at $0.5$ for $q_0 = 1$, $p_0 = 0$. Use $h = 0.1$.

- Explicit Euler: $q_1 = 1$, $p_1 = -0.1$, so $E_1 = (0.01 + 1)/2 = 0.505$. In general, $E_{n+1} = (1 + h^2) E_n$, hence after $100$ steps $E = 0.5 \times 1.01^{100} \approx 1.35$: the energy has more than doubled and keeps growing exponentially.
- Symplectic Euler: $p_1 = -0.1$, $q_1 = 1 + 0.1(-0.1) = 0.99$, so $E_1 = (0.01 + 0.9801)/2 = 0.49505$, slightly below $0.5$. The energy oscillates within a few percent of $0.5$ (amplitude of order $h/2$) and does not grow.

The phase-space orbits confirm this: Euler spirals outward, symplectic Euler traces a slightly distorted closed ellipse.

**Dimensional check.** $h\,V'$ has dimensions of momentum, and $h\,p/m$ of length, as required.

## Caveats

The guarantee holds for fixed step size: adapting $h$ during the run destroys the symplectic property unless done carefully. Symplectic methods are also not magic for dissipative or chaotic problems over truly infinite times, and they do not remove the phase error, so the computed orbital phase still drifts linearly with time.

## Use in physics

They are the standard tools for celestial mechanics (orbits over millions of years), molecular dynamics (velocity Verlet) and accelerator beam dynamics.
