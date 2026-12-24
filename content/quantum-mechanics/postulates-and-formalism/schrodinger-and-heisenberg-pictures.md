---
id: quantum-mechanics/postulates-and-formalism/schrodinger-and-heisenberg-pictures
title: Schrodinger and Heisenberg pictures
summary: Equivalent descriptions of dynamics that place the time dependence in the states or in the operators.
prerequisites: [quantum-mechanics/postulates-and-formalism/schrodinger-equation]
tags: [quantum-mechanics, time-evolution, heisenberg-picture, unitary-operators]
aliases: [rappresentazione di Schrödinger e di Heisenberg, visuale di Schrödinger e di Heisenberg]
references:
  - title: Heisenberg picture
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Heisenberg_picture
    license: CC-BY-SA-4.0
    note: Checked the definition, the formula for the evolved operator, the comparison of the pictures, the 1925 origin and the remark on unequal-time commutators.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Quantum mechanics predicts numbers: probabilities and mean values of measured quantities at a given time. A mean value $\langle\psi|A|\psi\rangle$ contains a state and an operator, and the theory leaves us free to decide which of the two carries the change in time. In the **Schrödinger picture** the state moves and the operators stand still. In the **Heisenberg picture** the state stands still and the operators move. The predictions are identical, but the second choice makes quantum equations of motion look like classical ones.

## The idea in words

Imagine watching a turning arrow and recording its component along a fixed axis. You would record exactly the same numbers if the arrow were fixed and your axis turned at the same rate in the opposite direction. Only the relative orientation of arrow and axis enters the measurement.

The arrow is the state and the axis is the observable. The figure shows this literally for the direction of a spin one-half, which rotates about a magnetic field pointing out of the page.

![Spin seen along the field after a turn of 60 degrees. Left: the spin arrow has turned anticlockwise and the dashed axes x and y are fixed. Right: the spin arrow is fixed and the dashed axes have turned clockwise by the same angle. The thick projection of the spin on the x axis is 0.5 in both](../../../figures/quantum-mechanics/postulates-and-formalism/two-pictures-spin.svg)

## Precise statement

Let $H$ be the Hamiltonian, the energy operator, and suppose first that it does not depend on time. The [Schrödinger equation](schrodinger-equation.md) $\mathrm i\hbar\,\dd|\psi\rangle/\dd t = H|\psi\rangle$ is solved by the **evolution operator**
$$
|\psi_\text{S}(t)\rangle = U(t)\,|\psi_\text{S}(0)\rangle,\qquad U(t) = e^{-\mathrm iHt/\hbar}
$$
The exponent is dimensionless, because $Ht$ and $\hbar$ are both measured in $\mathrm{J\,s}$. As $H$ is self-adjoint, $U$ is unitary: $U^\dagger U = \mathbb 1$. The subscript S marks the Schrödinger picture. The Heisenberg picture, marked H, is defined by
$$
|\psi_\text{H}\rangle = |\psi_\text{S}(0)\rangle,\qquad A_\text{H}(t) = U^\dagger(t)\,A_\text{S}\,U(t)
$$
The two pictures coincide at $t=0$. Mean values agree at all times, since
$$
\langle\psi_\text{S}(t)|A_\text{S}|\psi_\text{S}(t)\rangle = \langle\psi_\text{S}(0)|U^\dagger A_\text{S}U|\psi_\text{S}(0)\rangle = \langle\psi_\text{H}|A_\text{H}(t)|\psi_\text{H}\rangle
$$
Probabilities agree too, because the probability of a result is itself the mean value of a projector.

| | Schrödinger picture | Heisenberg picture |
|---|---|---|
| State | moves: $U(t)\lvert\psi(0)\rangle$ | fixed |
| Observable | fixed, unless it contains $t$ explicitly | moves: $U^\dagger A_\text{S}U$ |
| Eigenvalues of the observable | fixed | the same, fixed |
| Equation of motion | Schrödinger equation | Heisenberg equation |

If $H$ depends on time, the same definitions hold with $U(t)$ defined as the solution of $\mathrm i\hbar\,\dd U/\dd t = H_\text{S}(t)\,U$ with $U(0) = \mathbb 1$. It is then no longer the simple exponential.

## Derivation of the Heisenberg equation

Differentiate $A_\text{H} = U^\dagger A_\text{S}U$ with the product rule, keeping the order of the factors. We need $\dd U/\dd t = -\tfrac{\mathrm i}{\hbar}H_\text{S}U$ and its adjoint $\dd U^\dagger/\dd t = \tfrac{\mathrm i}{\hbar}U^\dagger H_\text{S}$. Then
$$
\frac{\dd A_\text{H}}{\dd t} = \frac{\mathrm i}{\hbar}U^\dagger H_\text{S}A_\text{S}U - \frac{\mathrm i}{\hbar}U^\dagger A_\text{S}H_\text{S}U + U^\dagger\frac{\partial A_\text{S}}{\partial t}U
$$
Insert $UU^\dagger = \mathbb 1$ between $H_\text{S}$ and $A_\text{S}$ in the first two terms. Each product splits into Heisenberg operators, for instance $U^\dagger H_\text{S}UU^\dagger A_\text{S}U = H_\text{H}A_\text{H}$. The result is the **Heisenberg equation of motion**
$$
\frac{\dd A_\text{H}}{\dd t} = \frac{\mathrm i}{\hbar}[H_\text{H},A_\text{H}] + \Big(\frac{\partial A_\text{S}}{\partial t}\Big)_\text{H}
$$
The last term is present only if $A_\text{S}$ contains time explicitly, as a field switched on by the experimenter would.

Two consequences follow at once.

- **Algebra is preserved.** The same insertion shows that $(AB)_\text{H} = A_\text{H}B_\text{H}$. Hence if $[A,B] = C$ in one picture, then $[A_\text{H}(t),B_\text{H}(t)] = C_\text{H}(t)$ at equal times. In particular $[\hat x_\text{H}(t),\hat p_\text{H}(t)] = \mathrm i\hbar$ always.
- **Conserved quantities commute with $H$.** If $[H,A] = 0$ and $A$ has no explicit time dependence, $A_\text{H}$ is constant. Taking $A=H$ gives $H_\text{H} = H_\text{S}$ and the conservation of energy.

## Worked example: precession of an electron spin

Place an electron spin in a magnetic field $B = 1\unit{T}$ along $z$. With the Pauli operators $X$, $Y$, $Z$ the Hamiltonian is $H = \tfrac12\hbar\omega Z$. Here $\omega = g\mu_\text{B}B/\hbar$, where $g = 2.0023$ is the size of the electron's $g$-factor and $\mu_\text{B} = 9.274\times10^{-24}\unit{J/T}$ is the Bohr magneton. This gives $\omega = 1.761\times10^{11}\unit{s^{-1}}$ and a period $2\pi/\omega = 35.7\unit{ps}$.

**Heisenberg picture.** Using $[Z,X] = 2\mathrm iY$ and $[Z,Y] = -2\mathrm iX$,
$$
\frac{\dd X_\text{H}}{\dd t} = \frac{\mathrm i\omega}{2}[Z,X]_\text{H} = -\omega Y_\text{H},\qquad \frac{\dd Y_\text{H}}{\dd t} = \omega X_\text{H},\qquad \frac{\dd Z_\text{H}}{\dd t} = 0
$$
With $X_\text{H}(0) = X$ and $Y_\text{H}(0) = Y$ the solution is
$$
X_\text{H}(t) = X\cos\omega t - Y\sin\omega t,\qquad Y_\text{H}(t) = Y\cos\omega t + X\sin\omega t
$$
Let the state be the eigenket of $X$ with eigenvalue $+1$, for which $\langle X\rangle = 1$ and $\langle Y\rangle = 0$. Then $\langle X_\text{H}(t)\rangle = \cos\omega t$ and $\langle Y_\text{H}(t)\rangle = \sin\omega t$. After $5.95\unit{ps}$, one sixth of a period, $\langle X\rangle = 0.5$, as in the figure.

**Schrödinger picture.** The same state is $(|0\rangle+|1\rangle)/\sqrt2$, where $|0\rangle$ and $|1\rangle$ have energies $\pm\hbar\omega/2$. It evolves into $(e^{-\mathrm i\omega t/2}|0\rangle+e^{\mathrm i\omega t/2}|1\rangle)/\sqrt2$. Since $\langle X\rangle = 2\,\mathrm{Re}(\psi_0^*\psi_1)$, where $\psi_0$ and $\psi_1$ are the two components, $\langle X\rangle = \mathrm{Re}\,e^{\mathrm i\omega t} = \cos\omega t$. The answers coincide.

## A second example: spreading of a free packet

For a free particle of mass $m$, $H = \hat p^2/2m$. The Heisenberg equations are $\dd\hat p_\text{H}/\dd t = 0$ and $\dd\hat x_\text{H}/\dd t = \hat p_\text{H}/m$, so
$$
\hat x_\text{H}(t) = \hat x + \frac{\hat p\,t}{m}
$$
This is the classical law of uniform motion, now between operators. Take a real Gaussian packet of spread $s$, which has $\Delta p = \hbar/2s$ and no correlation between position and momentum: $\langle\hat x\hat p+\hat p\hat x\rangle = 0$ about its zero mean values. Squaring $\hat x_\text{H}(t)$ and taking the mean value gives
$$
\Delta x(t)^2 = s^2+\Big(\frac{\hbar t}{2ms}\Big)^2
$$
For an electron with $s = 1\unit{nm}$ the second term equals the first after $2ms^2/\hbar = 17.3\unit{fs}$, and after $100\unit{fs}$ the spread is $5.87\unit{nm}$. The Schrödinger picture gives the same formula, but only after solving a partial differential equation.

The same method handles a harmonic oscillator with angular frequency $\omega_0$, whose potential energy is $\tfrac12m\omega_0^2\hat x^2$. The Heisenberg equations are $\dd\hat x_\text{H}/\dd t = \hat p_\text{H}/m$ and $\dd\hat p_\text{H}/\dd t = -m\omega_0^2\hat x_\text{H}$. They are linear, so they are solved exactly as in classical mechanics:
$$
\hat x_\text{H}(t) = \hat x\cos\omega_0t+\frac{\hat p}{m\omega_0}\sin\omega_0t
$$
As $\omega_0\to0$, $\sin(\omega_0t)/\omega_0\to t$ and the free-particle result returns. Since every operator comes back to its initial value after one period, so does the spread of any packet: in an oscillator a packet may breathe, but it does not spread without limit.

## Checks

**Dimensions.** In the Heisenberg equation $[H,A]/\hbar$ has the units of $\mathrm{J}\cdot[A]/(\mathrm{J\,s}) = [A]/\mathrm s$, as a time derivative must.

**Classical limit.** Classical mechanics has $\dd A/\dd t = \{A,H\}$, with the Poisson bracket on the right. The Heisenberg equation has the same form with $\{A,H\}$ replaced by $[A,H]/\mathrm i\hbar$. For $H = \hat p^2/2m+V(\hat x)$ it gives $m\,\dd\hat x_\text{H}/\dd t = \hat p_\text{H}$ and $\dd\hat p_\text{H}/\dd t = -V'(\hat x_\text{H})$, which is Newton's second law written for operators.

**Limiting case.** If the state is an energy eigenket, $U$ only multiplies it by a phase, and $\langle A_\text{H}(t)\rangle$ is constant even though $A_\text{H}(t)$ itself changes.

## Common mistakes and limits

- **Moving both the state and the operator.** Writing $\langle\psi(t)|A_\text{H}(t)|\psi(t)\rangle$ counts the evolution twice. In the spin example it would give $\cos2\omega t$.
- **Swapping $U$ and $U^\dagger$.** Operators evolve as $U^\dagger AU$. The density operator $\rho$, which describes the state, evolves in the Schrödinger picture as $U\rho\,U^\dagger$, so its equation, $\dd\rho/\dd t = -\tfrac{\mathrm i}{\hbar}[H,\rho]$, has the opposite sign.
- **Assuming that commutators keep their value at different times.** For the free particle $[\hat x_\text{H}(t),\hat x_\text{H}(0)] = [\hat p,\hat x]\,t/m = -\mathrm i\hbar t/m$, which is not zero. Positions of the same particle at two times are incompatible observables.
- **Expecting to find a classical trajectory.** The operator equations look classical, but their mean values follow the classical path only in special cases, because $\langle V'(\hat x)\rangle$ is in general different from $V'(\langle\hat x\rangle)$.
- **Forgetting measurements.** Both pictures describe evolution between measurements. When a result is recorded the state changes in the Heisenberg picture as well.

## Connections

The equivalence rests on the unitary evolution generated by the [Schrödinger equation](schrodinger-equation.md) and on the algebra of [commutators](commutators.md). Taking mean values of the Heisenberg equation leads directly to the *Ehrenfest theorem*. The *Interaction picture* divides the time dependence between states and operators and is the starting point of time-dependent perturbation theory. Quantum field theory is usually written in the Heisenberg picture, where a field operator depends on time and position on an equal footing, as for the [free scalar field](../../quantum-field-theory/canonical-quantization/free-scalar-field.md).
