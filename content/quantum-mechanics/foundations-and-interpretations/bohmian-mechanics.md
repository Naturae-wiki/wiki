---
id: quantum-mechanics/foundations-and-interpretations/bohmian-mechanics
title: Bohmian mechanics
summary: Hidden variable theory where particles have definite trajectories guided by the wave function.
prerequisites:
  - quantum-mechanics/foundations-and-interpretations/measurement-problem
tags: [quantum-mechanics, foundations, pilot-wave, hidden-variables, nonlocality]
aliases: [meccanica bohmiana, teoria di de Broglie-Bohm, teoria dell'onda pilota]
references:
  - title: "Justifying Born's rule using deterministic chaos, decoherence, and the de Broglie-Bohm quantum theory"
    author: Aurélien Drezet
    url: https://arxiv.org/abs/2109.09353
    license: CC-BY-4.0
    note: Checked the dates 1927 and 1952, the debate on typicality against relaxation to quantum equilibrium, and the circularity objection.
  - title: Real surreal trajectories in pilot-wave hydrodynamics
    author: V. Frumkin, D. Darrow, J. W. M. Bush, W. Struyve
    url: https://arxiv.org/abs/2205.10628
    license: CC-BY-4.0
    note: Checked the guidance equation, the quantum potential, the two-slit trajectories, weak measurements and the 1992 objection of Englert, Scully, Süssmann and Walther.
  - title: Arrival-time distributions as a probe of the preferred foliation in relativistic Bohmian mechanics
    author: Arnaud Amblard, Aurélien Drezet
    url: https://arxiv.org/abs/2604.17507
    license: CC-BY-4.0
    note: Checked the role of a preferred foliation in relativistic versions, and the spinor form of the velocity with its possible extra spin term.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

In an interference experiment with single electrons, each electron makes one small spot on the screen, and the spots add up to a pattern of fringes. The simplest reading is that there are both particles and a wave: the wave passes through both slits, each particle passes through one, and the wave steers the particles. Bohmian mechanics, also called the de Broglie-Bohm or pilot-wave theory, turns this reading into precise equations. It has no collapse and no special role for measurement, and for non-relativistic particles, given one assumption about initial positions, it gives the same statistics of measurement results as ordinary quantum mechanics.

## The idea in words

The [measurement problem](measurement-problem.md) arises if the wave function is the whole description of a system and always obeys the Schrödinger equation. After a measurement the wave function then contains all the results at once. Bohmian mechanics keeps the equation and denies that the wave function is the whole description. A system also has an actual configuration: every particle has a position at every moment, whether or not anyone looks.

Think of a leaf on a river that splits into two arms. The water flows into both, but the leaf ends in one. The wave function plays the part of the river and the leaf is the particle. A pointer on an instrument is made of particles, so it too is in one place. The comparison fails in one respect: for several particles the "river" flows in the space of all their coordinates together, not in ordinary space.

## Precise statement

Consider $N$ spinless particles with masses $m_k$ (kg) and actual positions $\vec Q_1,\dots,\vec Q_N$ (m). The theory has two laws and one statistical assumption.

1. **Wave.** The wave function $\psi(\vec q_1,\dots,\vec q_N,t)$ always obeys the *Schrödinger equation*.
2. **Guiding equation.** Each particle moves with the velocity
$$
\frac{\dd\vec Q_k}{\dd t} = \vec v_k = \frac{\hbar}{m_k}\,\mathrm{Im}\,\frac{\nabla_k\psi}{\psi}\bigg|_{(\vec Q_1,\dots,\vec Q_N,\,t)}
$$
where $\nabla_k$ is the gradient with respect to $\vec q_k$.
3. **Quantum equilibrium.** In an ensemble of systems with wave function $\psi$, the configurations are distributed with density $|\psi|^2$.

The laws are deterministic: $\psi$ and the positions at one time fix both at all later times. Probability enters only through ignorance of the initial positions, which are the "hidden variables" of the theory. The name is odd, because positions are exactly what experiments show.

## Where the guiding equation comes from

**From the current.** Take one particle on a line, with density $\rho = |\psi|^2$ and probability current $j = (\hbar/m)\,\mathrm{Im}(\psi^*\partial_x\psi)$. The Schrödinger equation implies the continuity equation $\partial_t\rho+\partial_xj = 0$. A fluid of density $\rho$ moving with velocity $v$ has current $\rho v$. The simplest velocity that carries the density along with the wave is therefore
$$
v = \frac j\rho = \frac{\hbar}{m}\,\frac{\mathrm{Im}(\psi^*\partial_x\psi)}{\psi^*\psi} = \frac\hbar m\,\mathrm{Im}\,\frac{\partial_x\psi}{\psi}
$$
Write $\psi = R\,e^{\mathrm iS/\hbar}$ with real $R$ and $S$. Then $\partial_x\psi/\psi = \partial_xR/R+\mathrm i\,\partial_xS/\hbar$, and $v = \partial_xS/m$. This is the relation between velocity and action of the classical [Hamilton-Jacobi equation](../../mechanics/hamiltonian-mechanics/hamilton-jacobi-equation.md).

**Why the statistics stay right.** Let $P(x,t)$ be the density of an ensemble of particles that follow the guiding equation. Particles are neither created nor lost, so $\partial_tP+\partial_x(Pv) = 0$. The density $|\psi|^2$ satisfies the same equation with the same $v$. If $P = |\psi|^2$ at one time, the two are equal at all times. This property is called **equivariance**. It holds for $N$ particles too, with a sum over all coordinates.

**The quantum potential.** Insert $\psi = Re^{\mathrm iS/\hbar}$ in the Schrödinger equation with potential energy $V$ and take the real part. The result is the Hamilton-Jacobi equation with an extra term:
$$
\partial_tS+\frac{(\partial_xS)^2}{2m}+V+Q = 0,\qquad Q = -\frac{\hbar^2}{2m}\frac{\partial_x^2R}{R}
$$
Differentiating along a trajectory gives $m\,\dd^2X/\dd t^2 = -\partial_x(V+Q)$. Here $X(t)$ is the position of the particle. The form is Newtonian, but the initial velocity is not free: the guiding equation fixes it.

## Worked example: a spreading packet

Take a free electron with the Gaussian packet $\psi\propto\exp\!\big[-x^2/4\sigma_0^2(1+\mathrm it/\tau)\big]$, where $\sigma_0$ is the initial standard deviation of $|\psi|^2$ and $\tau = 2m\sigma_0^2/\hbar$. The logarithmic derivative is $-x/[2\sigma_0^2(1+\mathrm it/\tau)]$. Its imaginary part, multiplied by $\hbar/m = 2\sigma_0^2/\tau$, gives
$$
\frac{\dd X}{\dd t} = \frac{X\,t}{\tau^2+t^2}\quad\Longrightarrow\quad X(t) = X_0\sqrt{1+t^2/\tau^2}
$$
Every trajectory scales with the width of the packet. For $\sigma_0 = 50\unit{nm}$, $\tau = 4.32\times10^{-11}\unit s$. An electron that starts at $X_0 = 50\unit{nm}$ is at first at rest. After $1.0\unit{ns}$ it is at $1.16\unit{\mu m}$ and moves at nearly $X_0/\tau = 1.16\times10^3\unit{m/s}$. The electron that starts at the centre stays there. The final velocities $X_0/\tau$ have a spread $\sigma_0/\tau = \hbar/2m\sigma_0$, exactly the momentum spread of the packet divided by $m$. What a time-of-flight experiment calls "the momentum" has been produced by the motion; it is not the initial velocity times $m$.

## Two slits

With two such packets, side by side, the trajectories of the figure appear. Each particle comes from one slit. The arrivals bunch in the bright fringes because the velocity depends on the total wave, including the part that came through the other slit.

![Left: Bohmian trajectories behind two Gaussian slits centred at ±4 initial widths, with time in units of τ; solid lines start at the upper slit, dashed lines at the lower one, and none crosses the dotted midline. Right: the arrival points at 5τ, circles from the upper slit and squares from the lower, beside the density |ψ|² with its fringes](../../../figures/quantum-mechanics/foundations-and-interpretations/bohmian-two-slit-trajectories.svg)

On a line trajectories cannot cross, because the velocity is a single-valued function of position and time. Here the symmetry of the wave gives zero velocity on the midline. So every particle in the upper half of the screen came through the upper slit, which ordinary quantum mechanics would not say.

## What happens in a measurement

Let $x$ be the coordinate of the system and $y$ that of a pointer. The interaction produces $\Psi = \sum_ac_a\,\phi_a(x)\,\chi_a(y)$, where the $c_a$ are amplitudes, the $\phi_a$ are normalized system states and the normalized pointer packets $\chi_a$ do not overlap. The actual pointer position $Y$ lies in the support of one packet, say $\chi_b$. The probability of this is the integral of $|\Psi|^2$ over that region, $|c_b|^2$: the Born rule.

For this $Y$ all other terms vanish, and the guiding equation for the system uses $\phi_b$ alone. The empty branches still exist, but [decoherence](../open-systems/decoherence.md) makes it practically impossible for them to overlap with the occupied one again. The system then behaves as if the state had collapsed.

Not every measurement reveals a value that was there before. For a particle with spin the wave function is a spinor $\psi$, and the simplest choice of velocity is $(\hbar/m)\,\mathrm{Im}(\psi^\dagger\nabla\psi)/\psi^\dagger\psi$. (Some authors add a spin term, which leaves the statistics $|\psi|^2$ unchanged.) In an idealized Stern-Gerlach magnet and for a symmetric packet in an equal superposition, a particle that starts above the midplane leaves in the upper beam. If the field gradient is reversed, so that spin up is deflected downwards, the same initial position gives the opposite spin. The result belongs to the particle *and* the apparatus. This is how the theory complies with the *Kochen-Specker theorem*.

## Checks

**Stationary states.** Without spin, the ground state of hydrogen has a real wave function apart from a phase that depends only on time. Then $\vec v = 0$: the electron is at rest, and the force from $Q$ balances the Coulomb force. The kinetic energy measured in experiments is contained in $Q$.

**Classical limit.** Where the forces from $Q$ are negligible compared with those from $V$, the trajectories are Newtonian.

**Dimensions.** $\hbar/m$ has units $\mathrm{m^2/s}$, and dividing by a length gives a velocity.

## The case for the theory

Supporters give three main reasons. Measurement is an ordinary process, described by the same laws as everything else, so the word does not appear in the axioms. There is a clear account of what exists. And the theory is a counterexample to the claim that quantum phenomena make a description in terms of definite trajectories impossible. Its nonlocality also led John Bell to ask whether every such theory must be nonlocal, the question answered by *Bell's theorem*.

## The main objections

- **Nonlocality.** In an entangled state, $\vec v_1$ depends on the position of particle 2 at the same instant, however far away. In quantum equilibrium this cannot be used to send signals, but "the same instant" requires a preferred way of slicing spacetime. Relativistic versions exist and typically add such a slicing. Critics see a conflict with the spirit of relativity. Supporters reply that Bell's theorem makes some nonlocality hard to avoid.
- **Extra structure.** The empty branches never disappear. Defenders of the *many-worlds interpretation* argue that these branches already contain observers, so the particles are superfluous. Bohmians answer that matter consists of the particles, not of the wave.
- **Strange trajectories.** In 1992 Englert, Scully, Süssmann and Walther described interferometers in which the trajectory disagrees with the record of a which-way detector, and called the paths "surrealistic". The replies attribute the disagreement to classical expectations about what such a detector shows.
- **Origin of $|\psi|^2$.** Equivariance preserves the distribution but does not explain it. Some authors argue that it is typical of possible initial conditions. Others derive an approach to equilibrium, as in statistical mechanics. Both routes are debated.
- **Particle physics.** Processes that create and destroy particles need extensions. Several have been proposed, and none is generally accepted.

## Common mistakes

- **"Bell's theorem excludes it."** The theorem excludes *local* hidden variables; this theory is openly nonlocal.
- **"It restores classical physics."** The velocity is dictated by a wave on configuration space, and the forces do not decrease with distance in the usual way.
- **"Weak measurements have shown the trajectories."** Experiments have reconstructed average paths that resemble them. Ordinary quantum mechanics predicts the same data.
- **"It violates the uncertainty principle."** Positions are definite, but in quantum equilibrium nobody can know them better than $|\psi|^2$ allows.

## History and connections

Louis de Broglie proposed the theory in 1927. David Bohm rediscovered it in 1952 and added the analysis of measurement. It is one of several responses to the [measurement problem](measurement-problem.md): add variables, as here, change the dynamics, as *objective collapse theories* do, accept all the results, as *many-worlds* does, or change what the state is taken to mean, as *Copenhagen* views and *QBism* do. The wider debate is surveyed in the [philosophy of quantum mechanics](../../history-and-philosophy-of-physics/philosophy-of-physics/philosophy-of-quantum-mechanics.md).
