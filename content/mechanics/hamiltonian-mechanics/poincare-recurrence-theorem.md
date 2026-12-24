---
id: mechanics/hamiltonian-mechanics/poincare-recurrence-theorem
title: "Poincare recurrence theorem"
summary: "A bounded Hamiltonian system returns arbitrarily close to its initial state."
prerequisites: [mechanics/hamiltonian-mechanics/liouvilles-theorem]
tags: [hamiltonian-mechanics, phase-space, ergodic-theory]
aliases: [teorema di ricorrenza di Poincaré]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Shuffle a small pack of cards in exactly the same way again and again, and sooner or later the original order comes back. There are only so many arrangements, and a reversible rule cannot get stuck in a loop that excludes the start. A mechanical system has infinitely many states, but something similar holds. If it is confined to a region of phase space of finite volume, almost every initial state is followed, after a long enough time, by one as close to it as we like, and this happens infinitely often. This is the **Poincaré recurrence theorem**, published by Henri Poincaré in 1890. The idea to keep in mind is that of room: a moving region that never shrinks and never returns would need infinite space.

## Statement

Let $\Omega$ be a region of phase space with finite volume $\Gamma(\Omega)$, and let the motion carry $\Omega$ into itself. Fix a time step $\tau$, and let $\phi$ be the map that takes each state to the state a time $\tau$ later. By [Liouville's theorem](liouvilles-theorem.md), $\phi$ preserves volume when the system obeys Hamilton's equations. We take $H$ independent of time, so that every step is the same map.

**Theorem.** For any region $A\subset\Omega$ of positive volume, almost every state in $A$ returns to $A$ infinitely many times under $\phi$.

*Almost every* means all except a set of states of zero volume. If $A$ is a tiny ball around some state, returning to $A$ means coming back close to that state. The exact initial state is in general never reached again.

The surface of constant energy $H=E$ has zero volume in the full phase space, but it carries its own conserved measure. If that measure is finite, the theorem holds on the surface in the same words, for motion at one energy.

## Proof

Let $N$ be the set of states in $A$ that never return to $A$: the states $z\in A$ for which $\phi(z),\phi^2(z),\phi^3(z),\dots$ are all outside $A$.

**Step 1: the images of $N$ do not overlap.** Suppose that a state $z$ belonged to both $\phi^j(N)$ and $\phi^k(N)$ with $0\le j<k$. Then $z=\phi^j(a)=\phi^k(b)$ for some $a$ and $b$ in $N$. Since $\phi$ is invertible, applying it backwards $j$ times gives $a=\phi^{k-j}(b)$. So $b$, which was in $N$, arrives after $k-j\geq1$ steps at $a$, which lies in $A$. This contradicts the definition of $N$.

**Step 2: count the volume.** The sets $N,\phi(N),\phi^2(N),\dots$ all have the same volume and all lie in $\Omega$. Being disjoint, the first $M$ of them satisfy

$$
M\,\Gamma(N)\le\Gamma(\Omega)
$$

for every whole number $M$. This is possible only if $\Gamma(N)=0$. Almost every state in $A$ therefore returns at least once.

**Step 3: infinitely often.** If a state of $A$ returns only a finite number of times, then its last visit to $A$, after some number $m$ of steps, takes place at a point of $N$. The state therefore belongs to $\phi^{-m}(N)$, which has zero volume. The union of these sets over $m=0,1,2,\dots$ is a countable union of sets of zero volume, and has zero volume too.

The proof used three facts about the motion: the map is invertible, it preserves volume, and it keeps the states in a region of finite volume.

## How long does it take?

The theorem gives no time, but the counting suggests one. If the motion explores all of $\Omega$ evenly, in the sense called *ergodic*, a state spends in $A$ a fraction $\Gamma(A)/\Gamma(\Omega)$ of its time. The average number of steps between visits is then

$$
\langle n\rangle=\frac{\Gamma(\Omega)}{\Gamma(A)} .
$$

This result is known as Kac's lemma. The smaller the target, the longer the wait.

**Worked example.** Take two independent oscillators, each at a fixed energy. Their state is given by two phases, which can be drawn as a point in a square of side $1$ (in turns) with opposite edges joined. Look at them once per unit of time, and let the phases advance by $\sqrt2-1=0.414$ and $\sqrt3-1=0.732$ of a turn. The map is a shift, so it preserves area, and it covers the square evenly, because the steps are irrational and no combination of them with whole-number coefficients, not all zero, is a whole number. Let $A$ be a square of side $0.2$ centred on the initial state. The predicted mean return time is $1/0.2^2=25$ steps.

The figure shows what happens. The first return comes after $41$ steps, the next at step $75$, then $82$ and $116$. Averaged over $2000$ returns the interval is $24.99$ steps. For a side of $0.05$ the prediction is $400$ and the computed average, over $1000$ returns, is $399$.

![Recurrence for two independent oscillators observed at regular intervals. Left: the first 75 states, as points in the square of the two phases, with the initial state marked by a cross and numbered 0. The state is back in the small square A at steps 41 and 75. Right: the mean time between returns to a square around the start, computed by following the motion (dots), against the prediction 1 divided by the area of the square (dashed). Both axes are logarithmic.](../../../figures/mechanics/hamiltonian-mechanics/recurrence-two-oscillators.svg)

With $f$ such oscillators the mean wait is $1/s^f$ for a box of side $s$. For $f=10$ and $s=0.1$ it is already $10^{10}$ steps. The number of degrees of freedom sits in the exponent.

## Gases and the second law

In 1896 Ernst Zermelo turned the theorem against Ludwig Boltzmann. A gas released from one half of a box spreads out, and its entropy grows. But the theorem says that it will some day come back near its initial state, so how can the growth of entropy be a law of mechanics? Part of Boltzmann's reply was to estimate how long one would have to wait.

A rough estimate is enough. At a random moment each of $N$ molecules is in the left half with probability $\tfrac12$, so all are there with probability $2^{-N}$. The arrangement is renewed in about the time a molecule needs to cross the box, $\tau\approx2\times10^{-4}\unit s$ for $0.1\unit m$ at $500\unit{m/s}$. The typical wait is $2^N\tau$:

| Molecules $N$ | Waiting time |
|---|---|
| $10$ | $0.2\unit s$ |
| $20$ | $210\unit s$ |
| $50$ | about $7000$ years |
| $100$ | $8\times10^{18}$ years, some $6\times10^8$ times the age of the universe |

For a mole, $N=6\times10^{23}$, the waiting time is a number with about $1.8\times10^{23}$ digits, whatever unit of time is used. And this is only for all molecules to be in the same half; a return close to the full initial state, positions and velocities included, takes far longer still.

So there is no contradiction. The growth of [entropy](../../thermodynamics/second-law/entropy-and-irreversibility.md) is a statement about overwhelmingly probable behaviour on any time scale we can observe, not a strict consequence of the equations of motion for all times.

## Common mistakes and limits

- **"The system returns exactly to its initial state."** It comes arbitrarily close. Exact return means a periodic orbit. With one degree of freedom that is the rule for bounded motion, but with several it is usually the exception.
- **"Every state returns."** Exceptions exist but fill no volume. A pendulum with exactly the energy of the upright position creeps towards the top and never comes back.
- **"Recurrences come at regular intervals."** The intervals in the example are $41$, $34$, $7$ and $34$ steps.
- **Unbounded motion.** A free particle never returns, because the available volume is infinite. The same can happen to a star that is thrown out of a triple system.
- **Friction.** Volume is not preserved, and a damped pendulum does not return to its initial swing.
- **Confusing recurrence with reversal.** In a *spin echo*, order reappears because a pulse effectively reverses the motion. That is an outside intervention, not a spontaneous recurrence.
- **Reading ergodicity into it.** Recurrence does not say that the motion visits all of $\Omega$. A single harmonic oscillator recurs in every period and stays on one curve.

**Check of a limit.** If $A=\Omega$, Kac's formula gives $\langle n\rangle=1$: the state is there at every step.

## Connections

The theorem is a direct consequence of [Liouville's theorem](liouvilles-theorem.md), and it is one reason why Hamiltonian systems have no attractors. On the tori of [integrable systems](../integrable-systems-and-perturbations/integrable-systems.md) recurrence takes the simple form of the worked example, while in [Hamiltonian chaos](../nonlinear-dynamics-and-chaos/hamiltonian-chaos.md) the returns are irregular. The step from single orbits to probabilities is taken in [phase-space statistics](../../statistical-mechanics/foundations/phase-space-statistics.md). Isolated quantum systems with discrete energy levels have a similar property, seen in the revivals of wave packets.
