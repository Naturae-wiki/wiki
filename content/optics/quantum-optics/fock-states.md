---
id: optics/quantum-optics/fock-states
title: Fock states
summary: Number states of definite photon number, with no classical analogue.
prerequisites: [optics/quantum-optics/field-quantization]
tags: [quantum-optics, fock-states, photon-number, photon-statistics, antibunching, single-photons]
aliases: [stati di Fock, stati numero]
references:
  - title: Photon antibunching
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Photon_antibunching
    license: CC-BY-SA-4.0
    note: Checked the first observation of antibunching by Kimble, Dagenais and Mandel in resonance fluorescence, and that a variance below the mean is non-classical.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

How much light is in a pulse? For a classical wave the answer is an energy, which can have any value. For a quantized mode the energy comes in steps, and one can ask for a state with *exactly* three photons, or exactly one. These are the **number states**, or **Fock states**, named after Vladimir Fock. They are the simplest states of the quantum theory of light, and the strangest from the classical point of view.

Certainty about the number has a price. A state with exactly $n$ photons has no phase. At any instant, the field is as likely to point up as down, and its mean is zero at every time and place, although its energy is not. The picture to keep in mind is a wheel that is known to turn at a certain speed, while nothing at all can be known about the position of its spokes. Such light cannot be described as a wave with random amplitude and phase, however complicated the randomness. This page makes the statement precise and describes an experiment that can test it.

## Definition and construction

Take one mode of the field with angular frequency $\omega$, annihilation operator $a$ and $[a,a^\dagger] = 1$, as in [field quantization](field-quantization.md). The Fock state $|n\rangle$ is the normalized eigenstate of the photon number operator $\hat n = a^\dagger a$:

$$
\hat n|n\rangle = n|n\rangle, \qquad n = 0, 1, 2, \dots
$$

Its energy is $\left(n+\tfrac12\right)\hbar\omega$. From $a^\dagger|n\rangle = \sqrt{n+1}\,|n+1\rangle$, applied repeatedly to the vacuum,

$$
a^\dagger|0\rangle = |1\rangle, \quad (a^\dagger)^2|0\rangle = \sqrt2\,|2\rangle, \quad (a^\dagger)^3|0\rangle = \sqrt{3\cdot2}\,|3\rangle, \quad\dots\quad |n\rangle = \frac{(a^\dagger)^n}{\sqrt{n!}}\,|0\rangle .
$$

The states are orthogonal, being eigenstates of a Hermitian operator with different eigenvalues, and every state of the mode is a combination of them:

$$
\langle n|m\rangle = \delta_{nm}, \qquad |\psi\rangle = \sum_nc_n|n\rangle, \qquad \sum_n|c_n|^2 = 1 ,
$$

where $|c_n|^2$ is the probability of finding $n$ photons. For several modes one lists the numbers, $|n_1,n_2,\dots\rangle$. A single photon need not occupy a single mode: $(|1,0\rangle + |0,1\rangle)/\sqrt2$ has exactly one photon in total, shared between two modes.

**Sharp number.** In $|n\rangle$, $\langle\hat n\rangle = n$ and $\langle\hat n^2\rangle = n^2$, so the variance $(\Delta n)^2 = \langle\hat n^2\rangle - \langle\hat n\rangle^2$ is zero.

**Stationary.** Since $|n\rangle$ is an eigenstate of the energy, time only multiplies it by the phase factor $e^{-i(n+1/2)\omega t}$. No measurable quantity changes. Nothing oscillates in a Fock state, although we speak of light of frequency $\omega$.

## The field in a number state

Define two Hermitian operators, the **quadratures**,

$$
X_1 = \tfrac12\left(a + a^\dagger\right), \qquad X_2 = \tfrac{1}{2i}\left(a - a^\dagger\right) .
$$

They are pure numbers, with $a = X_1 + iX_2$ and $[X_1,X_2] = i/2$. In time, $a$ evolves as $ae^{-i\omega t}$, and the field of the standing wave between two mirrors becomes

$$
E_x(z,t) = \mathcal E_0\left(ae^{-i\omega t} + a^\dagger e^{i\omega t}\right)\sin kz = 2\mathcal E_0\left(X_1\cos\omega t + X_2\sin\omega t\right)\sin kz ,
$$

with $\mathcal E_0 = \sqrt{\hbar\omega/(\varepsilon_0V)}$ in $\mathrm{V/m}$. So $X_1$ and $X_2$ are the amplitudes of the cosine and sine parts of the oscillation.

In $|n\rangle$ both have mean zero, because $a$ and $a^\dagger$ change $n$. For the squares,

$$
\langle n|X_1^2|n\rangle = \tfrac14\langle n|a^2 + a^{\dagger2} + aa^\dagger + a^\dagger a|n\rangle = \tfrac14\left[(n+1) + n\right] = \frac{2n+1}{4} ,
$$

and the same for $X_2$. Hence $\Delta X_1\Delta X_2 = (2n+1)/4$. The least value permitted by the commutator is $\tfrac14$. Among the number states only the vacuum reaches it. The noise of the field *increases* with $n$.

**There is no preferred phase.** Shifting the phase of the oscillation by $\varphi$ is done by the operator $e^{-i\varphi\hat n}$. On a number state it gives $e^{-i\varphi n}|n\rangle$, the same state up to a factor of modulus 1. Every probability is unchanged. So the distribution of the field is the same at all phases, and the phase is completely undefined.

![Left: probability density of the field at an antinode, at any one instant, for 0, 1 and 4 photons. All three are symmetric about zero, and they become wider as the number grows. The horizontal unit is twice the vacuum field. Right: counts from a state of exactly 5 photons when each photon is lost with probability 0.2 (bars), compared with a Poisson distribution of the same mean, 4 (circles). The number state still has much smaller fluctuations.](../../../figures/optics/quantum-optics/fock-state-statistics.svg)

## Why there is no classical analogue

Send the light on a beam splitter that reflects and transmits equal parts, and put a detector on each output. Classically, a wave of instantaneous intensity $I$ gives each detector $I/2$, and the rates of detection are proportional to these intensities. The rate of *coincidences* is proportional to $\langle I^2\rangle$, where the average is over all possible fluctuations of $I$. Compare it with what independent clicks would give, $\langle I\rangle^2$:

$$
g^{(2)} = \frac{\langle I^2\rangle}{\langle I\rangle^2} \ge 1 ,
$$

because the variance $\langle I^2\rangle - \langle I\rangle^2$ cannot be negative. This holds for *every* classical wave, with any statistics.

In the quantum theory the beam splitter mixes the mode $a$ with the mode $b$ that enters by the other side, which is in the vacuum. The outputs are

$$
c = \frac{a + ib}{\sqrt2}, \qquad d = \frac{ia + b}{\sqrt2} .
$$

Coincidences are measured by $\langle\hat n_c\hat n_d\rangle = \langle c^\dagger d^\dagger dc\rangle$, as $c$ and $d$ commute. Acting on the vacuum of $b$, the operator $b$ gives zero, so on the right $dc$ can be replaced by $(ia)(a)/2$, and likewise on the left. The result is

$$
\langle\hat n_c\hat n_d\rangle = \tfrac14\langle a^\dagger a^\dagger aa\rangle, \qquad \langle\hat n_c\rangle = \langle\hat n_d\rangle = \tfrac12\langle a^\dagger a\rangle .
$$

Since $a^2|n\rangle = \sqrt{n(n-1)}\,|n-2\rangle$,

$$
g^{(2)} = \frac{\langle\hat n_c\hat n_d\rangle}{\langle\hat n_c\rangle\langle\hat n_d\rangle} = \frac{\langle a^\dagger a^\dagger aa\rangle}{\langle a^\dagger a\rangle^2} = \frac{n(n-1)}{n^2} = 1 - \frac1n \qquad (n \ge 1) .
$$

It is less than 1 for every number state, which no classical wave allows. The clearest case is $n = 1$: $g^{(2)} = 0$. One photon makes one detector click or the other, never both. The result needs no assumption on the efficiency of the detectors, because losses reduce numerator and denominator by the same factor.

A related sign of non-classical light is **antibunching**: coincidences are rarer at zero delay than at longer delays, which a steady classical source does not allow either. Kimble, Dagenais and Mandel first observed it, in work published in 1977, with the fluorescence of sodium atoms. An atom that has just emitted a photon must be excited again before it can emit another.

## Fragile states

Let each photon independently have the probability $\eta$ of surviving, because of a partly transparent mirror or an imperfect detector. The number $m$ that remains of $n$ follows the [binomial distribution](../../probability-and-statistics/probability/binomial-and-poisson-distributions.md),

$$
P(m) = \binom nm\eta^m(1-\eta)^{n-m}, \qquad \langle m\rangle = \eta n, \qquad (\Delta m)^2 = \eta(1-\eta)n .
$$

The number is no longer sharp. The variance is $1-\eta$ times the mean: below the Poisson value, for which they are equal, but close to it if losses are high. In a cavity where the energy decays at the rate $\kappa$, in $\mathrm{s^{-1}}$, each photon survives a time $t$ with probability $e^{-\kappa t}$, so all $n$ are still there with probability $e^{-n\kappa t}$. The state $|n\rangle$ lives $n$ times less than $|1\rangle$.

Producing such states is difficult for the same reason. Ordinary sources, lasers included, emit superpositions or mixtures of many numbers. Single photons come from single emitters, such as an atom that must be excited again before it can emit again, or from pairs of photons created together, where detecting one announces the other.

## Worked examples

**Ten photons and a good detector.** With $n = 10$ and $\eta = 0.90$, the mean count is $9.0$, and its standard deviation is $\sqrt{0.90} = 0.95$. Poissonian light with the same mean would have $3.0$. Yet the probability of counting all ten is only $0.90^{10} = 0.35$.

**A field without a mean.** In the cavity of the page on field quantization, with $\mathcal E_0 = 1.77\unit{V/m}$, the state with $n = 100$ has at an antinode the root-mean-square field $\mathcal E_0\sqrt{2n+1} = 25\unit{V/m}$ and zero mean field. A classical standing wave with the same energy above the vacuum oscillates with an amplitude $2\mathcal E_0\sqrt n = 35\unit{V/m}$, whose root mean square over time is also $25\unit{V/m}$. The energies agree. What differs is that the classical wave has a definite sign at each instant.

**A mixture.** A source gives one photon with probability $0.5$ and nothing otherwise. Then $\langle\hat n\rangle = 0.5$, $\langle a^\dagger a^\dagger aa\rangle = 0$ and still $g^{(2)} = 0$. The number is uncertain, but the light is as non-classical as before in this test.

## Checks and limiting cases

- **Vacuum.** For $n = 0$ the noise is $\Delta X_1 = \Delta X_2 = \tfrac12$, the minimum, and $g^{(2)}$ is not defined.
- **Large $n$.** $g^{(2)} \to 1$: coincidences no longer distinguish the state from a steady wave. But the mean field remains zero.
- **Perfect detector.** For $\eta = 1$, $P(m) = \delta_{mn}$.
- **Dimensions.** $X_1$, $X_2$ and $g^{(2)}$ are pure numbers. $\mathcal E_0$ carries the units of field.

## Common mistakes and limits

- **Thinking that large $n$ makes a Fock state classical.** Large numbers are not enough. A classical wave needs a phase, and so a spread of photon numbers.
- **Reading zero mean field as no field.** The mean of $E^2$, and the energy, are not zero.
- **Taking an attenuated laser pulse for a single photon.** It may contain one photon on average, but sometimes none and sometimes two.
- **Imagining the field of $|n\rangle$ as a wave with a random phase.** It gives the same mean field and energy, but $g^{(2)} = 1$, not $1 - 1/n$.
- **Forgetting the mode.** "One photon" is meaningful only when the mode, or the wave packet, is specified. The formulas here treat one mode and photons lost independently.

## Connections

The page develops the ladder of [field quantization](field-quantization.md). *Coherent states* superpose number states to recover a definite phase. *Photon correlations* extends $g^{(2)}$ to delays in time. In the *Jaynes-Cummings model* an atom exchanges one quantum at a time with a field in the state $|n\rangle$, at a rate that depends on $n$.
