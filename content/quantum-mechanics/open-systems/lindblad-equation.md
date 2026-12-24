---
id: quantum-mechanics/open-systems/lindblad-equation
title: Lindblad equation
summary: Master equation for the density matrix of a system interacting with a Markovian environment.
prerequisites:
  - quantum-mechanics/open-systems/cptp-maps
tags: [quantum-mechanics, lindblad-equation, master-equation, open-systems, relaxation]
aliases: [equazione di Lindblad, equazione maestra di Lindblad, equazione GKSL]
references:
  - title: Lindbladian
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Lindbladian
    license: CC-BY-SA-4.0
    note: Checked the names and 1976 papers, non-negative rates, the freedom in the jump operators, the Born, Markov and rotating-wave approximations and thermal jump operators.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

An excited atom emits a photon at an unpredictable moment, a spin loses its phase, a cavity leaks light. In all these cases the state of the system changes gradually and irreversibly, and we would like a differential equation for it, as the Schrödinger equation is for an isolated system. If the environment keeps no memory of what it has received from the system, the equation has a definite form, the Lindblad equation. It adds to the unitary evolution a small number of terms, each describing one kind of random event.

## The idea in words

A [completely positive trace-preserving map](cptp-maps.md) takes the [density matrix](density-matrix.md) from the beginning of a time interval to its end. Now cut the interval into many short steps. If the environment forgets quickly, each step meets a fresh environment, and the same short map applies again and again. The change in a single short step then fixes the whole evolution.

In each short step one of two things happens. With high probability there is no event, and the state changes smoothly. With a small probability, proportional to the length of the step, a **quantum jump** occurs, such as the emission of a photon, and the state changes abruptly. The density matrix is the average over all these possible histories.

## Precise statement

A process without memory satisfies $\mathcal E_{t+s} = \mathcal E_t\mathcal E_s$ for all times $t,s\ge0$, where $\mathcal E_t$ is the map for a time $t$. This property is called **Markovian**, here in the strict sense of a *dynamical semigroup*. In finite dimension the density matrix then obeys

$$
\frac{\dd\rho}{\dd t} = -\frac{\mathrm i}{\hbar}\,[H,\rho]+\sum_k\gamma_k\Big(L_k\,\rho\,L_k^\dagger-\tfrac12L_k^\dagger L_k\,\rho-\tfrac12\rho\,L_k^\dagger L_k\Big)
$$

- $H$ is a self-adjoint operator in joules. It is the Hamiltonian of the system, possibly with energy shifts caused by the environment, and $[H,\rho] = H\rho-\rho H$.
- $L_k$ are the **jump operators**, or Lindblad operators, one for each kind of event. They are taken dimensionless here and need not be self-adjoint.
- $\gamma_k\ge0$ are **rates**, in $\mathrm{s^{-1}}$.

With all $\gamma_k = 0$ it is the von Neumann equation of an isolated system. The remaining sum is called the *dissipator*.

## Where it comes from

**One short step.** Write the map for a short time $\delta t$ with Kraus operators. As $\delta t\to0$ it must approach the identity, and $\rho$ must change by an amount proportional to $\delta t$. This suggests one operator close to $\mathbb 1$ and others of order $\sqrt{\delta t}$, which enter twice:

$$
K_0 = \mathbb 1+\Big(-\frac{\mathrm i}{\hbar}H-G\Big)\delta t,\qquad K_k = \sqrt{\gamma_k\,\delta t}\;L_k
$$

The operators $H$ and $G$ are self-adjoint: any operator can be split into such a pair.

**The sum rule fixes $G$.** Trace preservation requires $K_0^\dagger K_0+\sum_kK_k^\dagger K_k = \mathbb 1$. To first order in $\delta t$ the contributions of $H$ to $K_0^\dagger K_0$ cancel, and

$$
\mathbb 1-2G\,\delta t+\delta t\sum_k\gamma_kL_k^\dagger L_k = \mathbb 1\quad\Rightarrow\quad G = \tfrac12\sum_k\gamma_kL_k^\dagger L_k
$$

**Collect the terms.** To first order,

$$
K_0\rho K_0^\dagger = \rho-\frac{\mathrm i}{\hbar}[H,\rho]\,\delta t-(G\rho+\rho G)\,\delta t,\qquad \sum_kK_k\rho K_k^\dagger = \delta t\sum_k\gamma_kL_k\rho L_k^\dagger
$$

Add the two, subtract $\rho$, divide by $\delta t$ and let $\delta t\to0$. The Lindblad equation follows.

This argument shows that every equation of this form is physically acceptable, since its solution is a limit of many CPTP steps. That *every* semigroup of CPTP maps that is continuous in time has this form was assumed in the choice of the powers of $\delta t$. It is a theorem, proved in 1976 by Vittorio Gorini, Andrzej Kossakowski and George Sudarshan for finite dimension, and independently by Göran Lindblad for a class that includes infinite dimension with bounded generators.

**Reading the terms.** During a step $\delta t$ the jump $k$ happens with probability $\mathrm{tr}(K_k\rho K_k^\dagger) = \gamma_k\,\delta t\,\mathrm{tr}(L_k^\dagger L_k\rho)$, and it sends $\rho$ to $L_k\rho L_k^\dagger$ up to normalization. The two terms with the factor $\tfrac12$ describe the runs without a jump. They are not optional: without them the total probability would not be conserved.

## Worked example: a two-level system in a thermal environment

Let $|0\rangle$ be the ground state and $|1\rangle$ the excited state, with energy difference $\hbar\omega$, so $H = -\tfrac12\hbar\omega Z$ with $Z = |0\rangle\langle0|-|1\rangle\langle1|$. The environment is thermal radiation at temperature $T$, with a mean number of photons at frequency $\omega$

$$
\bar n = \frac{1}{e^{\hbar\omega/k_\text{B}T}-1}
$$

where $k_\text{B}$ is the Boltzmann constant. There are three kinds of event:

- emission, $L = |0\rangle\langle1|$ with rate $\Gamma(\bar n+1)$, where $\Gamma$ is the decay rate at zero temperature;
- absorption, $L = |1\rangle\langle0|$ with rate $\Gamma\bar n$;
- phase noise without energy exchange, $L = Z$ with rate $\gamma_\varphi/2$.

**Equations for the elements.** For emission, $L\rho L^\dagger = \rho_{11}|0\rangle\langle0|$ and $L^\dagger L = |1\rangle\langle1|$. The dissipator removes $\rho_{11}$ from the excited state, adds it to the ground state and multiplies the coherence $\rho_{01}$ by $-\tfrac12$. Absorption does the same with the levels exchanged. For phase noise $Z\rho Z-\rho$ leaves the populations alone and gives $-2\rho_{01}$. Altogether

$$
\dot\rho_{11} = -\Gamma(\bar n+1)\,\rho_{11}+\Gamma\bar n\,\rho_{00},\qquad
\dot\rho_{01} = \mathrm i\omega\,\rho_{01}-\Big[\tfrac12\Gamma(2\bar n+1)+\gamma_\varphi\Big]\rho_{01}
$$

**Solution.** Using $\rho_{00} = 1-\rho_{11}$, the excited population relaxes exponentially to $\rho_{11}^\text{eq} = \bar n/(2\bar n+1)$ and the coherence decays to zero:

$$
\rho_{11}(t) = \rho_{11}^\text{eq}+\big[\rho_{11}(0)-\rho_{11}^\text{eq}\big]e^{-t/T_1},\qquad |\rho_{01}(t)| = |\rho_{01}(0)|\,e^{-t/T_2}
$$

$$
\frac1{T_1} = \Gamma(2\bar n+1),\qquad \frac1{T_2} = \frac1{2T_1}+\gamma_\varphi
$$

Since $\gamma_\varphi\ge0$, a Lindblad evolution of this kind always has $T_2\le2T_1$.

**Numbers.** Take values typical in scale for a superconducting circuit: $\omega/2\pi = 5.0\unit{GHz}$, $T = 50\unit{mK}$, $T_1 = 50\unit{\mu s}$ and $1/\gamma_\varphi = 100\unit{\mu s}$. Then $\hbar\omega/k_\text{B}T = 4.80$ and $\bar n = 0.0083$, so in equilibrium the excited state has population $0.0082$. The coherence time follows from $1/T_2 = (0.010+0.010)\unit{\mu s^{-1}}$, so $T_2 = 50\unit{\mu s}$. Starting from $(|0\rangle+|1\rangle)/\sqrt2$, after $25\unit{\mu s}$ the excited population is $0.306$ and $|\rho_{01}| = 0.303$. The purity $\mathrm{tr}\,\rho^2$ is then $0.759$.

![Left: excited population at zero temperature; three single runs, drawn as thin dashed steps, drop from 1 to 0 at random times, and the average of 200 runs, shown by dots, follows the exponential solution of the Lindblad equation. Right: paths in the x-z plane of the Bloch ball at zero temperature, in the rotating frame, from the state + ; without phase noise the path is the solid curve, with strong phase noise of rate 2/T₁ the dashed curve, and both end at the ground state; dots mark the times 0.5, 1 and 2 in units of T₁](../../../figures/quantum-mechanics/open-systems/lindblad-relaxation.svg)

## Checks

**Trace and positivity.** By the cyclic property, $\mathrm{tr}(L\rho L^\dagger) = \mathrm{tr}(L^\dagger L\rho)$, so each dissipator has zero trace and $\mathrm{tr}\,\rho$ stays equal to $1$.

**Thermal equilibrium.** The ratio of the final populations is $\bar n/(\bar n+1) = e^{-\hbar\omega/k_\text{B}T}$, the Boltzmann factor.

**Zero temperature.** With $\bar n = 0$ and $\gamma_\varphi = 0$, $\rho_{11}$ is multiplied by $e^{-\Gamma t}$ and $\rho_{01}$ by $e^{-\Gamma t/2}$ in modulus. This is the amplitude damping map with decay probability $1-e^{-\Gamma t}$.

**Dimensions.** Each side has units $\mathrm{s^{-1}}$, because $[H,\rho]/\hbar$ is an energy divided by $\mathrm{J\,s}$ and $\gamma_k$ is a rate.

## Common mistakes

- **Adding damping by hand.** Making the coherences decay more slowly than $T_2 = 2T_1$, or using a negative constant rate, gives maps that are not completely positive. Negative eigenvalues then appear for some initial states, at zero temperature already for the system alone, in other cases perhaps only when it is entangled with a second system.
- **Treating the jump operators as unique.** Replacing $L$ by $L+a\mathbb 1$, with $a$ a complex number, and $H$ by $H+\tfrac{\hbar\gamma}{2\mathrm i}(a^*L-aL^\dagger)$ leaves the equation unchanged. The single-run pictures differ, but the average is the same.
- **Assuming that purity can only fall.** In the example the purity first drops and then rises again, because the system ends close to its ground state.
- **Reading the exponential as valid at all times.** At times shorter than the memory of the environment the decay starts more slowly than the equation predicts.

## Limits and connections

Deriving the equation from a microscopic model requires three approximations. The coupling must be weak, so that the environment is hardly changed (*Born*). The correlations of the environment must last for a time much shorter than $T_1$ and $T_2$ (*Markov*). The rates must be small compared with the differences between the transition frequencies involved, so that rapidly oscillating terms average out (*rotating wave*). In the example $1/\omega = 32\unit{ps}$, far below $50\unit{\mu s}$. A structured or slow environment, such as low-frequency noise or a few strongly coupled spins, violates the second condition. The spin model on the page about *decoherence* is a case with full memory, and its coherence can return.

The equation is the continuous-time form of the CPTP maps, as the Schrödinger equation is of unitary operators. It describes spontaneous emission and laser light in quantum optics, relaxation in magnetic resonance and the errors of a *qubit*. Its classical counterpart is the master equation for the probabilities of a random process.
