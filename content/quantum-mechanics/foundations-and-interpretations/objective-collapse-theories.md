---
id: quantum-mechanics/foundations-and-interpretations/objective-collapse-theories
title: Objective collapse theories
summary: Modifications of the Schrodinger equation that cause spontaneous, physical collapse of the wave function.
prerequisites:
  - quantum-mechanics/foundations-and-interpretations/measurement-problem
tags: [quantum-mechanics, foundations, collapse-models, grw, csl]
aliases: [teorie del collasso oggettivo, modelli di riduzione dinamica, collasso spontaneo]
references:
  - title: Challenging Spontaneous Quantum Collapse with XENONnT
    author: XENON Collaboration
    url: https://arxiv.org/abs/2506.05507
    license: CC-BY-4.0
    note: Checked the GRW parameter values, the CSL and Diósi-Penrose limits at 90 % and 95 % confidence, the parameter plot and the restriction to white noise.
  - title: Search for Spontaneous Radiation from Wavefunction Collapse in the Majorana Demonstrator
    author: Majorana Collaboration
    url: https://arxiv.org/abs/2202.01343
    license: CC-BY-4.0
    note: Checked the germanium X-ray limit in the figure, for mass-proportional CSL with coherent emission from nuclei, at 95 % confidence.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Textbook quantum mechanics has two laws of change: the smooth Schrödinger evolution, and a sudden random collapse when a measurement occurs. It does not say what counts as a measurement. Objective collapse theories replace both with one law. Collapse is a physical process that happens everywhere, all the time, with or without instruments. It is so rare for a single particle that atoms behave as usual, and so frequent for a large body that a pointer is never in two places for long. Since the equations differ from the standard ones, so do the predictions, and laboratories are testing them.

## The idea in words

Imagine that each nucleon carries a very slow random clock. When it ticks, roughly once in several hundred million years, the wave function of that nucleon is squeezed to a region about a hundred nanometres wide. For one atom this can be ignored.

A pointer contains an enormous number of nucleons, so some clock ticks every fraction of a second. If the pointer is in a superposition of "left" and "right", the positions of all its nucleons are correlated. Localizing a single one on the left localizes the whole pointer on the left. One tick is enough, and the bigger the object the shorter the wait. This is the **amplification mechanism**, the core of every model of this kind.

## Precise statement: the GRW model

The standard example was published by Ghirardi, Rimini and Weber (GRW) in 1986. In one dimension, for $N$ particles with positions $x_1,\dots,x_N$:

1. Each particle undergoes spontaneous localizations at random times, independently, with a mean rate $\lambda$ ($\mathrm{s^{-1}}$).
2. If particle $k$ is localized around the point $a$, the state changes as
$$
\psi\ \to\ \frac{L_a\psi}{\lVert L_a\psi\rVert},\qquad L_a = \frac{1}{(\pi r_\text{C}^2)^{1/4}}\,\exp\!\Big[-\frac{(x_k-a)^2}{2r_\text{C}^2}\Big]
$$
where $r_\text{C}$ (m) is the localization length.
3. The centre $a$ is random, with probability density $p(a) = \lVert L_a\psi\rVert^2$.
4. Between localizations $\psi$ obeys the *Schrödinger equation*.

The constants $\lambda$ and $r_\text{C}$ are new constants of nature. GRW suggested $\lambda\approx10^{-16}\unit{s^{-1}}$ per nucleon and $r_\text{C}\approx10^{-7}\unit m$.

## Consequences, derived

**The probabilities add up to one.** The Gaussian $L_a^2$ is normalized in $a$, so $\int L_a^2\,\dd a = 1$ for every $x_k$, and $\int p(a)\,\dd a = \langle\psi|\psi\rangle = 1$.

**The Born rule comes out.** Let $\psi = c_1\phi_1+c_2\phi_2$, where the normalized packets $\phi_1$ and $\phi_2$ are narrower than $r_\text{C}$ and much farther apart than $r_\text{C}$. The density $p(a)$ then has two separate peaks, one at each packet, with areas $|c_1|^2$ and $|c_2|^2$. A centre near the first packet multiplies the second by a tiny factor. After normalization the state is practically $\phi_1$, as in the left panel of the figure.

**How fast coherence is lost.** Average over the centres, as for an ensemble in which nobody records $a$. In the position representation one localization changes the [density matrix](../open-systems/density-matrix.md) $\rho(x,x')$ by the factor
$$
\int\frac{1}{\sqrt{\pi r_\text{C}^2}}\,e^{-(x-a)^2/2r_\text{C}^2}\,e^{-(x'-a)^2/2r_\text{C}^2}\,\dd a = e^{-(x-x')^2/4r_\text{C}^2}
$$
The integral follows from $(x-a)^2+(x'-a)^2 = 2\big(a-\tfrac{x+x'}2\big)^2+\tfrac12(x-x')^2$. In a short time $\dd t$ a localization occurs with probability $\lambda\,\dd t$, so apart from the Schrödinger term
$$
\frac{\partial\rho(x,x')}{\partial t} = -\lambda\Big[1-e^{-(x-x')^2/4r_\text{C}^2}\Big]\rho(x,x')
$$
For $|x-x'|\gg r_\text{C}$ coherence decays at the rate $\lambda$. For $|x-x'|\ll r_\text{C}$ the rate is only $\lambda(x-x')^2/4r_\text{C}^2$. The diagonal elements do not change. This equation is linear in $\rho$, and this prevents the collapse from being used for signalling faster than light.

**Amplification.** Let a rigid body of $N$ nucleons be in a superposition of two places, with every nucleon displaced by much more than $r_\text{C}$. Any localization of any nucleon selects one place, so the rates add: the superposition decays at the rate $\Lambda = N\lambda$.

## Worked example: a cluster and a pointer

Take $\lambda = 10^{-16}\unit{s^{-1}}$ and one nucleon per atomic mass unit, $1.66\times10^{-27}\unit{kg}$.

- **One nucleon:** the mean waiting time is $1/\lambda = 10^{16}\unit s$, about $3.2\times10^8$ years.
- **A sodium cluster of mass $170\,000\unit u$**, the size for which interference was reported in 2025: $\Lambda\le1.7\times10^{-11}\unit{s^{-1}}$. The mean time is at least about $1900$ years, so a flight through an interferometer is unaffected.
- **An object of $1\unit{\mu g} = 10^{-9}\unit{kg}$:** $N = 6.0\times10^{17}$, $\Lambda = 60\unit{s^{-1}}$ and $1/\Lambda = 17\unit{ms}$.
- **A pointer of $1\unit{mg}$:** $1/\Lambda = 17\unit{\mu s}$, long before anyone can read it.

## The price: heating

A localization narrows the wave function and so broadens the momentum distribution. The factor $e^{-(x-x')^2/4r_\text{C}^2}$ corresponds to a random momentum kick with variance $\hbar^2/2r_\text{C}^2$ in each direction, because a Gaussian kick of variance $\sigma_p^2$ multiplies $\rho(x,x')$ by $e^{-\sigma_p^2(x-x')^2/2\hbar^2}$. In three dimensions a particle of mass $m$ gains energy, on average, at the rate
$$
\frac{\dd E}{\dd t} = \lambda\,\frac{3}{2m}\,\frac{\hbar^2}{2r_\text{C}^2} = \frac{3\hbar^2\lambda}{4mr_\text{C}^2}
$$
With the GRW values this is $5.0\times10^{-44}\unit W$ per nucleon, or $3.0\times10^{-17}\unit W$ per kilogram. A monatomic gas of free nucleons would warm by $8\times10^{-14}\unit K$ per year. The effect is tiny but not zero, and it makes the models testable without any superposition: the kicks shake mechanical devices, warm matter and make charges emit X-rays.

## Other models

**CSL** (continuous spontaneous localization, Ghirardi, Pearle and Rimini, 1990) replaces the jumps by a continuous random noise coupled to the density of matter. It respects the symmetry of identical particles, which GRW does not. In its usual form the rate is proportional to mass squared, and for a compact body smaller than $r_\text{C}$ it grows as $N^2$.

**The Diósi-Penrose proposal** links collapse to gravity. If the two branches have mass densities that differ by $\delta\mu(\vec r)$, the lifetime of the superposition is of order $\hbar/E_G$, with
$$
E_G = \frac G2\int\!\!\int\frac{\delta\mu(\vec r)\,\delta\mu(\vec r\,')}{|\vec r-\vec r\,'|}\,\dd^3r\,\dd^3r'
$$
where $G$ is the gravitational constant (conventions for the numerical factor differ). The integral diverges for point particles, so the masses must be smeared over a length $R_0$.

## What experiments say

No deviation from standard quantum mechanics attributable to collapse has been established. The right panel of the figure collects limits on $\lambda$ for CSL at $r_\text{C} = 10^{-7}\unit m$.

![Left: probability density of a superposition with weights 0.4 and 0.6, before and after one localization centred close to the right-hand packet; the dashed bell is the factor that multiplies the wave function. Right: collapse rate per nucleon at a localization length of 100 nm on a logarithmic scale, with experimental upper limits as bars with arrows and the proposals of GRW and Adler as circles](../../../figures/quantum-mechanics/foundations-and-interpretations/spontaneous-localization.svg)

- **Mechanical noise and heating.** Cold cantilevers, the test masses of LISA Pathfinder and the residual heat of cryogenic detectors give $\lambda\lesssim2\times10^{-10}$ to $3\times10^{-11}\unit{s^{-1}}$. This excludes the much larger rate that Stephen Adler proposed in 2007, $4\times10^{-8\pm2}\unit{s^{-1}}$.
- **X-rays.** For the usual form, proportional to mass squared, the strongest limit at this $r_\text{C}$ comes from the xenon detector XENONnT, in a paper of 2025: $\lambda/r_\text{C}^2<3.7\times10^{-3}\unit{s^{-1}\,m^{-2}}$ at 95% confidence. At $r_\text{C} = 10^{-7}\unit m$ this means $\lambda<3.7\times10^{-17}\unit{s^{-1}}$, below the original GRW value by a factor of $2.7$.
- **Gravity.** The same data require $R_0>4.5\times10^{-10}\unit m$. The version in which $R_0$ is the spread of the nuclei in a crystal, about $5\times10^{-12}\unit m$, had already been excluded in 2021, for the standard form of the dynamics.

These limits have a scope. The X-ray results assume *white* noise, with equal strength at all frequencies. If the noise is weak at X-ray frequencies, about $10^{17}$ to $10^{19}\unit{Hz}$, they do not apply, and the weaker mechanical limits take over. Larger values of $r_\text{C}$ also remain open. The rate cannot be made arbitrarily small, however, because then visible objects would no longer collapse quickly enough. So the white-noise model has a bounded window that experiments are closing.

## The case for collapse, and the objections

**For.** One law covers atoms and pointers. Measurements have single results, without extra variables or extra worlds. The Born rule is built into one dynamical law rather than added for a special class of processes. Above all, the proposal can be shown to be wrong.

**Against.**

- **Arbitrary constants.** The values of $\lambda$ and $r_\text{C}$ are chosen to agree with what we see, and the origin of the noise is unexplained. The gravitational version tries to answer this.
- **Energy.** Conservation of energy fails, though slightly. Models with dissipation limit the heating.
- **Tails.** A Gaussian is never zero, so the other branch keeps a tiny amplitude. Defenders say that what is real is the density of matter, or the localization events, and that the tail contributes practically nothing. Critics ask why a small amplitude should mean "not there".
- **Relativity.** The collapse acts at once on distant entangled particles. Relativistic versions have been constructed for special cases, but a generally accepted one with interactions is missing.

## Common mistakes

- **Confusing collapse with [decoherence](../open-systems/decoherence.md).** Both give a decaying $\rho(x,x')$. Decoherence leaves all branches in the state of the whole; here one branch really disappears, even in perfect isolation.
- **Thinking that an observer triggers the collapse.** Nothing in the postulates mentions observers.
- **Treating it as an interpretation.** It is a rival theory with different predictions.
- **Reading "GRW values excluded" as "collapse excluded".** The statement refers to one model with one kind of noise.

## Checks and connections

**Limits.** For $\lambda\to0$ the Schrödinger equation is recovered. For $r_\text{C}\to\infty$ a localization multiplies the state by a constant, and nothing happens. **Dimensions:** $\hbar^2/(mr_\text{C}^2)$ is an energy, and multiplying by $\lambda$ gives a power.

The equation for $\rho$ has the form of a *Lindblad equation*, as for an environment that cannot be removed. The other responses to the [measurement problem](measurement-problem.md) keep the Schrödinger equation: *Bohmian mechanics* adds particle positions, *many-worlds* accepts all the branches, and *QBism* changes the meaning of the state.
