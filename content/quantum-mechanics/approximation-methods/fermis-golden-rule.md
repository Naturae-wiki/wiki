---
id: quantum-mechanics/approximation-methods/fermis-golden-rule
title: Fermi's golden rule
summary: Transition rate from an initial state to a continuum of final states, proportional to the squared matrix element.
prerequisites:
  - quantum-mechanics/approximation-methods/time-dependent-perturbation-theory
tags: [quantum-mechanics, perturbation-theory, transition-rate, density-of-states]
aliases: [regola d'oro di Fermi]
references:
  - title: Fermi's golden rule
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Fermi%27s_golden_rule
    license: CC-BY-SA-4.0
    note: "Checked the attribution to Dirac (1927) and Fermi, the name \"golden rule No. 2\", and the energy conditions for constant and harmonic perturbations."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

An excited atom emits light, a radioactive nucleus decays, an electron leaks out of a trap. In each case a system leaves one state and ends in any of a very large number of others, and experiment finds a constant probability of leaving per unit time. Fermi's golden rule computes that rate from two ingredients: how strongly the initial state is coupled to a final one, and how many final states are available at the right energy.

The formula was first obtained by Paul Dirac in 1927. Enrico Fermi later called it "golden rule No. 2", and the name stayed with him.

## The idea in words

A constant coupling between two states of *different* energy does not cause a steady transition. The amplitude for the second state receives contributions with a turning phase, and after a while they cancel. A coupling between two states of the *same* energy makes the amplitude grow in proportion to time, so the probability grows at first as $t^2$. Neither case has a constant rate.

A rate appears when there are many final states, closely spaced in energy. After a time $t$, the states that are still being fed are those within about $h/t$ of the initial energy, where $h$ is Planck's constant. The probability of each grows as $t^2$, while the number of them shrinks as $1/t$. The total therefore grows as $t$, and its slope is the transition rate.

## Precise statement

Let $H = H_0 + V$, where $H_0$ has eigenstates $|i\rangle$ (initial) and $|f\rangle$ (final) with energies $E_i$ and $E_f$. The perturbation $V$ is weak and constant after it is switched on at $t=0$. The final states form a continuum, or a set so dense that it can be treated as one. Then the probability per unit time of leaving $|i\rangle$ is

$$
\Gamma = \frac{2\pi}{\hbar}\,|V_{fi}|^2\,\rho(E_f)\Big|_{E_f=E_i}
$$

- $V_{fi} = \langle f|V|i\rangle$ is the **matrix element**, in joules.
- $\rho(E)$ is the **density of states**, the number of final states per unit energy, in $\mathrm{J^{-1}}$: there are $\rho(E)\,\dd E$ of them between $E$ and $E+\dd E$. Only states of the kind counted in $\rho$ and coupled with the same $V_{fi}$ belong to one formula. If the coupling depends on direction or spin, the rates to the different groups are added.
- $\Gamma$ is the **transition rate**, in $\mathrm{s^{-1}}$.

The same content is often written for one final state, $\Gamma_{i\to f} = \frac{2\pi}{\hbar}|V_{fi}|^2\,\delta(E_f-E_i)$, with the [Dirac delta](../../analysis/distributions-and-function-spaces/dirac-delta.md). This expression has a meaning only after summing or integrating over $f$, which turns the delta into $\rho(E_i)$.

## Derivation

**One final state.** First-order [time-dependent perturbation theory](time-dependent-perturbation-theory.md) gives the amplitude

$$
c_f(t) = -\frac{\mathrm i}{\hbar}\int_0^t V_{fi}\,e^{\mathrm i\omega_{fi}t'}\,\dd t',\qquad \omega_{fi} = \frac{E_f-E_i}{\hbar}
$$

With $V_{fi}$ constant the integral is $(e^{\mathrm i\omega_{fi}t}-1)/\mathrm i\omega_{fi} = e^{\mathrm i\omega_{fi}t/2}\,\sin(\omega_{fi}t/2)/(\omega_{fi}/2)$. Its squared modulus gives

$$
P_f(t) = \frac{|V_{fi}|^2}{\hbar^2}\,\frac{\sin^2(\omega_{fi}t/2)}{(\omega_{fi}/2)^2}
$$

As a function of $\omega_{fi}$ this is a central peak of height $|V_{fi}|^2t^2/\hbar^2$, with first zeros at $\omega_{fi}=\pm2\pi/t$, that is at energy offsets $\pm h/t$.

![Left: probability of one final state against its energy offset, at time t and at 2t; doubling the time makes the peak four times higher and half as wide. Right: survival probability of a state coupled to a long wire, where the exact curve follows the exponential exp(−Γt) and the first-order line 1 − Γt only touches it at the start](../../../figures/quantum-mechanics/approximation-methods/golden-rule-window-and-decay.svg)

**Sum over final states.** The total probability of having left is $\sum_fP_f$. Replace the sum by an integral over energy, weighted with $\rho$, and use $\dd E_f = \hbar\,\dd\omega$:

$$
P(t) = \int\rho(E_i+\hbar\omega)\,\frac{|V_{fi}|^2}{\hbar^2}\,\frac{\sin^2(\omega t/2)}{(\omega/2)^2}\,\hbar\,\dd\omega
$$

If $t$ is long enough, the peak is much narrower than the energy range over which $\rho$ and $|V_{fi}|^2$ change. Both can then be taken out of the integral at $\omega=0$. The peak dominates, so extending the limits to $\pm\infty$ costs little. With $u=\omega t/2$,

$$
\int_{-\infty}^{\infty}\frac{\sin^2(\omega t/2)}{(\omega/2)^2}\,\dd\omega = 2t\int_{-\infty}^{\infty}\frac{\sin^2u}{u^2}\,\dd u = 2\pi t
$$

because the last integral equals $\pi$. Collecting the factors, $P(t) = \frac{2\pi}{\hbar}|V_{fi}|^2\rho(E_i)\,t$. This is linear in $t$, and its coefficient is $\Gamma$.

**Oscillating perturbation.** Let $V(t) = W e^{-\mathrm i\omega t}+W^\dagger e^{\mathrm i\omega t}$ with $\omega>0$ and $W$ a constant operator. The first term changes the exponent in $c_f$ to $\omega_{fi}-\omega$, and the peak moves to $E_f = E_i+\hbar\omega$. The same steps give $\Gamma = \frac{2\pi}{\hbar}|W_{fi}|^2\rho(E_i+\hbar\omega)$: the system absorbs $\hbar\omega$. The second term describes emission, with $E_f = E_i-\hbar\omega$. For a perturbation $F\cos\omega t$, the operator $W$ is $F/2$, not $F$.

## When the rule holds

Three times must be well separated.

- **Not too early.** Let $w$ be the energy range over which $|V_{fi}|^2\rho$ is nearly constant around $E_i$. The peak is narrower than this only for $t\gg\hbar/w$.
- **Not too late for first order.** The derivation assumes that $|i\rangle$ is hardly depleted, so $\Gamma t\ll1$. For longer times the losses must be taken from what is left. If the coupling is weak and smooth, $\dd P_i/\dd t = -\Gamma P_i$, so the survival probability is $P_i(t)=e^{-\Gamma t}$, with mean lifetime $\tau = 1/\Gamma$. This result needs a treatment beyond first order, but the rate in it is the golden-rule one.
- **Not long enough to resolve single levels.** If the final states are really discrete, with spacing $1/\rho$, the sum may be replaced by an integral only for $t\ll h\rho$.

## Worked example: an electron leaking into a wire

An electron is trapped in a localized state of energy $E_i=1\unit{eV}$, measured from the bottom of the band of a one-dimensional wire of length $L=1\unit{\mu m}$. The wire states are standing waves with $E_n=\hbar^2\pi^2n^2/2mL^2$. Each is coupled to the trap with the same $|V_{fi}|=1\unit{meV}$, a value chosen for the example, and spin does not flip.

**Density of states.** One state corresponds to each integer $n$, so $\rho = \dd n/\dd E = 1/(\dd E_n/\dd n)$. With $\dd E_n/\dd n = \hbar^2\pi^2n/mL^2 = \pi\hbar v/L$, where $v=\pi\hbar n/mL$ is the speed,

$$
\rho = \frac{L}{\pi\hbar v},\qquad v=\sqrt{\frac{2E_i}{m}} = 5.93\times10^5\unit{m/s}
$$

This gives $\rho = 815\unit{eV^{-1}}$: neighbouring levels are $1.23\unit{meV}$ apart.

**Rate.** With $\hbar = 6.582\times10^{-16}\unit{eV\,s}$,

$$
\Gamma = \frac{2\pi\,(10^{-3}\unit{eV})^2\,(815\unit{eV^{-1}})}{6.582\times10^{-16}\unit{eV\,s}} = 7.78\times10^{12}\unit{s^{-1}},\qquad \tau = 128\unit{fs}
$$

**Validity.** The coupling is constant and $\rho$ varies over about $1\unit{eV}$, so the early limit is $\hbar/(1\unit{eV})\approx0.7\unit{fs}$. The late limit is $h\rho = 3.37\unit{ps}$, about 26 lifetimes. The rule should work between them.

**Exact test.** The model can be solved by diagonalizing $H$ numerically. At $t=20\unit{fs}$ the exact survival probability is $0.856$; first order gives $1-\Gamma t=0.844$, and $e^{-\Gamma t}=0.856$. At $t=\tau$ the exact value is $0.368$, equal to $e^{-1}$ to three digits. At $3.7\unit{ps}$, however, it has climbed back to $0.50$. The reason is visible in $h\rho = 2L/v$: this is the time for the electron to reach the far end of the wire and return. In a truly infinite wire it never comes back.

## Checks

**Dimensions.** $|V|^2\rho/\hbar$ has units $\mathrm{J^2\cdot J^{-1}/(J\,s)} = \mathrm{s^{-1}}$.

**Size of the box.** The length $L$ is a device for counting and must not affect the physics. For a localized trap, the normalized waves have amplitude proportional to $L^{-1/2}$, so $|V_{fi}|^2\propto1/L$ while $\rho\propto L$. The product is independent of $L$.

**Limiting case.** If there are no final states at the initial energy, $\rho=0$ and the rate vanishes, however large $V$ is within the limits of first order. Such a state is stable at this order, and only higher orders could open other routes.

## Common mistakes

- **Applying it to two discrete levels.** With no continuum, and nothing else to broaden the levels, the populations oscillate and there is no constant rate.
- **Mismatched normalization.** $\rho$ and $|V_{fi}|^2$ must refer to the same normalization of the final states. Mixing box-normalized waves with a density for another convention gives a wrong rate, often with wrong units.
- **Counting too many final states.** If $V$ conserves spin, a density of states that includes both spin directions doubles the rate wrongly.
- **Reading the peak width as broken conservation of energy.** The spread $h/t$ is in the unperturbed energy $E_f$, which is not the total energy while $V$ acts.
- **Using $\Gamma t$ as a probability at late times.** It passes 1 at $t=\tau$; the correct quantity is $1-e^{-\Gamma t}$.

## Connections

The page completes [time-dependent perturbation theory](time-dependent-perturbation-theory.md) for the case of a continuum. The opposite situations, a slow and an abrupt change of the Hamiltonian, are treated in the *Adiabatic approximation* and the *Sudden approximation*. The rule gives the first-order cross section of the *Born approximation* when the final states are plane waves. With a quantized electromagnetic field it gives rates of spontaneous emission, and with the weak interaction it gives the spectrum of electrons in beta decay, where the density of states of the emitted particles sets most of the shape.
