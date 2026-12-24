---
id: quantum-mechanics/postulates-and-formalism/interaction-picture
title: Interaction picture
summary: Intermediate picture where operators evolve with the free Hamiltonian and states with the perturbation.
prerequisites: [quantum-mechanics/postulates-and-formalism/schrodinger-and-heisenberg-pictures]
tags: [quantum-mechanics, time-evolution, perturbation-theory, unitary-operators]
aliases: [rappresentazione di interazione, visuale di interazione, rappresentazione di Dirac]
references:
  - title: Interaction picture
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Interaction_picture
    license: CC-BY-SA-4.0
    note: Checked the definitions of the state and operators, which part of the Hamiltonian drives each, the name Dirac picture and the use in perturbation theory.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Many Hamiltonians are the sum of a large part that we can solve and a smaller part that we cannot. An atom in a weak light wave is an example: the atom alone is understood, and the light is a disturbance. The **interaction picture**, also called the Dirac picture, is built for this situation. It gives the known motion to the operators and leaves in the state only the motion caused by the disturbance. If the disturbance is weak, the state then changes slowly, and slow changes are what approximation methods handle well.

## The idea in words

The page on the [Schrödinger and Heisenberg pictures](schrodinger-and-heisenberg-pictures.md) shows that a turning state with a fixed observable gives the same numbers as a fixed state with an observable turning the opposite way. Nothing forces us to move all the time dependence at once. We may move only a part of it.

Think of filming a dancer who spins quickly on a platform and slowly raises an arm. From the ground the arm traces a complicated spiral. A camera that turns with the platform sees only the arm going up. The interaction picture is that turning camera: it rotates with the motion we already know. The left side of the figure shows this for a spin, whose spiral path becomes a straight line.

## Precise statement

Split the Hamiltonian, in joules, as
$$
H(t) = H_0 + V(t)
$$
where $H_0$ does not depend on time and has known energies, and $V(t)$ is the **interaction** or perturbation. Let $U_0(t) = e^{-\mathrm iH_0t/\hbar}$ be the evolution operator that $H_0$ would produce alone. Marking the Schrödinger picture with S and the interaction picture with I, define
$$
|\psi_\text{I}(t)\rangle = U_0^\dagger(t)\,|\psi_\text{S}(t)\rangle,\qquad A_\text{I}(t) = U_0^\dagger(t)\,A_\text{S}\,U_0(t)
$$
The two pictures coincide at $t=0$. Mean values are unchanged, because $U_0U_0^\dagger = \mathbb 1$:
$$
\langle\psi_\text{I}|A_\text{I}|\psi_\text{I}\rangle = \langle\psi_\text{S}|U_0U_0^\dagger A_\text{S}U_0U_0^\dagger|\psi_\text{S}\rangle = \langle\psi_\text{S}|A_\text{S}|\psi_\text{S}\rangle
$$
The equations of motion are, for an $A_\text{S}$ without explicit time dependence,
$$
\mathrm i\hbar\,\frac{\dd}{\dd t}|\psi_\text{I}\rangle = V_\text{I}(t)\,|\psi_\text{I}\rangle,\qquad \frac{\dd A_\text{I}}{\dd t} = \frac{\mathrm i}{\hbar}[H_0,A_\text{I}]
$$
with $V_\text{I} = U_0^\dagger V U_0$. States are driven by the interaction alone and operators by $H_0$ alone.

| Picture | State evolves with | Operators evolve with |
|---|---|---|
| Schrödinger | $H_0+V$ | nothing |
| Interaction | $V_\text{I}$ | $H_0$ |
| Heisenberg | nothing | $H_0+V$ |

## Derivation

Differentiate $|\psi_\text{I}\rangle = U_0^\dagger|\psi_\text{S}\rangle$ with the product rule. From $\dd U_0^\dagger/\dd t = \tfrac{\mathrm i}{\hbar}U_0^\dagger H_0$ and the Schrödinger equation,
$$
\mathrm i\hbar\,\frac{\dd}{\dd t}|\psi_\text{I}\rangle = -U_0^\dagger H_0|\psi_\text{S}\rangle + U_0^\dagger(H_0+V)|\psi_\text{S}\rangle = U_0^\dagger V|\psi_\text{S}\rangle
$$
The $H_0$ terms cancel, which is the purpose of the definition. Writing $|\psi_\text{S}\rangle = U_0|\psi_\text{I}\rangle$ turns the right side into $U_0^\dagger VU_0|\psi_\text{I}\rangle = V_\text{I}|\psi_\text{I}\rangle$. The equation for $A_\text{I}$ is the Heisenberg equation with $H$ replaced by $H_0$, and its proof is the same.

**In components.** Let $|n\rangle$ be the eigenkets of $H_0$ with energies $E_n$, and expand $|\psi_\text{I}(t)\rangle = \sum_nc_n(t)|n\rangle$. Apply $\langle n|$ to the equation of motion and insert the completeness relation. Since $U_0|m\rangle = e^{-\mathrm iE_mt/\hbar}|m\rangle$,
$$
\mathrm i\hbar\,\dot c_n = \sum_m\langle n|V(t)|m\rangle\,e^{\mathrm i\omega_{nm}t}\,c_m,\qquad \omega_{nm} = \frac{E_n-E_m}{\hbar}
$$
If $V=0$ the coefficients $c_n$ are constant. The Schrödinger coefficients are $e^{-\mathrm iE_nt/\hbar}c_n$, so $|c_n|^2$ is the probability of finding energy $E_n$ of $H_0$ in both pictures.

**As a series.** Integrating from $0$ to $t$ gives an equation that contains the unknown state on both sides:
$$
|\psi_\text{I}(t)\rangle = |\psi_\text{I}(0)\rangle - \frac{\mathrm i}{\hbar}\int_0^tV_\text{I}(t_1)\,|\psi_\text{I}(t_1)\rangle\,\dd t_1
$$
Substituting the equation into its own right side, again and again, gives the **Dyson series**, $|\psi_\text{I}(t)\rangle = U_\text{I}(t)|\psi_\text{I}(0)\rangle$ with
$$
U_\text{I}(t) = \mathbb 1 - \frac{\mathrm i}{\hbar}\int_0^t\!V_\text{I}(t_1)\,\dd t_1 + \Big(\!-\frac{\mathrm i}{\hbar}\Big)^2\!\int_0^t\!\dd t_1\!\int_0^{t_1}\!\dd t_2\,V_\text{I}(t_1)V_\text{I}(t_2) + \dots
$$
The later time stands on the left. Keeping only the first integral is first-order perturbation theory.

## Worked example: flipping a spin on resonance

Place an electron spin in a static field of $1\unit{T}$ along $z$, so that $H_0 = \tfrac12\hbar\omega Z$ with $\omega = 1.761\times10^{11}\unit{s^{-1}}$. Here $X$, $Y$, $Z$ are the Pauli operators. Add a field of $1\unit{mT}$ that rotates in the $xy$ plane at the same rate $\omega$:
$$
V(t) = \tfrac12\hbar\Omega\,(X\cos\omega t+Y\sin\omega t),\qquad \Omega = 1.761\times10^{8}\unit{s^{-1}}
$$
The operators evolving under $H_0$ were found on the previous page: $X_\text{I} = X\cos\omega t-Y\sin\omega t$ and $Y_\text{I} = Y\cos\omega t+X\sin\omega t$. Substituting them for $X$ and $Y$ in $V(t)$, the terms in $Y$ cancel and those in $X$ add up to
$$
V_\text{I} = \tfrac12\hbar\Omega\,X
$$
A problem with a time-dependent Hamiltonian has become one with a constant Hamiltonian. Because $X^2 = \mathbb 1$, its solution is
$$
U_\text{I}(t) = e^{-\mathrm i\Omega tX/2} = \cos\frac{\Omega t}{2}\,\mathbb 1-\mathrm i\sin\frac{\Omega t}{2}\,X
$$
Start in $|0\rangle$, the eigenket of $Z$ with eigenvalue $+1$. The component along the other eigenket $|1\rangle$ is $-\mathrm i\sin(\Omega t/2)$, so the flip probability is
$$
P(t) = \sin^2\frac{\Omega t}{2}
$$
The flip is complete at $t = \pi/\Omega = 17.84\unit{ns}$. In this time the static field turns the spin through $500$ full revolutions, and none of them appears in the interaction picture.

![Left: tip of the spin arrow seen along the static field, from spin up at the centre to the horizontal plane at the rim, for a drive 20 times weaker than the static field. The solid spiral is the Schrödinger picture and the dashed straight line the interaction picture. Right: exact flip probability, which oscillates between 0 and 1, and the dashed first-order estimate, which passes 1 at a drive angle of 2](../../../figures/quantum-mechanics/postulates-and-formalism/interaction-picture-spin-flip.svg)

**First order.** The first two terms of the series give $U_\text{I}\approx\mathbb 1-\tfrac{\mathrm i}{2}\Omega t\,X$, hence $P\approx(\Omega t/2)^2$. At $2\unit{ns}$ this is $0.0310$ against the exact $0.0307$. At $10\unit{ns}$ it is $0.775$ against $0.594$, and soon afterwards it exceeds $1$.

**Off resonance.** If the weak field turns at a different rate $\omega_\text{d}$, let $\delta = \omega_\text{d}-\omega$. The same substitution gives $\langle1|V_\text{I}|0\rangle = \tfrac12\hbar\Omega\,e^{\mathrm i\delta t}$, and the first-order amplitude is $-\tfrac{\mathrm i}{2}\Omega\int_0^te^{\mathrm i\delta t_1}\dd t_1$. Its squared modulus is
$$
P(t)\approx\frac{\Omega^2}{\delta^2}\,\sin^2\frac{\delta t}{2}
$$
For $\delta = 10\,\Omega$ the probability never exceeds about $1\%$. A phase that turns quickly averages the effect of the drive to almost nothing.

## Checks

**Dimensions.** $V_\text{I}\,t/\hbar$ is an energy times a time divided by an action, so every term of the series is a pure number.

**Limiting cases.** With $V=0$, $|\psi_\text{I}\rangle$ is constant and the interaction picture is the Heisenberg picture. With $H_0=0$, $U_0 = \mathbb 1$ and it is the Schrödinger picture.

**Second order.** For the constant $V_\text{I}$ of the example the ordered double integral equals $t^2/2$ times $V_\text{I}^2$, so the second-order term is $-\tfrac12(\Omega t/2)^2\,\mathbb 1$. This is the next term in the expansion of $\cos(\Omega t/2)$, as it should be.

**Off-resonant limit.** As $\delta\to0$, $\sin(\delta t/2)/\delta\to t/2$, and the resonant first-order result returns.

## Common mistakes and limits

- **Forgetting to transform $V$.** The state is driven by $V_\text{I} = U_0^\dagger VU_0$, not by $V$. Even a constant $V$ gives a time-dependent $V_\text{I}$, unless it commutes with $H_0$.
- **Writing $U_\text{I} = \exp\big(-\tfrac{\mathrm i}{\hbar}\int V_\text{I}\,\dd t\big)$ in general.** This holds if $V_\text{I}$ commutes with itself at different times, as in the resonant example. Otherwise the order of the factors in the series matters.
- **Taking the picture as an approximation.** The change of picture is exact. The approximation enters only when the series is cut.
- **Trusting low orders at long times.** Weakness of $V$ compared with $H_0$ is not enough. On resonance the first order needs $\Omega t\ll1$, however small $\Omega/\omega$ is.
- **Comparing states of different pictures.** $|\psi_\text{S}\rangle$ and $|\psi_\text{I}\rangle$ are different kets. Only mean values and probabilities, computed with state and operators of the same picture, can be compared.

The splitting into $H_0$ and $V$ is a choice, and a different choice gives a different interaction picture. A good $H_0$ is solvable and contains the fast motion.

## Connections

This page combines the two earlier [pictures](schrodinger-and-heisenberg-pictures.md) and uses the unitary evolution of the [Schrödinger equation](schrodinger-equation.md). The equations for the $c_n$ are the starting point of *Time-dependent perturbation theory*, and their off-resonant solution leads to *Fermi's golden rule*. The Dyson series, with interacting fields in place of the spin, is the usual route to scattering amplitudes in quantum field theory.
