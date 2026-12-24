---
id: quantum-mechanics/approximation-methods/adiabatic-approximation
title: Adiabatic approximation
summary: For slowly varying Hamiltonians, a system stays in the instantaneous eigenstate of its energy level.
prerequisites:
  - quantum-mechanics/postulates-and-formalism/schrodinger-equation
tags: [quantum-mechanics, adiabatic-theorem, time-evolution, landau-zener]
aliases: [approssimazione adiabatica, teorema adiabatico]
references:
  - title: Adiabatic theorem
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Adiabatic_theorem
    license: CC-BY-SA-4.0
    note: Checked the statement of Born and Fock (1928), the role of the energy gap and the structure of the proof with dynamical and geometric phases.
  - title: Landau–Zener formula
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Landau%E2%80%93Zener_formula
    license: CC-BY-SA-4.0
    note: Checked the four authors of 1932 and the assumptions (linear sweep, constant coupling, start in the lower state).
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Many Hamiltonians change with time because something outside the system changes: a magnet is moved, a wall is displaced, two nuclei drift apart. The [Schrödinger equation](../postulates-and-formalism/schrodinger-equation.md) with a time-dependent Hamiltonian rarely has a closed solution. When the change is slow, however, a simple statement is nearly exact: a system that starts in the $n$-th energy level stays in the $n$-th level, while the level itself moves and its state changes shape. Max Born and Vladimir Fock proved this adiabatic theorem in 1928.

## The idea in words

Carry a glass of water across a room. If you accelerate gently, the surface tilts slightly and stays calm. If you jerk the glass, the water sloshes. What counts as gentle is set by the natural sloshing period: the acceleration must change little during one period.

A quantum system has natural periods too. Two levels with energies $E_m$ and $E_n$ have a relative phase that turns once in a time $h/|E_m-E_n|$. A change of the Hamiltonian feeds a little amplitude from one level to the other at each instant. If the change takes many of these periods, successive contributions arrive with all possible phases and cancel. If it is over within a fraction of a period, they add up. The gap between levels therefore decides what "slow" means, and for levels that touch it sets no safe speed at all.

The word is borrowed from thermodynamics but means something different here. It refers to slowness, not to the absence of heat exchange.

## Precise statement

At each time $t$ let $|n(t)\rangle$ be the orthonormal eigenstates of the Hamiltonian at that moment, the **instantaneous eigenstates**:

$$
H(t)\,|n(t)\rangle = E_n(t)\,|n(t)\rangle
$$

Assume that they vary smoothly, that the spectrum is discrete, and that $E_n(t)$ stays separated from every other level. If the system starts in $|n(0)\rangle$ and $H$ changes slowly enough, then at later times

$$
|\psi(t)\rangle \approx e^{\mathrm i\gamma_n(t)}\,e^{\mathrm i\theta_n(t)}\,|n(t)\rangle,\qquad \theta_n(t) = -\frac1\hbar\int_0^tE_n(t')\,\dd t'
$$

The number $\theta_n$ is the **dynamical phase**, the generalization of $-E_nt/\hbar$. The number $\gamma_n$ is a further real phase that comes out of the derivation below. "Slowly enough" is expressed by a dimensionless parameter that must stay small for every other level $m$:

$$
\varepsilon_{mn} = \frac{\hbar\,|\langle m|\dot H|n\rangle|}{(E_m-E_n)^2}\ll1
$$

where $\dot H = \dd H/\dd t$, in watts. It is the change of $H$ during the time $\hbar/|E_m-E_n|$, compared with the gap.

## Derivation

**Equations for the coefficients.** Expand the state in the instantaneous basis, taking out the dynamical phases: $|\psi(t)\rangle = \sum_nc_n(t)\,e^{\mathrm i\theta_n(t)}|n(t)\rangle$. Insert this in $\mathrm i\hbar\,\dd|\psi\rangle/\dd t = H|\psi\rangle$. Since $\hbar\dot\theta_n = -E_n$, the derivative of the phases cancels the right-hand side, and there remains

$$
\sum_n\left(\dot c_n|n\rangle+c_n|\dot n\rangle\right)e^{\mathrm i\theta_n} = 0
$$

where $|\dot n\rangle$ is the time derivative of $|n(t)\rangle$. Apply $\langle m|$ and separate the term $n=m$:

$$
\dot c_m = -c_m\langle m|\dot m\rangle-\sum_{n\neq m}c_n\,\langle m|\dot n\rangle\,e^{\mathrm i(\theta_n-\theta_m)}
$$

**The coupling between levels.** Differentiate the eigenvalue equation: $\dot H|n\rangle+H|\dot n\rangle = \dot E_n|n\rangle+E_n|\dot n\rangle$. Apply $\langle m|$ with $m\neq n$. Because $H$ is self-adjoint, $\langle m|H = E_m\langle m|$, and $\langle m|n\rangle=0$, so

$$
\langle m|\dot n\rangle = \frac{\langle m|\dot H|n\rangle}{E_n-E_m}
$$

No approximation has been made so far.

**Why the coupling averages out.** Start with $c_n=1$ and all other coefficients zero. Let the process last a time $T$, and write $s=t/T$ for the fraction completed. Slowing the process down means increasing $T$ while $H$ follows the same path as a function of $s$. To first order in the couplings, and up to factors of modulus 1 that also depend only on $s$, the amplitude at the end is

$$
c_m \simeq -\int_0^1g(s)\,e^{\mathrm iT\varphi(s)}\,\dd s,\qquad g = \langle m|\frac{\dd n}{\dd s}\rangle,\quad \frac{\dd\varphi}{\dd s} = \frac{E_m-E_n}{\hbar} = \omega_{mn}(s)
$$

Neither $g$ nor $\varphi$ depends on $T$. Since $\omega_{mn}$ never vanishes, write $e^{\mathrm iT\varphi} = \frac{1}{\mathrm iT\omega_{mn}}\frac{\dd}{\dd s}e^{\mathrm iT\varphi}$ and integrate by parts:

$$
c_m\simeq-\left[\frac{g}{\mathrm iT\omega_{mn}}e^{\mathrm iT\varphi}\right]_0^1+\frac{1}{\mathrm iT}\int_0^1\frac{\dd}{\dd s}\!\left(\frac{g}{\omega_{mn}}\right)e^{\mathrm iT\varphi}\,\dd s
$$

Both terms are at most a constant divided by $T$. So the transition probability falls at least as fast as $1/T^2$, and vanishes for an infinitely slow process. The size of the boundary term is $|g|/(T\omega_{mn}) = |\langle m|\dot n\rangle|\,\hbar/|E_m-E_n|$, which is the parameter $\varepsilon_{mn}$.

**What remains.** Dropping the coupling leaves $\dot c_n = -c_n\langle n|\dot n\rangle$. Differentiating $\langle n|n\rangle=1$ gives $\langle\dot n|n\rangle+\langle n|\dot n\rangle = 2\,\mathrm{Re}\langle n|\dot n\rangle=0$, so $\langle n|\dot n\rangle$ is imaginary. Hence $c_n = e^{\mathrm i\gamma_n}$ with the real phase $\gamma_n = \mathrm i\int_0^t\langle n|\dot n\rangle\,\dd t'$, and $|c_n|=1$.

## Worked example: a spin swept through resonance

The spin of an electron has two states, "up" and "down" along $z$. In a magnetic field with a component $B_z(t)$ that grows at a constant rate and a constant component $B_\perp$ along $x$, its Hamiltonian in this basis is

$$
H = \frac\hbar2\begin{pmatrix}\alpha t&\Delta\\ \Delta&-\alpha t\end{pmatrix},\qquad \Delta=\gamma_eB_\perp,\quad \alpha=\gamma_e\dot B_z
$$

with $\gamma_e = 1.761\times10^{11}\unit{s^{-1}\,T^{-1}}$. The instantaneous energies are $\pm\frac\hbar2\sqrt{\alpha^2t^2+\Delta^2}$. They approach each other, reach a smallest gap $\hbar\Delta$ at $t=0$, and separate again: an **avoided crossing**. The ground state is up before it and down after it, so a slow sweep turns the spin over.

![Left: the two instantaneous energies of the swept spin avoid each other, with smallest gap at the centre; dashed lines are the energies without the transverse field. Right: probability of being in the instantaneous ground state, computed numerically for three sweep rates; the slow sweep stays near one and the fast one falls to about 0.24](../../../figures/quantum-mechanics/approximation-methods/avoided-crossing-sweep.svg)

At $t=0$ the matrix element of $\dot H$ between the two eigenstates is $\hbar\alpha/2$ in modulus, so $\varepsilon = \alpha/2\Delta^2$. For a sweep from $t=-\infty$ to $+\infty$ this problem has an exact solution, found in 1932 independently by Landau, Zener, Stueckelberg and Majorana. The probability of ending in the *other* instantaneous state is

$$
P_\text{LZ} = e^{-\pi\Delta^2/2\alpha} = e^{-\pi/4\varepsilon}
$$

Take $B_\perp = 0.10\unit{mT}$. Then $\Delta = 1.76\times10^7\unit{s^{-1}}$, a gap of $1.16\times10^{-8}\unit{eV}$, and the exponent is $\pi\gamma_eB_\perp^2/2\dot B_z = (2766\unit{T/s})/\dot B_z$.

| $\dot B_z$ | $\varepsilon$ | $P_\text{LZ}$ |
|---|---|---|
| $100\unit{T/s}$ | $0.028$ | $1.0\times10^{-12}$ |
| $1000\unit{T/s}$ | $0.284$ | $0.063$ |
| $10^4\unit{T/s}$ | $2.84$ | $0.758$ |

A sweep at $100\unit{T/s}$ sounds violent but is almost perfectly adiabatic. Integrating the Schrödinger equation numerically for the last two rows reproduces these probabilities to three digits.

## Checks

**Dimensions.** $\hbar\dot H/(\Delta E)^2$ has units $\mathrm{J\,s\cdot J\,s^{-1}/J^2}$, a pure number.

**Limits.** For $\alpha\to0$, $P_\text{LZ}\to0$: the spin follows the level. For $\alpha\to\infty$ or $\Delta\to0$, $P_\text{LZ}\to1$: the spin has no time to turn, stays up, and so ends in the upper level. That is the regime of the *Sudden approximation*.

**A box that grows slowly.** An electron in the ground state of a box of width $L$ has $E_1 = \pi^2\hbar^2/2mL^2$. If a wall moves slowly from $L=1\unit{nm}$ to $2\unit{nm}$, the electron stays in the ground state, and its energy falls from $0.376$ to $0.094\unit{eV}$. The difference is the work done on the wall. The product $E_nL^2$ stays constant because $n$ does, and $\sqrt{E}\,L$ is also the quantity conserved for a classical ball between slowly moving walls, one of the [adiabatic invariants](../../mechanics/hamiltonian-mechanics/adiabatic-invariants.md) of mechanics. For this box $|\langle2|\partial_L1\rangle| = 4/3L$, so a wall speed of $1000\unit{m/s}$ gives $\varepsilon\le1.6\times10^{-3}$.

## Common mistakes and limits

- **Judging slowness by everyday standards.** Only the comparison with the gap matters. The box above follows a wall at $1000\unit{m/s}$, while a spin with a tiny gap can fail to follow a gentle sweep.
- **Thinking that the state does not change.** It is the label $n$ that is preserved. The state $|n(t)\rangle$ may become orthogonal to $|n(0)\rangle$, as for the reversed spin, and the energy changes too.
- **Forgetting degeneracies.** If two levels cross or touch, the estimate fails there. States of a degenerate level can mix among themselves even in slow processes.
- **Trusting $\varepsilon\ll1$ blindly.** It is a good guide when $H$ changes steadily. A small perturbation oscillating at the frequency $(E_m-E_n)/\hbar$ can satisfy it at every instant and still transfer the whole population, given enough time, because its contributions stay in phase.
- **Discarding the phases.** For one state they are unobservable. In a superposition of levels each part has its own phase, and the differences matter.

## Connections

The method rests on the [Schrödinger equation](../postulates-and-formalism/schrodinger-equation.md) and the expansion in eigenstates. When the Hamiltonian returns to its starting point after a closed loop, $\gamma_n$ becomes the *Berry phase*, which no choice of the eigenstates' phases can remove. The same separation of fast and slow motion justifies treating molecular electrons as if the heavy nuclei were at rest, the Born-Oppenheimer approximation. The opposite limit is the *Sudden approximation*.
