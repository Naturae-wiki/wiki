---
id: optics/quantum-optics/photodetection
title: Photodetection
summary: Quantum theory of photon counting and the statistics of detection events.
prerequisites: [optics/quantum-optics/coherent-states]
tags: [quantum-optics, photodetection, photon-counting, shot-noise, quantum-efficiency, photon-statistics]
aliases: [fotorivelazione, conteggio di fotoni]
references:
  - title: Photon statistics
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Photon_statistics
    license: CC-BY-SA-4.0
    note: Checked the three regimes of count statistics, that sub-Poissonian light requires a quantized field, the Bose-Einstein law of thermal light and Mandel's formula for the counts.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A photodetector for weak light does not show a needle that moves smoothly. It clicks. Each click is one electron set free by the light and multiplied into a pulse large enough to be recorded. In equal intervals of time the number of clicks varies: 7, 4, 9, 6. How much of this variation belongs to the light, and how much to the detector?

The question has two answers, and it is instructive to see where they differ. One can treat the light as a classical wave that makes the atoms of the detector jump at random. The clicks are then random because the *jumps* are, and even perfectly steady light gives scattered counts. Or one can treat the light as made of photons, which the detector catches or misses. Then the scatter comes from the photon number and from the losses. For most light the two descriptions predict the same counts. For some light, only the second one works. The picture to keep in mind is a sieve: a detector of efficiency 0.6 lets through each photon with that probability, and tends to make every kind of light look like a random stream.

## What a detector responds to

A photon counter absorbs light: it destroys a photon and frees an electron. Split the electric field operator into $E = E^{(+)} + E^{(-)}$, where $E^{(+)}$ contains the annihilation operators and oscillates as $e^{-i\omega t}$, and $E^{(-)}$ is its Hermitian conjugate. In an absorption the field goes from its initial state $|i\rangle$ to some final state $|f\rangle$ with an amplitude proportional to $\langle f|E^{(+)}|i\rangle$. The final state of the field is not observed, so the probabilities of all of them are added. The rate of clicks is

$$
w \propto \sum_f|\langle f|E^{(+)}|i\rangle|^2 = \sum_f\langle i|E^{(-)}|f\rangle\langle f|E^{(+)}|i\rangle = \langle i|E^{(-)}E^{(+)}|i\rangle ,
$$

because the states $|f\rangle$ form a complete set. This holds for a weak interaction, treated to lowest order, and for a detector that responds equally to all the frequencies present. For one mode with annihilation operator $a$ the rate is proportional to $\langle a^\dagger a\rangle$, the mean number of photons.

The *order* of the operators matters. With $a$ on the right the rate is zero in the vacuum. A counter does not click in the dark because of the vacuum fluctuations, although $\langle E^2\rangle$ is not zero there. Products with all creation operators on the left are called **normally ordered**.

## Counts from a photon number

Let a detector of **quantum efficiency** $\eta$, between 0 and 1, measure a pulse that occupies one mode. Assume that each photon is registered with probability $\eta$, independently of the others. If the pulse has exactly $n$ photons, the number $m$ of counts is binomial, as for the losses of a [number state](fock-states.md). If the photon number has the distribution $P(n)$,

$$
P_\eta(m) = \sum_{n\ge m}P(n)\binom nm\eta^m(1-\eta)^{n-m} .
$$

**Mean and variance.** For fixed $n$, the mean of $m$ is $\eta n$ and the mean of $m^2$ is $\eta^2n^2 + \eta(1-\eta)n$. Averaging over $n$,

$$
\bar m = \eta\bar n, \qquad (\Delta m)^2 = \eta^2(\Delta n)^2 + \eta(1-\eta)\bar n .
$$

The first term is the noise of the light, reduced in scale. The second is **partition noise**, added by the random choice between catching and missing. Divide by $\bar m$ and subtract 1:

$$
\frac{(\Delta m)^2}{\bar m} - 1 = \eta\left[\frac{(\Delta n)^2}{\bar n} - 1\right] .
$$

The quantity in brackets is the **Mandel parameter** $Q$ of the light. It is $0$ for Poissonian light, positive for *super-Poissonian*, negative for *sub-Poissonian* light, and never below $-1$. The detector multiplies it by $\eta$. An inefficient detector cannot create a deviation from Poisson statistics, but it can hide one.

**Three states.**

- *Number state* $|n\rangle$: $Q = -1$, so $(\Delta m)^2 = (1-\eta)\bar m$.
- *Coherent state*: $P(n)$ is a Poisson distribution. Put $n = m + l$; the sum becomes

$$
P_\eta(m) = \frac{e^{-\bar n}(\eta\bar n)^m}{m!}\sum_{l=0}^\infty\frac{[(1-\eta)\bar n]^l}{l!} = e^{-\eta\bar n}\,\frac{(\eta\bar n)^m}{m!} ,
$$

again Poissonian, with mean $\eta\bar n$.

- *Thermal light in one mode*: $(\Delta n)^2 = \bar n + \bar n^2$, so $Q = \bar n$ and $(\Delta m)^2 = \bar m + \bar m^2$. The counts keep the thermal form with the smaller mean.

![Left: distribution of the counts for light in a single mode with 10 photons on average and a detector of efficiency 0.6, so 6 counts on average. The number state (bars) gives the narrowest distribution, the coherent state (dots) a Poisson distribution, thermal light (open squares) the widest, with zero as the most probable result. Right: variance of the counts divided by their mean, against the efficiency, for a mean of 2 photons. All three lines start from 1: a poor detector makes every light look Poissonian.](../../../figures/optics/quantum-optics/count-statistics-and-efficiency.svg)

## The semiclassical theory

Now treat the light as a classical wave that delivers the power $P(t)$ to the detector. Suppose that in a short time $\dd t$ a click occurs with probability $R(t)\,\dd t$, where $R = \eta P/(\hbar\omega)$ in $\mathrm{s^{-1}}$, independently of earlier clicks. Let $p_m(t)$ be the probability of $m$ clicks up to time $t$. There are $m$ clicks at $t + \dd t$ if there were $m$ and none was added, or $m-1$ and one was added:

$$
p_m(t+\dd t) = p_m(1 - R\,\dd t) + p_{m-1}R\,\dd t \quad\Rightarrow\quad \frac{\dd p_m}{\dd t} = R\,(p_{m-1} - p_m) .
$$

With $W = \int_0^TR\,\dd t$, the solution that starts from $p_0 = 1$ is $p_m = e^{-W}W^m/m!$. To check it, differentiate: $\dot p_m = \dot W\,(W^{m-1}/(m-1)! - W^m/m!)\,e^{-W}$ and $\dot W = R$. So a steady classical wave gives Poissonian counts. The randomness is entirely in the detector.

If the wave fluctuates from one interval to the next, $W$ is a random variable, and the average over its distribution is **Mandel's formula**:

$$
P(m) = \left\langle\frac{W^m}{m!}\,e^{-W}\right\rangle .
$$

A Poisson distribution of mean $W$ has $\langle m^2\rangle = W^2 + W$. Averaging over $W$,

$$
\bar m = \langle W\rangle, \qquad (\Delta m)^2 = \bar m + (\Delta W)^2 \ge \bar m .
$$

This is the dividing line. A classical wave, with whatever fluctuations, always gives a variance at least equal to the mean. Counts with $(\Delta m)^2 < \bar m$, after instrumental effects such as the dead time described below are excluded, cannot come from a classical field.

**The connection.** The quantum formula has the same appearance if $W$ is replaced by $\eta a^\dagger a$ and the products are normally ordered. In a coherent state each $a$ gives $\alpha$ and each $a^\dagger$ gives $\alpha^*$, so $W = \eta|\alpha|^2$ is an ordinary number, and the two theories agree exactly.

## Shot noise in a current

With strong light the pulses merge into a current $I$, in amperes. In a time $T$ the charge is $eN$, with $e$ the elementary charge and $N$ the number of electrons. For Poissonian counts $(\Delta N)^2 = \bar N$, and $I = eN/T$ has the variance

$$
(\Delta I)^2 = \frac{e^2\bar N}{T^2} = \frac{e\bar I}T .
$$

An average over a time $T$ passes the noise of a bandwidth $B = 1/(2T)$, in hertz. Hence the **shot noise** formula

$$
(\Delta I)^2 = 2e\bar IB .
$$

The relative noise falls as $1/\sqrt{\bar I}$.

## Worked examples

**Five photons, efficiency 0.6.** A pulse contains exactly five photons. The probabilities of $0,1,\dots,5$ counts are $0.010$, $0.077$, $0.230$, $0.346$, $0.259$, $0.078$. The mean is $3.0$ and the variance $0.4\times3.0 = 1.2$. A coherent pulse giving the same mean has variance $3.0$ and finds no counts with probability $0.050$; a thermal one has variance $12$ and finds none in one case out of four.

**One nanowatt.** At $633\unit{nm}$, $1.0\unit{nW}$ is a flux of $3.19\times10^9$ photons per second. With $\eta = 0.80$ the rate is $2.55\times10^9\unit{s^{-1}}$ and the current $\bar I = 0.41\unit{nA}$. In a bandwidth of $1\unit{MHz}$ the shot noise is $\sqrt{2e\bar IB} = 11\unit{pA}$, or $2.8\%$ of the signal. In $1\unit{\mu s}$ there are on average 2550 electrons, with a standard deviation of 50.

**Dead time.** After a click many counters are blind for a time $\tau_d$. If the true rate is $R$ and the measured one $R'$, the detector is blind for a fraction $R'\tau_d$ of the time, so $R' = R(1 - R'\tau_d)$ and

$$
R' = \frac{R}{1 + R\tau_d} .
$$

With $\tau_d = 50\unit{ns}$, a rate of $10^5\unit{s^{-1}}$ is underestimated by $0.5\%$, and one of $10^7\unit{s^{-1}}$ by a third. The formula assumes that photons arriving in the dead time do not prolong it. Dead time also spaces the clicks more regularly, so it can make the counts of ordinary light look sub-Poissonian.

## Checks and limiting cases

- **Perfect detector.** For $\eta = 1$ only $n = m$ survives and $P_1(m) = P(m)$: counting measures the photon number.
- **No detector.** For $\eta \to 0$ the ratio of variance to mean tends to 1 for every state.
- **Dimensions.** $e\bar IB$ is $\mathrm{C\cdot A\cdot s^{-1}} = \mathrm{A^2}$.
- **Two detectors in sequence.** Losses with $\eta_1$ and then $\eta_2$ multiply $Q$ by $\eta_1\eta_2$, as a single loss of $\eta_1\eta_2$ does.

## Common mistakes and limits

- **"Clicks prove photons".** Discrete clicks and shot noise also follow from a classical wave and a quantized detector. Sub-Poissonian counts, or the absence of coincidences, are needed.
- **Assuming that shot noise is always the least noise.** It is the least for *classical* light. A number state, or suitably *squeezed* light, does better, if the efficiency is high.
- **Reading thermal statistics in a lamp.** $\bar m + \bar m^2$ holds for one mode. If the counting time is long compared with the coherence time, or many modes reach the detector, the fluctuations of $W$ average out and the counts become nearly Poissonian.
- **Forgetting the dark counts.** Real counters also click without light, usually at random. These clicks add a Poissonian background and pull $Q$ towards zero.
- **Taking a click for a number.** Many detectors only distinguish "none" from "some". They measure $1 - P_\eta(0)$, not $m$.
- **Limits of the model.** Independent detection of each photon fails for a saturated detector, and the one-mode formulas need a pulse contained in one mode.

## Connections

The page adds a detector to the statistics of [Fock states](fock-states.md) and [coherent states](coherent-states.md). The Poisson and binomial laws come from [their own page](../../probability-and-statistics/probability/binomial-and-poisson-distributions.md). *Photon correlations* asks not only how many clicks there are but when, using the normally ordered product of two detections. *Squeezed states* are observed as a photocurrent with less than the shot noise.
