---
id: condensed-matter-physics/many-body-physics/many-body-greens-functions
title: Green's functions in many-body theory
summary: Propagators of creation and annihilation operators that encode excitation spectra and response functions.
prerequisites:
  - quantum-mechanics/identical-particles/second-quantization
tags: [condensed-matter, many-body, greens-functions, spectral-function, linear-response]
aliases: [funzioni di Green a molti corpi, propagatore a molti corpi, funzione spettrale]
references:
  - title: The Zubarev Double Time Greens function - A Vintage Many Body Technique
    author: Vijay Singh, Shraddha Singh
    url: https://arxiv.org/abs/2601.03439
    license: CC-BY-4.0
    note: Checked the retarded function, its equation of motion, the spectral representation, the free case and the occupation integral. That text uses units with hbar = 1 and an extra 1/2π.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The complete state of $10^{23}$ interacting electrons is neither computable nor useful. Experiments ask simpler questions. If an electron is added or removed, which energies are possible, and how long does the disturbance keep its identity? If a weak field is applied, how much does the density change? Green's functions are the quantities that contain exactly these answers and leave out the rest.

## The idea in words

Take a system in equilibrium. At time $0$ insert a particle in the one-particle state $|k\rangle$. Wait for a time $t$, and ask for the probability amplitude that the system is still what it was, plus one particle in $|k\rangle$.

If the particles do not interact, the added one stays in its energy level and the amplitude only turns its phase, at a rate given by its energy. If they interact, the added particle collides, drags others along, and shares its energy with them. The amplitude then decays, or beats between several frequencies. The frequencies present in this signal are the energies at which the system accepts a particle. The Green's function is the signal, and its Fourier transform is the spectrum.

An electron can also be taken out. A useful definition treats adding and removing together, because for fermions the two add up to a simple rule: a state is either available to be filled or available to be emptied.

## Precise statement

We consider fermions with operators $a_k$, $a_k^\dagger$ as in [second quantization](../../quantum-mechanics/identical-particles/second-quantization.md). Let $H$ be the Hamiltonian, $\hat N$ the number of particles, $\mu$ the chemical potential and $K = H-\mu\hat N$. The equilibrium average at temperature $T$ is $\langle X\rangle = \mathrm{Tr}(e^{-\beta K}X)/\Xi$, with $\beta = 1/k_\text{B}T$ and $\Xi = \mathrm{Tr}\,e^{-\beta K}$. Operators evolve in time as $X(t) = e^{\mathrm iKt/\hbar}Xe^{-\mathrm iKt/\hbar}$. With this choice all energies are measured from $\mu$.

The **retarded Green's function** is

$$
G_k(t) = -\frac{\mathrm i}\hbar\,\theta(t)\,\big\langle\{a_k(t),a_k^\dagger(0)\}\big\rangle,\qquad
G_k(E) = \int_{-\infty}^\infty e^{\mathrm i(E+\mathrm i0^+)t/\hbar}\,G_k(t)\,\dd t
$$

Here $\theta(t)$ is $1$ for $t>0$ and $0$ for $t<0$, so there is no response before the cause. The symbol $0^+$ is a positive energy that tends to zero after the integration and makes it converge. $G_k(E)$ has the units of an inverse energy. More generally one may use two different states, $G_{kl}$. For bosons a commutator replaces the anticommutator.

The **spectral function** is

$$
A_k(E) = -\frac1\pi\,\mathrm{Im}\,G_k(E)
$$

It is never negative and has three key properties:

$$
G_k(E) = \int\frac{A_k(E')\,\dd E'}{E-E'+\mathrm i0^+},\qquad
\int A_k(E)\,\dd E = 1,\qquad
\langle\hat n_k\rangle = \int\frac{A_k(E)\,\dd E}{e^{\beta E}+1}
$$

$A_k(E)\,\dd E$ is the share of the state $|k\rangle$ found at energies between $E$ and $E+\dd E$. The part at $E<0$ describes, at low temperature, the removal of a particle, and the part at $E>0$ the addition.

## Derivation

**No interaction.** Let $K = \sum_k\xi_k\hat n_k$, with $\xi_k = \varepsilon_k-\mu$. Since $[a_k,\hat n_k] = a_k$, the equation of motion is $\mathrm i\hbar\,\dot a_k = [a_k,K] = \xi_ka_k$. Hence $a_k(t) = e^{-\mathrm i\xi_kt/\hbar}a_k$, and the anticommutator is $e^{-\mathrm i\xi_kt/\hbar}$ whatever the state of the system. The integral gives

$$
G_k(E) = \frac1{E-\xi_k+\mathrm i0^+},\qquad A_k(E) = \delta(E-\xi_k)
$$

because $1/(x+\mathrm i0^+)$ has imaginary part $-\pi\delta(x)$.

**General case.** Let $|m\rangle$ be the exact eigenstates of $K$, with eigenvalues $E_m$. Insert $\sum_n|n\rangle\langle n| = 1$ between the two operators in each half of the anticommutator. The matrix element $\langle m|a_k(t)|n\rangle$ equals $e^{\mathrm i(E_m-E_n)t/\hbar}\langle m|a_k|n\rangle$. In the second half exchange the names $m$ and $n$. Both halves then have the same time dependence, and

$$
A_k(E) = \frac1\Xi\sum_{mn}\big(e^{-\beta E_m}+e^{-\beta E_n}\big)\,\big|\langle m|a_k|n\rangle\big|^2\,\delta\big(E-(E_n-E_m)\big)
$$

This is the **Lehmann representation**. The state $|n\rangle$ has one particle more than $|m\rangle$. The spectral function is thus a list of exact energy differences, each weighted by how well the exact states match "the other state plus a particle in $|k\rangle$".

**The three properties.** The first repeats the free calculation for each term of the sum. The second follows by undoing the insertion, since the integral over $E$ is $\langle\{a_k,a_k^\dagger\}\rangle = 1$. For the third, note that with $E = E_n-E_m$

$$
\frac{e^{-\beta E_m}+e^{-\beta E_n}}{e^{\beta E}+1} = e^{-\beta E_n}
$$

so the integral becomes $\frac1\Xi\sum_{mn}e^{-\beta E_n}|\langle m|a_k|n\rangle|^2 = \langle a_k^\dagger a_k\rangle$. No assumption about the interaction was made.

## Quasiparticles and lifetime

In a large system the energy differences are so dense that $A_k$ is a smooth curve. If it has a peak of Lorentzian shape, centred at $\xi$ with half-width $\Gamma$ at half height, then

$$
G_k(E) = \frac1{E-\xi+\mathrm i\Gamma},\qquad G_k(t) = -\frac{\mathrm i}\hbar\,\theta(t)\,e^{-\mathrm i\xi t/\hbar}e^{-\Gamma t/\hbar}
$$

The amplitude decays, and its square decays with the time $\tau = \hbar/2\Gamma$. A half-width of $0.2\unit{eV}$, as in the figure, means $\tau = 1.6\unit{fs}$. When $\Gamma\ll|\xi|$ the added particle completes many oscillations before it is lost, and we call it a **quasiparticle**. In real metals the sharp peak carries only a fraction of the total weight $1$. The rest is spread in a broad background.

![Left: spectral functions of a free level at −1 eV, of the same level with a finite lifetime, and of an atom with repulsion 4 eV, whose weight is divided between −1 and 3 eV. Right: the corresponding signals in time, a steady oscillation, a damped one and a beat; all start from 1 because the total weight is 1](../../../figures/condensed-matter-physics/many-body-physics/greens-function-spectra.svg)

## Worked example: an atom with repulsion

Take one orbital with energy $\xi$ from the chemical potential, two spin states, and a repulsion $U$ when both are occupied:

$$
K = \xi(\hat n_\uparrow+\hat n_\downarrow)+U\hat n_\uparrow\hat n_\downarrow
$$

The equation of motion is $\mathrm i\hbar\,\dot a_\uparrow = (\xi+U\hat n_\downarrow)a_\uparrow$. Since $\hat n_\downarrow$ commutes with $K$, it is constant and may be treated as a number that is $0$ or $1$:

$$
\{a_\uparrow(t),a_\uparrow^\dagger\} = e^{-\mathrm i(\xi+U\hat n_\downarrow)t/\hbar}
$$

Averaging, with probability $\langle\hat n_\downarrow\rangle$ for the value $1$,

$$
G_\uparrow(E) = \frac{1-\langle\hat n_\downarrow\rangle}{E-\xi+\mathrm i0^+}+\frac{\langle\hat n_\downarrow\rangle}{E-\xi-U+\mathrm i0^+}
$$

Let $\xi = -1\unit{eV}$ and $U = 4\unit{eV}$, at room temperature. One electron is bound, a second would cost $\xi+U = 3\unit{eV}$. The atom holds one electron, with either spin, so $\langle\hat n_\downarrow\rangle = \tfrac12$. The spectrum has two lines of weight $\tfrac12$, at $-1\unit{eV}$ (removing the electron) and at $3\unit{eV}$ (adding another). They are separated by $U$, and the signal beats with period $h/U = 1.03\unit{fs}$.

The third property gives $\langle\hat n_\uparrow\rangle = \tfrac12\cdot1+\tfrac12\cdot0 = \tfrac12$, consistent with the starting point. A level of an independent electron cannot do this: a sharp level at $-1\unit{eV}$ would be full for both spins. The splitting of one state into two energies is a pure effect of interaction. In a crystal the two lines broaden into the bands of a *Mott insulator*.

## Response functions

The same construction describes the reaction to a weak field. Let a perturbation $-\phi(t)B$ act on the system, with $\phi$ a number and $B$ an operator such as the density. To first order the average of $X$ changes by $\int\chi_{XB}(t-t')\phi(t')\,\dd t'$, with

$$
\chi_{XB}(t) = \frac{\mathrm i}\hbar\,\theta(t)\,\langle[X(t),B(0)]\rangle
$$

This is the **Kubo formula**. The commutator comes from first-order perturbation theory in $\phi$, in which $B$ acts once from the left and once from the right, whatever the statistics of the particles. For $X = a_k^\dagger a_l$ and $B = a_l^\dagger a_k$, with $k\ne l$ and no interaction, the same steps as before give

$$
\chi(E) = \frac{\langle\hat n_k\rangle-\langle\hat n_l\rangle}{\xi_l-\xi_k-E-\mathrm i0^+}
$$

The poles are now differences of two one-particle energies: the field moves a particle from $k$ to $l$, which requires one of the two states to be fuller than the other.

## Checks

**Dimensions.** $G_k(t)$ is in $\mathrm{(J\,s)^{-1}}$ and $G_k(E)$ in $\mathrm{J^{-1}}$, so $\int A\,\dd E$ is a number.

**High energy.** For $|E|$ far beyond the whole spectrum, $G_k(E)\to1/E$, whatever the interaction, because $\int A\,\dd E = 1$.

**Limits of the atom.** For $U = 0$ the two terms merge into the free result.

**Numerical test.** For two sites with hopping and repulsion, diagonalizing $K$ on all $16$ states and summing the Lehmann formula reproduces the total weight $1$ and the directly computed $\langle\hat n_k\rangle$.

## Common mistakes

- **Reading $E$ as the energy of one electron.** It is a difference between energies of the whole system with $N+1$ and $N$ particles.
- **Confusing $A_k(E)$ with the occupation.** $A_k$ includes empty states. Only after multiplication by the Fermi function does it count particles.
- **Mixing conventions.** Many texts set $\hbar = 1$, define $A = -2\,\mathrm{Im}\,G$ with total weight $2\pi$, or measure energies from another zero.
- **Forgetting which correlator is meant.** Besides the retarded function there are the time-ordered one, used for perturbation theory at $T = 0$, and the one in imaginary time, used at $T>0$. All are determined by the same $A_k(E)$.

## Limits and connections

The one-particle function does not contain everything. Correlations between pairs of particles require functions with four operators, and the exact equation of motion of $G$ involves them. Except in small or special systems this chain must be cut by an approximation. *Feynman diagrams in many-body theory* organize such approximations. To a good approximation, and apart from a factor that depends on how light couples to the electrons, photoemission measures the part of $A_k$ below $\mu$ and inverse photoemission the part above it. For independent particles $G$ reduces to the *propagator* of quantum mechanics.
