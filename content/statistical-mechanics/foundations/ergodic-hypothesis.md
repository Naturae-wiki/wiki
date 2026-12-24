---
id: statistical-mechanics/foundations/ergodic-hypothesis
title: Ergodic hypothesis
summary: Time averages along a trajectory equal averages over the accessible phase-space region.
prerequisites:
- statistical-mechanics/foundations/phase-space-statistics
tags: [statistical-mechanics, ergodicity, time-averages, phase-space, dynamical-systems]
aliases: [ipotesi ergodica, teorema ergodico]
references:
  - title: Ergodic hypothesis
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Ergodic_hypothesis
    license: CC-BY-SA-4.0
    note: Checked the statement of the hypothesis, its 1898 attribution to Boltzmann, and the examples of ergodicity breaking.
  - title: Ergodicity
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Ergodicity
    license: CC-BY-SA-4.0
    note: Checked the invariant-set definition, Birkhoff's theorem, the irrational flow on the torus, dispersing billiards and Plancherel's 1913 result.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A pressure gauge does not average over an imaginary collection of containers. It is attached to one container of gas and responds to that gas over a certain time. Statistical mechanics, on the other hand, computes averages over an [ensemble](phase-space-statistics.md): a probability distribution over all the microstates compatible with what we know. The ergodic hypothesis is the claim that the two procedures give the same answer. This page states the claim precisely, shows what it requires of the dynamics, works out a system for which it fails, and explains why it is only part of the justification of statistical mechanics.

## The idea in words

An isolated classical system is a single point moving in phase space on the surface of constant energy. Follow it for a very long time and record how long it stays in each region of that surface. The system is **ergodic** if the point shares its time fairly: the fraction of time spent in any region equals the fraction of the surface's phase-space volume that the region contains. Then one long film of one system holds the same statistical information as a snapshot of the whole ensemble.

The opposite case is a trajectory confined to a small part of the energy surface. This happens when something besides the energy is conserved. The point can never leave the region selected by the extra conserved quantity, so its time averages remember the initial condition, while the ensemble average does not.

Boltzmann used the hypothesis in his kinetic theory of gases, in a book published in 1898. In its most literal form, that the trajectory passes through *every* point of the energy surface, it cannot be true: Plancherel proved in 1913 that a version of this kind is impossible. A trajectory is a curve, and a smooth curve cannot cover a surface of higher dimension. The modern version asks only that the *time fractions* come out right.

## Precise statement

Let $\Gamma$ be the phase-space point and $\Gamma_t$ the point reached from the initial condition $\Gamma_0$ after a time $t$ under Hamilton's equations. For an observable $A(\Gamma)$, such as a kinetic energy in $\mathrm J$, define the **time average**

$$
\bar A(\Gamma_0) = \lim_{\tau\to\infty}\frac1\tau\int_0^\tau A(\Gamma_t)\,\dd t
$$

where $\tau$ is the averaging time in seconds. The **microcanonical average** $\langle A\rangle_E$ is the average of $A$ over a thin shell $E\le H\le E+\delta E$ with equal weight for equal phase-space volumes, in the limit $\delta E\to0$. We write $\mu(R)$ for the corresponding probability of a region $R$ of the energy surface, so that $\mu$ of the whole surface is $1$. Two facts hold for any Hamiltonian system whose energy surface has a finite volume:

1. By [Liouville's theorem](../../mechanics/hamiltonian-mechanics/liouvilles-theorem.md) the motion preserves $\mu$: a set of points and its image at a later time have the same probability.
2. **Birkhoff's ergodic theorem**: for any integrable $A$ the limit defining $\bar A(\Gamma_0)$ exists for almost every $\Gamma_0$, that is, for all initial points except a set with $\mu=0$.

A region is *invariant* if trajectories starting in it never leave it, and no others enter. The motion on the energy surface is **ergodic** if every invariant region has $\mu=0$ or $\mu=1$: the surface cannot be cut into two sizeable pieces that do not communicate. The conclusion is

$$
\text{ergodic}\quad\Longrightarrow\quad \bar A(\Gamma_0) = \langle A\rangle_E\quad\text{for almost every }\Gamma_0
$$

The *theorem* is this implication. The *hypothesis* is that a given physical system satisfies the condition on the left.

## Why ergodicity gives equal averages

**The time average is a constant of the motion.** Start the clock at $\Gamma_s$ instead of $\Gamma_0$. The integral changes only by the contributions of two intervals of fixed length $s$, which vanish after division by $\tau\to\infty$. So $\bar A(\Gamma_s)=\bar A(\Gamma_0)$.

**In an ergodic system it is the same everywhere.** For any number $c$, the set of points with $\bar A>c$ is invariant, because $\bar A$ does not change along a trajectory. Ergodicity gives it probability $0$ or $1$. As $c$ increases, the probability must drop from $1$ to $0$ at one value $c^*$, so $\bar A=c^*$ almost everywhere.

**The constant is the ensemble average.** Take the microcanonical average of the definition of $\bar A$. For a bounded observable the average may be exchanged with the time integral and the limit:

$$
c^* = \langle\bar A\rangle_E = \lim_{\tau\to\infty}\frac1\tau\int_0^\tau\langle A(\Gamma_t)\rangle_E\,\dd t = \langle A\rangle_E
$$

The last step uses the invariance of $\mu$: averaging $A(\Gamma_t)$ over all starting points is the same as averaging $A$ over all points, at each $t$.

**Time fractions.** Choose $A=1$ inside a region $R$ and $A=0$ outside. Then $\bar A$ is the fraction of time spent in $R$, and the result says that it equals $\mu(R)$. This is the picture described in words above.

## Worked example: two oscillators that are not ergodic

Two independent oscillators share the energy $E = E_1+E_2 = 0.1\unit J$, with $E_1=0.064\unit J$ and $E_2=0.036\unit J$. The first has angular frequency $\omega_1=2\unit{rad/s}$. Scale the positions so that the potential energies are $EX^2$ and $EY^2$, and the momenta so that the kinetic energies are $EP^2$ and $EQ^2$. The energy surface becomes the unit sphere $X^2+Y^2+P^2+Q^2=1$ in four dimensions, and since the scaling is linear, the microcanonical distribution is uniform on it.

**Ensemble averages.** By symmetry $\langle X^2\rangle=\langle Y^2\rangle=\langle P^2\rangle=\langle Q^2\rangle=\tfrac14$, so $\langle E_1\rangle = E\,(\tfrac14+\tfrac14) = 0.05\unit J$. Changing the sign of $X$ alone maps the sphere to itself, so $\langle XY\rangle=0$.

**Time averages.** The motion is $X=0.8\cos(\omega_1t+\alpha)$ and $Y=0.6\cos\omega_2t$, because $0.8^2=0.64$ and $0.6^2=0.36$ are the energy fractions. We take a phase $\alpha=60^\circ$. Each energy is separately conserved, so $\bar E_1 = 0.064\unit J$ for ever, not $0.05\unit J$. The system is not ergodic on its energy surface, whatever the frequencies.

The product $XY$ shows a second level of failure. Writing the product of cosines as a sum,

$$
XY = 0.24\,\big\{\cos[(\omega_1-\omega_2)t+\alpha]+\cos[(\omega_1+\omega_2)t+\alpha]\big\}
$$

If $\omega_2=\omega_1$ the first term is constant and $\overline{XY}=0.24\cos60^\circ=0.12$. If $\omega_2=\sqrt2\,\omega_1$ both terms oscillate and average to $0$, the microcanonical value. Numerically, after $100\unit s$ the running averages are $0.119$ and $0.0025$.

![Left: orbits of the two oscillators in the scaled plane; with equal frequencies the orbit is a closed ellipse, with frequency ratio √2 it fills a rectangle, and neither fills the disc allowed by the energy. Right: the time average of XY tends to 0.12 in the first case and to the microcanonical value 0 in the second](../../../figures/statistical-mechanics/foundations/ergodic-two-oscillators.svg)

**Ergodic on something smaller.** With $E_1$ and $E_2$ fixed, the state is given by two phase angles, that is, a point on a torus. An average over time of $\cos[(k\omega_1+l\omega_2)t+\text{const}]$, with integers $k,l$ not both zero, vanishes unless $k\omega_1+l\omega_2=0$. If $\omega_2/\omega_1$ is irrational this never happens, so every Fourier component of an observable averages to zero except the constant one, which is the uniform average over the torus. The motion is then ergodic on the torus, although not on the energy surface. Bounded [integrable systems](../../mechanics/integrable-systems-and-perturbations/integrable-systems.md) with two or more degrees of freedom behave in the same way: each trajectory stays on a torus inside the energy surface, and it covers that torus evenly only if the frequencies satisfy no such integer relation.

## Checks

**One degree of freedom.** For a single oscillator the energy surface is one closed curve, which the point covers completely in each period. There are no smaller invariant pieces, and the time average equals the microcanonical one, as the phase-space page found for the position distribution.

**Dimensions.** The integral of $A$ over time has the units of $A$ times seconds, and dividing by $\tau$ restores the units of $A$, so $\bar A$ and $\langle A\rangle_E$ can be compared.

**Speed of convergence.** The integral of $\cos(\Omega t+\alpha)$ never exceeds $2/\Omega$ in size, so the running average in the example deviates from its limit by at most $0.24\,(2/\tau)(1/|\omega_1-\omega_2|+1/(\omega_1+\omega_2))$. For the irrational case and $\tau=100\unit s$ this is $0.0068$, and the computed $0.0025$ respects it. When the two frequencies approach each other the bound diverges: a nearly resonant system needs a very long time.

## Is it true, and is it enough?

Ergodicity has been proved for few mechanical systems. Among them are certain billiards, in which a particle bounces off convex obstacles, studied by Sinai. In the other direction, the [KAM theorem](../../mechanics/integrable-systems-and-perturbations/kam-theorem.md) shows that weakly perturbed integrable systems generally keep many invariant tori, so a small interaction does not by itself guarantee ergodicity.

Time is a second difficulty. Record for each of only $100$ gas molecules whether it is in the left or the right half of a box. There are $2^{100}\approx1.3\times10^{30}$ patterns. Even if a new one appeared every $10^{-12}\unit s$, seeing each once would take about $4\times10^{10}$ years, longer than the age of the universe. A real gas never explores its energy surface, yet its pressure settles quickly.

The reason is that macroscopic observables are special. For large numbers of particles, quantities such as pressure take almost the same value on nearly the whole energy surface, so a trajectory does not have to visit all of it to produce the right average. Ergodicity explains why no other region is preferred in the long run; the large number of particles explains why the answer is reached in a laboratory time.

## Common mistakes

- **"The trajectory visits every microstate."** With more than one degree of freedom it cannot. In an ergodic system a typical trajectory comes arbitrarily close to every point of the energy surface, with the right time fractions, but it does not pass through all of them.
- **Confusing ergodicity with approach to equilibrium.** The irrational flow on a torus is ergodic, but a small cloud of points moves rigidly and never spreads. Spreading requires a stronger property, called *mixing*.
- **Deducing ergodicity from Liouville's theorem.** Liouville's theorem says that a uniform distribution stays uniform. It holds equally for the two oscillators above, which are not ergodic.
- **Confusing it with recurrence.** The [Poincaré recurrence theorem](../../mechanics/hamiltonian-mechanics/poincare-recurrence-theorem.md) guarantees returns near the starting point, and applies to non-ergodic systems too.
- **Assuming it for every material.** A glass, or a ferromagnet below its Curie temperature, stays in one part of its phase space over any practical time. This is called *ergodicity breaking*, and averages must then be restricted to the part actually explored.

## Connections

The page builds on [phase space and statistical states](phase-space-statistics.md) and on Hamiltonian dynamics. [Hamiltonian chaos](../../mechanics/nonlinear-dynamics-and-chaos/hamiltonian-chaos.md) describes the motion that makes ergodic behaviour plausible. The next page, the *microcanonical ensemble*, adopts equal weights on the energy shell as a postulate and tests it by its consequences. In simulations the same idea justifies replacing ensemble averages by averages along one computed trajectory in [molecular dynamics](../../computational-physics/computational-methods/molecular-dynamics.md).
