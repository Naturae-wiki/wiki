---
id: quantum-mechanics/open-systems/decoherence
title: Decoherence
summary: Loss of quantum coherence through entanglement with the environment, explaining the emergence of classical behavior.
prerequisites:
  - quantum-mechanics/open-systems/partial-trace
tags: [quantum-mechanics, decoherence, open-systems, environment, entanglement]
aliases: [decoerenza, decoerenza quantistica]
references:
  - title: Quantum decoherence
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Quantum_decoherence
    license: CC-BY-SA-4.0
    note: Checked Zeh's 1970 paper, Zurek's 1981-82 papers, the decay of off-diagonal terms, einselection, the 1996 Paris experiment and the statement that decoherence gives no collapse.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

An electron can be in a superposition of two places, and the two alternatives interfere. Nobody has seen a chair do the same, although chairs are made of electrons and nuclei that obey quantum mechanics. Decoherence is a large part of the explanation. A chair is never isolated: air molecules and light bounce off it all the time and carry away a record of where it is. That record alone is enough to make interference between different positions unobservable.

## The idea in words

Interference requires that the alternatives leave no trace of which one occurred. Suppose a system can be in state $|0\rangle$ or $|1\rangle$, and its surroundings react differently to the two. After a while the environment is in one state if the system is in $|0\rangle$ and in another if it is in $|1\rangle$. System and environment are then entangled. The superposition has not disappeared, but it now belongs to the pair, and someone who can measure only the system no longer finds interference.

It does not matter whether anyone reads the record. What counts is how well the two environment states could be told apart in principle. If they are identical there is no decoherence; if they are orthogonal the coherence of the system is completely gone.

## Precise statement

Let the system start in $c_0|0\rangle+c_1|1\rangle$, with $|c_0|^2+|c_1|^2 = 1$, and the environment in $|E\rangle$. Consider an interaction that leaves $|0\rangle$ and $|1\rangle$ unchanged but acts on the environment in a way that depends on them:

$$
\big(c_0|0\rangle+c_1|1\rangle\big)|E\rangle\ \longrightarrow\ |\Psi(t)\rangle = c_0|0\rangle|E_0(t)\rangle+c_1|1\rangle|E_1(t)\rangle
$$

The environment states $|E_0(t)\rangle$ and $|E_1(t)\rangle$ are normalized. The reduced state of the system is the [partial trace](partial-trace.md) of $|\Psi\rangle\langle\Psi|$ over the environment,

$$
\rho_S(t) = \begin{pmatrix}|c_0|^2 & c_0c_1^*\,r(t)\\ c_0^*c_1\,r^*(t) & |c_1|^2\end{pmatrix},\qquad r(t) = \langle E_1(t)|E_0(t)\rangle
$$

The number $r$, with $|r|\le1$, is the **decoherence factor**. **Decoherence** is the decay of $|r|$ towards zero. The time in which $|r|$ falls to $1/e$ is a **decoherence time** $\tau$, in seconds. The populations $|c_0|^2$ and $|c_1|^2$ do not change in this model, which is called *pure dephasing*.

## Where the formula comes from

**The reduced state.** The operator $|\Psi\rangle\langle\Psi|$ has four terms, $c_sc_{s'}^*\,|s\rangle\langle s'|\otimes|E_s\rangle\langle E_{s'}|$ with $s,s' = 0,1$. The partial trace replaces the environment factor by its trace, $\mathrm{tr}\,|E_s\rangle\langle E_{s'}| = \langle E_{s'}|E_s\rangle$. For $s = s'$ this is $1$. For $s = 0$, $s' = 1$ it is $r$.

**The loss of interference.** Take $c_0 = c_1 = 1/\sqrt2$, shift the relative phase of the two components by a controlled angle $\varphi$, and measure whether the system is in $|+\rangle = (|0\rangle+|1\rangle)/\sqrt2$. For real $r$, the off-diagonal elements are $\tfrac12re^{\pm\mathrm i\varphi}$, and

$$
P_+ = \langle+|\rho_S|+\rangle = \tfrac12\big(\rho_{00}+\rho_{11}+\rho_{01}+\rho_{10}\big) = \tfrac12\big(1+r\cos\varphi\big)
$$

A complex $r$ only shifts the pattern. The contrast of the fringes is $|r|$: they are complete for $|r| = 1$ and absent for $r = 0$, as in the right-hand panel of the figure.

**A solvable environment.** Let the environment be $N$ two-state systems, called spins, coupled to the system by

$$
H = \frac{\hbar}{2}\,Z\otimes\sum_{k=1}^N g_kZ_k
$$

Here $Z = |0\rangle\langle0|-|1\rangle\langle1|$ acts on the system, $Z_k$ is the same operator on spin $k$, and the couplings $g_k$ are in $\mathrm{rad/s}$. Each spin starts in $|+\rangle$. When the system is in $|0\rangle$, spin $k$ evolves with $e^{-\mathrm ig_ktZ_k/2}$; when it is in $|1\rangle$, with $e^{+\mathrm ig_ktZ_k/2}$. The overlap of the two results is $\langle+|e^{-\mathrm ig_ktZ_k}|+\rangle = \tfrac12(e^{-\mathrm ig_kt}+e^{\mathrm ig_kt}) = \cos g_kt$. The overlap of product states is the product of the overlaps, so

$$
r(t) = \prod_{k=1}^N\cos(g_kt)
$$

For short times $\ln\cos x\approx-x^2/2$, and the product becomes a Gaussian:

$$
r(t)\approx\exp\Big(-\frac{t^2}{2}\sum_kg_k^2\Big),\qquad \tau = \sqrt{\frac{2}{\sum_kg_k^2}}
$$

Many weak records act together. If the couplings have root-mean-square value $g$, then $\tau = \sqrt{2/N}\,/g$, which shrinks as the environment grows.

![Left: decoherence factor for 1, 4 and 20 environment spins with couplings of order g; one spin gives a full revival, twenty give a rapid decay that follows the Gaussian formula, shown by open circles. Right: interference fringes for three values of the decoherence factor; the contrast equals its modulus](../../../figures/quantum-mechanics/open-systems/coherence-decay.svg)

## Worked example: a spin and a dust grain

**Spin among spins.** Take $N = 100$ environment spins with $g = 1.0\times10^6\unit{rad/s}$ (an illustrative value). A single one of them would need $\pi/2g = 1.6\unit{\mu s}$ to bring the coherence to zero. All together they give $\tau = \sqrt{0.02}\,/10^6\unit s = 0.14\unit{\mu s}$.

**Grain in air.** Consider a grain of radius $a = 1\unit{\mu m}$ in a superposition of two places that are far apart compared with the thermal wavelength of a nitrogen molecule, $h/\sqrt{2\pi mk_\text{B}T} = 0.019\unit{nm}$ at $T = 300\unit K$, where $m$ is the mass of the molecule and $k_\text{B}$ the Boltzmann constant. We estimate that a single collision is then enough to record the position, because the scattered molecule ends in nearly orthogonal states. If collisions arrive at random at rate $\Gamma$, the factor $r$ is the probability that none has happened yet, so $|r| = e^{-\Gamma t}$ and $\tau = 1/\Gamma$.

Kinetic theory gives $\Gamma = \tfrac14n\bar v\cdot4\pi a^2$, with $n = p/k_\text{B}T$ the number density at pressure $p$ and $\bar v = \sqrt{8k_\text{B}T/\pi m} = 476\unit{m/s}$ the mean speed.

- At atmospheric pressure $n = 2.45\times10^{25}\unit{m^{-3}}$, $\Gamma = 3.7\times10^{16}\unit{s^{-1}}$ and $\tau = 2.7\times10^{-17}\unit s$.
- In an ultra-high vacuum of $10^{-8}\unit{Pa}$, $n = 2.4\times10^{12}\unit{m^{-3}}$ and $\tau = 0.28\unit{ms}$.

These are order-of-magnitude estimates that count only the gas. Light and thermal radiation add their own records, so the true times are shorter. In air at atmospheric pressure the correction is negligible, but in the vacuum it can be large. A perfectly black grain of this size at $300\unit K$ would emit about $5\times10^{11}$ infrared photons per second, with wavelengths around $10\unit{\mu m}$. If the two places are farther apart than that, one photon is a good record, and $\tau$ would be a few picoseconds instead of $0.28\unit{ms}$. A real grain emits fewer photons, because it is smaller than their wavelength, and closer places are recorded less well by each photon. Even so, a better vacuum alone does not protect a warm grain.

## Why some states survive

The example singles out $|0\rangle$ and $|1\rangle$. A system prepared in either of them stays pure, while their superpositions do not. The reason is that $Z$ commutes with the interaction. States that are not disturbed by the coupling to the environment are called **pointer states**, and their selection is called *einselection*, short for environment-induced superselection. Because most interactions depend on distance, everyday objects are typically found in states well localized in position. This is how classical-looking alternatives emerge from quantum dynamics.

## Checks

**No coupling.** If all $g_k = 0$, then $r = 1$ and the system stays pure.

**Purity.** For $c_0 = c_1 = 1/\sqrt2$, $\mathrm{tr}\,\rho_S^2 = \tfrac12(1+|r|^2)$. It falls from $1$ to $1/2$, the value of the maximally mixed state, while the state of the whole remains pure.

**Small environments.** With $N = 1$ the coherence vanishes at $t = \pi/2g$ and returns fully, up to a sign, at $\pi/g$. The information was stored, not destroyed. For couplings with no simple ratios the long-time average of $r^2$ is $2^{-N}$, because each $\cos^2$ averages to $\tfrac12$. For $N = 20$ the typical $|r|$ is $0.001$, and large revivals become extremely rare.

**Dimensions.** The product $g_kt$ is a pure number, and $n\bar va^2$ has units $\mathrm{m^{-3}\cdot m\,s^{-1}\cdot m^2 = s^{-1}}$.

## Common mistakes

- **Equating decoherence with collapse.** The reduced state becomes diagonal, but both outcomes are still in it. Decoherence explains why they do not interfere, not why one of them is observed. That remains the *measurement problem*.
- **Requiring an observer or a disturbance.** No observer is needed, and neither is an energy exchange. In the spin model the system's own energy and populations never change.
- **Confusing it with relaxation.** Relaxation changes the populations as the system approaches equilibrium. Dephasing affects only the coherences and is often much faster.
- **Judging it in the wrong basis.** Off-diagonal elements depend on the basis. The statement that they vanish refers to the pointer basis; the purity is independent of the choice.
- **Assuming exponential decay.** The spin model gives a Gaussian at short times. An exponential appears when independent events occur at a constant rate, as with collisions.

## History and connections

H. Dieter Zeh drew attention to the role of the environment in 1970, and Wojciech Zurek's papers of 1981 and 1982 developed the selection of pointer states. In 1996 the group of Serge Haroche in Paris measured the progressive loss of coherence of a superposition of field states in a cavity.

This page applies the [partial trace](partial-trace.md) to a system and its surroundings, using the coherences defined on the [density matrix](density-matrix.md) page. When the environment quickly forgets what it has recorded, the evolution of $\rho_S$ follows the *Lindblad equation*. Decoherence limits every *quantum computing platform*, and *quantum error correction* is designed to fight it.
