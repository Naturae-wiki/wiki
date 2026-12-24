---
id: quantum-mechanics/approximation-methods/variational-method
title: Variational method
summary: Upper bound on the ground state energy obtained by minimizing the energy over a family of trial states.
prerequisites:
  - quantum-mechanics/postulates-and-formalism/observables-and-operators
tags: [quantum-mechanics, variational-method, ground-state, approximation-methods]
aliases: [metodo variazionale, principio variazionale]
references:
  - title: Variational method (quantum mechanics)
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Variational_method_(quantum_mechanics)
    license: CC-BY-SA-4.0
    note: "Checked the principle and its proof, the condition for excited states, and helium: Z = 27/16, about -77.5 eV, -75 eV for Z = 2, and the measured value near -79.0 eV."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

The lowest energy of a quantum system, its **ground-state energy**, can be estimated without solving any eigenvalue problem. One guesses a state, computes its mean energy, and knows with certainty that the true ground energy is not higher. If the guess contains adjustable parameters, one lowers the mean energy as far as they allow and keeps the best value. The method needs no small parameter, so it works where perturbation theory does not. Its variants are at the base of much of the numerical work on atoms, molecules and solids.

## The idea in words

A mean is never smaller than the smallest value being averaged. The mean energy of any state is an average over the possible energies of the system, with the probabilities as weights. It therefore cannot lie below the lowest of them. Every guess gives an upper bound, a bad guess a poor one and a good guess a tight one.

There is also a pleasant surprise. Near the ground state the mean energy, as a function of the state, is at the bottom of a valley, where the ground is flat. A small error in the state gives a much smaller error in the energy. This is why even crude guesses often give good energies.

## Precise statement

Let $H$ be the Hamiltonian, the operator of the total energy, with eigenvalues $E_0\le E_1\le E_2\le\dots$ in joules. For any nonzero **trial state** $|\psi\rangle$ in its domain, not necessarily normalized,
$$
E[\psi] = \frac{\langle\psi|H|\psi\rangle}{\langle\psi|\psi\rangle}\;\ge\;E_0
$$
Equality holds only if $|\psi\rangle$ is a ground state. In practice we choose a family $|\psi(\alpha)\rangle$ that depends on one or more parameters $\alpha$, compute $E(\alpha)$, and solve
$$
\frac{\partial E}{\partial\alpha} = 0
$$
The lowest value found is the best estimate of $E_0$ within the family, and it is an upper bound.

## Proof

Assume first that $H$ has a complete set of orthonormal eigenkets $|n\rangle$, as guaranteed by the [spectral theorem](../../algebra/linear-algebra/spectral-theorem.md) for a discrete spectrum. Expand the normalized trial state as $|\psi\rangle = \sum_nc_n|n\rangle$, and let $P_n = |c_n|^2$, with $\sum_nP_n = 1$. By the rules on the page [observables and operators](../postulates-and-formalism/observables-and-operators.md) the mean energy is $\sum_nP_nE_n$. Subtract $E_0 = \sum_nP_nE_0$:
$$
E[\psi]-E_0 = \sum_nP_n(E_n-E_0)\ge0
$$
because no term is negative. The sum is zero only if $P_n = 0$ for every level above the lowest. If part of the spectrum is continuous, an integral with non-negative weights is added and the argument does not change.

**Why the energy is better than the state.** Write the normalized trial state as $|\psi\rangle = \sqrt{1-\eta^2}\,|0\rangle+\eta\,|\chi\rangle$, where $|\chi\rangle$ is normalized and orthogonal to the ground state, and $\eta$ is a small real number measuring the error. Since $H|0\rangle = E_0|0\rangle$, the cross terms are proportional to $\langle0|\chi\rangle = 0$ and vanish. Hence
$$
E[\psi]-E_0 = \eta^2\big(\langle\chi|H|\chi\rangle-E_0\big)
$$
The error in the state is of order $\eta$, the error in the energy of order $\eta^2$.

**How good is the state?** Suppose that the ground level is not degenerate. The proof also gives $E[\psi]-E_0\ge(1-P_0)(E_1-E_0)$, so
$$
1-P_0\le\frac{E[\psi]-E_0}{E_1-E_0}
$$
If the energy error is small compared with the first gap, the trial state is close to the true one.

## Worked example: a quartic well

A particle of mass $m$ on a line has the Hamiltonian
$$
H = \frac{\hat p^2}{2m}+g\,\hat x^4
$$
with $\hat x$ and $\hat p$ the position and momentum operators and $g>0$ a constant in $\mathrm{J/m^4}$. The eigenvalues have no simple closed form, and there is no nearby solvable problem in which $x^4$ is a small correction.

**Trial state.** The potential is symmetric and confining, so we try a Gaussian of width $s$:
$$
\psi_s(x) = \frac{1}{(2\pi s^2)^{1/4}}\,e^{-x^2/4s^2}
$$
Its probability density is a normal distribution with standard deviation $s$, for which $\langle x^4\rangle = 3s^4$. For the kinetic term, $\langle\hat p^2\rangle = \hbar^2\int|\psi_s'|^2\,\dd x$. Since $\psi_s' = -x\psi_s/2s^2$, this equals $\hbar^2\langle x^2\rangle/4s^4 = \hbar^2/4s^2$. The mean energy is
$$
E(s) = \frac{\hbar^2}{8ms^2}+3gs^4
$$

**Minimum.** The first term grows when the particle is squeezed, the second when it spreads out. Setting $\dd E/\dd s = -\hbar^2/4ms^3+12gs^3 = 0$ gives $s^6 = \hbar^2/48mg$. With the natural units of energy and length
$$
\varepsilon = \Big(\frac{\hbar^4g}{m^2}\Big)^{1/3},\qquad \ell = \Big(\frac{\hbar^2}{mg}\Big)^{1/6}
$$
the best width is $s = 48^{-1/6}\,\ell = 0.525\,\ell$ and the bound is $E_\text{min} = 0.6814\,\varepsilon$. A numerical diagonalization gives $E_0 = 0.6680\,\varepsilon$. The simple Gaussian is $2.0\%$ too high.

**Numbers.** For an electron with $g = 1\unit{eV/nm^4}$, $\varepsilon = 0.1797\unit{eV}$ and $\ell = 0.651\unit{nm}$. Then $s = 0.342\unit{nm}$ and $E_\text{min} = 122.5\unit{meV}$, made of $81.7\unit{meV}$ of kinetic and $40.8\unit{meV}$ of potential energy. The numerical value is $120.1\unit{meV}$.

![Left: mean energy E(s) of a Gaussian trial state in a quartic well against its width s, with the falling kinetic part and the rising potential part; the minimum, marked by a dot, lies just above the true ground energy. Right: the best Gaussian (dashed) and the numerical ground-state wave function (solid) nearly coincide](../../../figures/quantum-mechanics/approximation-methods/quartic-gaussian-trial.svg)

**A larger family.** Multiplying the Gaussian by $1+bx^2$ adds a second parameter. Minimizing numerically over both gives $120.2\unit{meV}$, only $0.10\%$ above the numerical value. A family that contains the old one can never give a worse result.

## Linear families

A very useful choice is a combination of $N$ fixed, linearly independent states, $|\psi\rangle = \sum_jc_j|\phi_j\rangle$, with the coefficients as parameters. Let $H_{ij} = \langle\phi_i|H|\phi_j\rangle$ and $S_{ij} = \langle\phi_i|\phi_j\rangle$. Then $E\sum_{ij}c_i^*S_{ij}c_j = \sum_{ij}c_i^*H_{ij}c_j$. Differentiate with respect to $c_i^*$, treating $c_i^*$ and $c_i$ as independent, and set $\partial E/\partial c_i^* = 0$:
$$
\sum_j(H_{ij}-E\,S_{ij})\,c_j = 0
$$
This is a matrix eigenvalue problem, called the **Rayleigh-Ritz method**. For an orthonormal set $S = \mathbb 1$, and it is just the diagonalization of the $N\times N$ block of $H$. The lowest eigenvalue is an upper bound on $E_0$, and it can only go down as $N$ grows. The higher eigenvalues are upper bounds on the corresponding excited energies.

## A second example: the helium atom

Two electrons move around a nucleus of charge $2e$, taken as fixed. If they ignored each other, each would have the wave function $e^{-Zr/a_0}$ with $Z=2$, where $r$ is the distance from the nucleus and $a_0$ is the Bohr radius. In reality each electron partly hides the nucleus from the other. So keep the shape and make the effective charge $Z$ a parameter. Let $E_\text{h} = 27.21\unit{eV}$ be the atomic unit of energy. The standard integrals give a kinetic energy $Z^2$, an attraction to the nucleus $-4Z$ and a repulsion between the electrons $\tfrac58Z$, all in units of $E_\text{h}$:
$$
E(Z) = \Big(Z^2-4Z+\frac58Z\Big)E_\text{h}
$$
The minimum is at $Z = 27/16 = 1.69$, below $2$ as expected from the screening, and $E = -(27/16)^2E_\text{h} = -77.5\unit{eV}$. The energy needed to remove both electrons is measured to be $79.0\unit{eV}$. One parameter brings the estimate within $2\%$, compared with $-74.8\unit{eV}$ for the unadjusted $Z=2$.

## Checks

**Dimensions.** $\hbar^4g/m^2$ has units $\mathrm{(J\,s)^4\,(J/m^4)/kg^2} = \mathrm{J^3}$, using $1\unit{J} = 1\unit{kg\,m^2/s^2}$, so $\varepsilon$ is an energy.

**Balance of energies.** At the minimum $\hbar^2/4ms^2 = 12gs^4$, so the kinetic part $\hbar^2/8ms^2$ is twice the potential part $3gs^4$. The numbers $81.7$ and $40.8$ agree.

**Exact limit.** For the harmonic potential $\tfrac12m\omega^2x^2$ the same Gaussian gives $E(s) = \hbar^2/8ms^2+\tfrac12m\omega^2s^2$, with minimum $\tfrac12\hbar\omega$. This is the exact ground energy, because the family contains the true ground state.

**The bound on the state.** The numerical first excited energy is $2.394\,\varepsilon$, so $1-P_0\le0.0134/1.726 = 0.8\%$. The actual value is $0.16\%$.

## Common mistakes and limits

- **Forgetting the denominator.** For a state that is not normalized, $\langle\psi|H|\psi\rangle$ alone is not a bound on anything.
- **Reading the bound as an error estimate.** The method says that $E_0$ is below the result, not how far below. The usual test is to enlarge the family and see whether the value settles.
- **Expecting a bound on any excited level.** The mean energy of a single trial state is guaranteed to be an upper bound on $E_1$ only if the state is orthogonal to the true ground state. Symmetry often ensures this: in a symmetric well every odd function is orthogonal to the even ground state.
- **Trusting other quantities as much as the energy.** The mean of a different observable has an error of order $\eta$ in general, not $\eta^2$.
- **Using approximate matrix elements.** If $\langle H\rangle$ is computed with further approximations, or $H$ itself is simplified, the result may fall below the true energy.
- **Choosing functions outside the domain.** A trial function with a jump has infinite kinetic energy. A kink is allowed if the kinetic energy is computed as $\frac{\hbar^2}{2m}\int|\psi'|^2\,\dd x$.

## Connections

The method rests on the properties of Hermitian operators in [observables and operators](../postulates-and-formalism/observables-and-operators.md). Requiring $E[\psi]$ to be stationary under all changes of $\psi$ is a problem in the [calculus of variations](../../analysis/variational-and-asymptotic-methods/calculus-of-variations.md), and its solutions are exactly the eigenstates of $H$. The complementary approach for small corrections is *Time-independent perturbation theory*. Its energy to first order is the mean of $H$ in an unperturbed state, so for the ground state it is also a variational upper bound. The method is applied to electrons in atoms in the Hartree-Fock approximation and to the *hydrogen molecular ion* in the theory of the chemical bond.
