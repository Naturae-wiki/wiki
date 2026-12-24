---
id: computational-physics/computational-methods/quantum-monte-carlo
title: Quantum Monte Carlo
summary: Stochastic methods for the ground state and thermal properties of quantum many-body systems.
prerequisites: [computational-physics/computational-methods/metropolis-algorithm]
tags: [monte-carlo, quantum-many-body, diffusion-monte-carlo, path-integral, sign-problem]
aliases: [Monte Carlo quantistico, metodi Monte Carlo quantistici]
references:
  - title: Quantum Monte Carlo
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Quantum_Monte_Carlo
    license: CC-BY-SA-4.0
    note: "Checked the list of methods (variational, diffusion, path integral), their use at zero or finite temperature, and the scaling for bosons and fermions."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The state of $N$ quantum particles is a function of $3N$ coordinates. A table of its values grows exponentially with $N$ and soon exceeds any memory. A random sample does not have this problem: its statistical error depends on the number of samples, not directly on the number of dimensions. Quantum Monte Carlo is a family of methods that rewrite quantum averages as averages over random points or random paths, and then sample them. For many systems of bosons the results are exact apart from a controlled error. For fermions there is an obstacle, the sign problem, which has no known general solution.

## The idea in words

Three routes lead from quantum mechanics to a probability that can be sampled.

- **Variational Monte Carlo.** Guess a wave function $\psi_\text{T}$ with some adjustable parameters. Its square is a probability density. Sample it with the [Metropolis algorithm](metropolis-algorithm.md), compute the mean energy, and lower it by changing the parameters.
- **Diffusion Monte Carlo.** The Schrödinger equation in imaginary time looks like a diffusion equation with births and deaths. A population of random walkers obeying it settles into the ground state.
- **Path-integral Monte Carlo.** At temperature $T$, a quantum particle is equivalent to a closed ring of classical beads joined by springs. Sampling the rings gives thermal averages.

## Precise statement

Write $R = (\vec r_1,\dots,\vec r_N)$ for all coordinates. The Hamiltonian, the operator of the total energy, is

$$
H = -D\nabla^2+V(R),\qquad D = \frac{\hbar^2}{2m}
$$

where $\nabla^2$ acts on all $3N$ coordinates, $m$ is the mass of a particle and $V$ the potential energy. The unknown ground state $\phi_0$ satisfies $H\phi_0 = E_0\phi_0$. We take real wave functions.

For a trial function $\psi_\text{T}$ define the **local energy**

$$
E_\text{L}(R) = \frac{H\psi_\text{T}(R)}{\psi_\text{T}(R)}
$$

**Variational.** The mean energy of $\psi_\text{T}$, which is never below $E_0$, is an average of $E_\text{L}$:

$$
E[\psi_\text{T}] = \frac{\int\psi_\text{T}H\psi_\text{T}\,\dd R}{\int\psi_\text{T}^2\,\dd R} = \int\pi(R)\,E_\text{L}(R)\,\dd R,\qquad \pi = \frac{\psi_\text{T}^2}{\int\psi_\text{T}^2\,\dd R}
$$

**Diffusion.** Let $\tau$ be a parameter with the units of an inverse energy, called imaginary time, and $E_\text{T}$ an adjustable reference energy. The solution of

$$
-\frac{\partial\phi}{\partial\tau} = (H-E_\text{T})\,\phi
$$

tends to a multiple of $\phi_0$ for large $\tau$, if the starting function is not orthogonal to $\phi_0$.

**Path integral.** With $\beta = 1/k_\text{B}T$, thermal averages follow from the partition function $Z$, the sum of $e^{-\beta E_n}$ over all energy levels, which is written below as an integral over rings of $M$ beads.

## Derivations

**Why the variational noise can vanish.** If $\psi_\text{T}$ were the exact ground state, $H\psi_\text{T} = E_0\psi_\text{T}$ and $E_\text{L}(R) = E_0$ at every point. The average would then have no statistical error at all. The better the trial function, the smaller the fluctuations of $E_\text{L}$. The unknown normalization is never needed, because Metropolis uses only ratios $\psi_\text{T}^2(R')/\psi_\text{T}^2(R)$.

**Why imaginary time selects the ground state.** Expand the starting function in the energy eigenstates, $\phi(0) = \sum_nc_n\phi_n$. Each term evolves independently:

$$
\phi(\tau) = \sum_nc_n\,e^{-(E_n-E_\text{T})\tau}\phi_n
$$

With $E_\text{T}$ close to $E_0$, the ground state keeps its size. Every other state dies out, at the rate $E_n-E_0$.

**Walkers.** Written out, the equation is $\partial\phi/\partial\tau = D\nabla^2\phi-(V-E_\text{T})\phi$. If $\phi\ge0$ it can be read as a density of walkers. The first term is diffusion: in a step $\Delta\tau$ each coordinate moves by a Gaussian random number of variance $2D\Delta\tau$. The second changes the number of walkers: each is replaced by $e^{-(V-E_\text{T})\Delta\tau}$ copies on average. In regions of low potential walkers multiply, elsewhere they disappear.

In this form the method is very noisy, since $V$ can diverge. One samples instead $f = \psi_\text{T}\phi$, which obeys

$$
\frac{\partial f}{\partial\tau} = D\nabla^2f-\nabla\cdot\left(2Df\,\nabla\ln\psi_\text{T}\right)-(E_\text{L}-E_\text{T})f
$$

A drift pushes the walkers to where $\psi_\text{T}$ is large, and the smooth $E_\text{L}$ replaces $V$. The mean of $E_\text{L}$ over the walkers tends to $\int\psi_\text{T}H\phi_0\,\dd R/\int\psi_\text{T}\phi_0\,\dd R = E_0$. The trial function affects the noise, not the result.

**Rings of beads.** Split $e^{-\beta H}$ into $M$ factors $e^{-\epsilon H}$ with $\epsilon = \beta/M$. For small $\epsilon$ the kinetic and potential parts can be treated one after the other. The kinetic part is the diffusion above, with its Gaussian. The result is

$$
Z\approx\frac1{(4\pi D\epsilon)^{3NM/2}}\int\exp\left\{-\sum_{j=1}^M\left[\frac{(R_{j+1}-R_j)^2}{4D\epsilon}+\epsilon V(R_j)\right]\right\}\dd R_1\cdots\dd R_M,\qquad R_{M+1} = R_1
$$

The integrand is positive, so Metropolis can sample it. For identical bosons one also samples permutations: the end of one particle's path may join the start of another's. In liquid helium long chains of such exchanges accompany superfluidity.

## Worked example: the helium atom

Take the two electrons of helium with the nucleus fixed. The lowest state has opposite spins and a wave function of the coordinates without sign changes, so there is no sign problem. Let $a_0$ be the Bohr radius, $r_1$ and $r_2$ the distances from the nucleus and $r_{12}$ the distance between the electrons. Choose

$$
\psi_\text{T} = \exp\left[-\frac{2(r_1+r_2)}{a_0}+\frac{r_{12}/a_0}{2(1+b\,r_{12}/a_0)}\right]
$$

The first term is the state of two electrons that do not repel. The second makes configurations with distant electrons more likely. The factors $2$ and $\frac12$ cancel the divergences of $V$ in $E_\text{L}$ when two particles meet.

![Left: variational energy of helium against the parameter b, with error bars mostly smaller than the dots; the minimum near 0.15 lies below the Hartree-Fock energy (dashed) and above the exact one (dotted). Right: energy against imaginary time in diffusion Monte Carlo, starting from a poor (solid) and a good (dashed) trial function; both tend to the exact value within noise](../../../figures/computational-physics/computational-methods/helium-quantum-monte-carlo.svg)

**Variational.** At $b = 0.15$ the energy is $-78.32\pm0.01\unit{eV}$. The *Hartree-Fock* method, in which each electron feels only the average of the other, gives $-77.87\unit{eV}$, and the exact non-relativistic value is $-79.01\unit{eV}$. One parameter has recovered about $40\%$ of the difference.

**Diffusion.** Start from the walkers of the variational run and let imaginary time pass. The first excited state of the same symmetry lies $20.6\unit{eV}$ higher, so the memory of the start fades over about $1/20.6\unit{eV} = 0.049\unit{eV^{-1}}$. This is $1.3$ in the units of the figure (one hartree is $27.2\unit{eV}$). After that, long runs with steps of $0.02$, $0.01$ and $0.005$ in the same units give $-79.00\pm0.01$, $-79.00\pm0.01$ and $-79.01\pm0.01\unit{eV}$. The poor trial function with $b = 0.8$, whose own energy is $-77.19\unit{eV}$, leads to the same value.

## The sign problem

The wave function of identical fermions changes sign when two of them are exchanged. It is then not a density. In path integrals, odd permutations carry a factor $-1$. One can sample with the absolute value of the weight and put the sign $s = \pm1$ into the average:

$$
\langle A\rangle = \frac{\langle As\rangle_{|\cdot|}}{\langle s\rangle_{|\cdot|}},\qquad \langle s\rangle_{|\cdot|} = \frac{Z_\text{F}}{Z_\text{B}} = e^{-\beta(F_\text{F}-F_\text{B})}
$$

Here $Z_\text{B}$ and $Z_\text{F}$ are the partition functions of bosons and fermions in the same potential, and $F_\text{B}$, $F_\text{F}$ their free energies. The difference grows with the number of particles, so the mean sign decreases exponentially with $N$ and with $\beta$.

An exact case shows the size of the effect. For $N$ particles without interaction in a one-dimensional harmonic trap of level spacing $\hbar\omega$, $\langle s\rangle = e^{-\beta\hbar\omega N(N-1)/2}$. At $k_\text{B}T = \hbar\omega$ it is $0.37$ for $N = 2$ and $3\times10^{-7}$ for $N = 6$. The error of the average of $s$ is close to $1/\sqrt n$ for $n$ independent samples. Merely to see that $\langle s\rangle$ is not zero one needs $n\approx1/\langle s\rangle^2$, that is $7$ samples for two particles and $10^{13}$ for six. In one dimension ordering the particles removes the problem. In general no such trick is known, and Matthias Troyer and Uwe-Jens Wiese proved that a generic solution would solve every problem of the class NP in polynomial time.

A common remedy in diffusion Monte Carlo is the **fixed-node** approximation. Walkers are forbidden to cross the surfaces where $\psi_\text{T} = 0$. The energy is then an upper bound to the exact one, and equals it only if those surfaces are right.

## Checks

**Dimensions.** $D$ is an energy times a squared length, so $D\Delta\tau$ is a squared length and $(R_{j+1}-R_j)^2/4D\epsilon$ is a pure number.

**Classical limit.** At high temperature $\epsilon$ is small and the springs are stiff. Each ring shrinks to a point, and the weight becomes the Boltzmann factor $e^{-\beta V}$.

**Number of beads.** For one harmonic oscillator the bead integral can be done exactly. At low temperature the energy is $\frac12\hbar\omega/\sqrt{1+(\epsilon\hbar\omega)^2/4}$ instead of $\frac12\hbar\omega$. The error is $3.0\%$ for $\epsilon\hbar\omega = 0.5$ and $0.12\%$ for $0.1$: it falls as $\epsilon^2$.

## Common mistakes

- **Quoting the statistical error alone.** The time step, the number of beads and the finite population of walkers produce systematic errors. Repeat with other values and extrapolate.
- **Ignoring correlations.** Successive configurations are correlated, as in every Markov chain. Use blocks.
- **Calling a fixed-node result exact.** It depends on the trial function through its nodes.
- **Reading imaginary time as time.** It is a parameter that filters the ground state. The motion in real time involves oscillating weights and has a sign problem of its own.

## Connections

The page builds on the [Metropolis algorithm](metropolis-algorithm.md) and on [Monte Carlo integration](../../numerical-analysis/core-algorithms/monte-carlo-methods.md). The energy bound is the *variational method*, and the rings are the *path integral* in imaginary time. Diffusion Monte Carlo results for the uniform electron gas supply the correlation energy used in *density functional theory*. For small lattices *exact diagonalization* gives results without statistical noise, and in one dimension *DMRG* avoids the sign problem.
