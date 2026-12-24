---
id: optics/quantum-optics/photon-correlations
title: Photon correlations and g2
summary: The second-order correlation function distinguishing bunched, coherent and antibunched light.
prerequisites: [optics/quantum-optics/photodetection, optics/coherence/intensity-interferometry]
tags: [quantum-optics, photon-correlations, antibunching, bunching, second-order-coherence, single-photon-sources]
aliases: [correlazioni di fotoni, funzione di correlazione del secondo ordine, antibunching dei fotoni]
references:
  - title: Photon antibunching
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Photon_antibunching
    license: CC-BY-SA-4.0
    note: Checked the meaning of antibunching and of sub-Poissonian light, the first observation by Kimble, Dagenais and Mandel in resonance fluorescence, and that a driven atom cannot emit two photons at once.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Three lamps have the same colour and the same mean brightness. The first is a hot gas, the second a laser, the third a single atom. No measurement of the spectrum or of the mean intensity needs to distinguish them. Yet their photons arrive with different rhythms. From the hot gas they tend to come in groups. From the laser they come completely at random, like raindrops. From the atom they come one at a time, with a pause after each, because an atom that has just emitted has to be excited again.

The tool that detects the rhythm is a question: *given that a photon has just been detected, how likely is another one a time $\tau$ later, compared with the average?* The answer, as a function of $\tau$, is called $g^{(2)}(\tau)$. The picture to keep in mind is a queue at a door. If people enter in families, seeing one makes the next more likely; through a turnstile, less likely; if they come independently, it tells you nothing.

## Definition

Consider steady light, whose statistical properties do not change in time. Let $E^{(+)}(t)$ be the part of the field operator that annihilates photons and $E^{(-)}(t)$ its Hermitian conjugate, as in [photodetection](photodetection.md). Detecting a photon at $t$ and another at $t+\tau$ applies $E^{(+)}$ twice to the state of the field. Summing over the unobserved final states, as for a single detection, gives the joint rate. Divided by the rate expected for independent events it is the **second-order correlation function**

$$
g^{(2)}(\tau) = \frac{\langle E^{(-)}(t)\,E^{(-)}(t+\tau)\,E^{(+)}(t+\tau)\,E^{(+)}(t)\rangle}{\langle E^{(-)}(t)E^{(+)}(t)\rangle^2}, \qquad \tau \ge 0 .
$$

It is a pure number, and $g^{(2)}(-\tau) = g^{(2)}(\tau)$. If $R$ is the mean rate of detections, in $\mathrm{s^{-1}}$, the rate of detections at a delay $\tau$ after a given one is $R\,g^{(2)}(\tau)$. For a single mode with annihilation operator $a$ it does not depend on $\tau$:

$$
g^{(2)} = \frac{\langle a^\dagger a^\dagger aa\rangle}{\langle a^\dagger a\rangle^2} = \frac{\langle n(n-1)\rangle}{\bar n^2} = 1 + \frac{(\Delta n)^2 - \bar n}{\bar n^2} .
$$

The last form shows the link with the statistics of numbers: the single-mode value is below 1 exactly when the light is sub-Poissonian.

**Names.** Light is **bunched** if $g^{(2)}(0) > g^{(2)}(\tau)$ for delays $\tau > 0$, and **antibunched** if $g^{(2)}(0) < g^{(2)}(\tau)$. For very long delays the detections normally become independent and $g^{(2)} \to 1$.

## Limits for a classical wave

For a classical wave of fluctuating intensity $I(t) \ge 0$ the operators become numbers and

$$
g^{(2)}(\tau) = \frac{\langle I(t)I(t+\tau)\rangle}{\langle I\rangle^2} .
$$

Two inequalities follow, whatever the fluctuations.

1. $\langle(I - \langle I\rangle)^2\rangle \ge 0$ gives $\langle I^2\rangle \ge \langle I\rangle^2$, so $g^{(2)}(0) \ge 1$.
2. $\langle[I(t) - I(t+\tau)]^2\rangle \ge 0$ gives $2\langle I^2\rangle - 2\langle I(t)I(t+\tau)\rangle \ge 0$, since $\langle I^2\rangle$ is the same at both times. So $g^{(2)}(\tau) \le g^{(2)}(0)$.

A violation of either proves that the light has no description as a classical wave. Antibunching violates the second, $g^{(2)}(0) < 1$ the first.

## Three kinds of light

**Thermal light.** The argument that led to the Siegert relation in [intensity interferometry](../coherence/intensity-interferometry.md) works also for one point at two times. With $\gamma(\tau)$ the degree of temporal coherence, for polarized light in one spatial mode,

$$
g^{(2)}(\tau) = 1 + |\gamma(\tau)|^2 .
$$

It is 2 at zero delay and falls to 1 after the coherence time.

**Coherent light.** Each annihilation operator acting on a [coherent state](coherent-states.md) gives a number, the numerator factorizes, and $g^{(2)}(\tau) = 1$ at every delay.

**A single emitter.** Take a two-level atom with decay rate $\Gamma$ from the excited to the ground state, pumped from the ground to the excited state at the rate $W$ by some incoherent process. Let $p(t)$ be the probability of being excited. Then

$$
\dot p = W(1-p) - \Gamma p, \qquad p_\infty = \frac{W}{W+\Gamma} .
$$

The rate of photons is $\Gamma p$. Detecting one means that the atom has just fallen into its ground state, so the clock starts again from $p = 0$: the solution is $p(\tau) = p_\infty\left[1 - e^{-(W+\Gamma)\tau}\right]$. The rate after a detection, divided by the mean rate, is

$$
g^{(2)}(\tau) = \frac{\Gamma p(\tau)}{\Gamma p_\infty} = 1 - e^{-(W+\Gamma)|\tau|} .
$$

It vanishes at $\tau = 0$. If the atom is driven instead by a resonant laser, it oscillates between its levels, and $g^{(2)}$ rises from zero with oscillations that can exceed 1. In such *resonance fluorescence* of sodium atoms Kimble, Dagenais and Mandel first saw antibunching, in 1977.

![Left: simulated detections with the same mean rate for thermal light, coherent light and a single emitter. Right: correlation function against delay. Thermal light with a Gaussian spectrum starts from 2, coherent light stays at 1, and a single emitter starts from 0, rising smoothly when it is pumped weakly and with oscillations when a strong resonant laser drives it. The characteristic time is the coherence time for the thermal light and the lifetime of the excited state for the emitter.](../../../figures/optics/quantum-optics/photon-streams-and-g2.svg)

## Several emitters and background

**$N$ independent emitters.** Let each be identical, with single-emitter correlation $g_1(\tau)$ and equal rate $r$. A pair of detections comes from the same emitter in $N$ ways and from two different, independent ones in $N(N-1)$ ways. If the waves of different emitters do not interfere on average at the detector, for instance because many modes are collected,

$$
g^{(2)}(0) = \frac{N r^2g_1(0) + N(N-1)r^2}{N^2r^2} = 1 - \frac1N \qquad\text{for } g_1(0) = 0 .
$$

Two equal emitters give $\tfrac12$. So a value below $\tfrac12$ is the usual evidence that a source is a single emitter. The conclusion is safe only for equally bright ones: a bright emitter with a faint companion also gives less than $\tfrac12$.

**Background.** Suppose that a fraction $\rho$ of the counts belongs to the source, and the rest is random and independent. Of the pairs, only the fraction $\rho^2$ has both members from the source, and all the others are uncorrelated:

$$
g^{(2)}_\text{meas}(\tau) = 1 + \rho^2\left[g^{(2)}(\tau) - 1\right] .
$$

**Losses.** An efficiency $\eta$ multiplies the joint rate by $\eta^2$ and the square of the mean rate by $\eta^2$. So $g^{(2)}$ does not depend on it, which is its great practical advantage over the variance of the counts.

## From g2 to the variance of the counts

Count for a time $T$ and let $\bar m = RT$. The mean number of ordered pairs of distinct detections is

$$
\langle m(m-1)\rangle = \int_0^T\!\!\int_0^TR^2g^{(2)}(t-t')\,\dd t\,\dd t' ,
$$

and since $(\Delta m)^2 = \langle m(m-1)\rangle + \bar m - \bar m^2$,

$$
(\Delta m)^2 = \bar m + R^2\int_0^T\!\!\int_0^T\left[g^{(2)}(t-t') - 1\right]\dd t\,\dd t' .
$$

For the pumped emitter and $T \gg 1/(W+\Gamma)$ the double integral is $-2T/(W+\Gamma)$, so the Mandel parameter of the counts is $Q = -2R/(W+\Gamma)$.

## Worked example: a single emitter

An emitter with a lifetime of $10\unit{ns}$, $\Gamma = 1.0\times10^8\unit{s^{-1}}$, is pumped at $W = 0.25\,\Gamma$. Its mean emission rate is $\Gamma W/(W+\Gamma) = 2.0\times10^7\unit{s^{-1}}$, and the dip of $g^{(2)}$ has a time constant $1/(W+\Gamma) = 8\unit{ns}$.

**Measurement.** The light is divided by a beam splitter between two counters, and the delays between a click on one and a click on the other are collected in a histogram. This is the *Hanbury Brown-Twiss arrangement*. It avoids the dead time that blinds a single counter after each click. Suppose each counter records $R_1 = R_2 = 5.0\times10^4\unit{s^{-1}}$ for $600\unit{s}$, and the histogram has bins of $\delta t = 1.0\unit{ns}$. Independent clicks would give

$$
R_1R_2\,\delta t\times600\unit{s} = 1500
$$

coincidences per bin. If the bin at zero delay contains 150, then $g^{(2)}(0) = 0.10$, with a statistical error $\sqrt{150}/1500 = 0.008$. It is well below $\tfrac12$. If the whole residue is due to background, $\rho = \sqrt{0.90} = 0.95$: about $5\%$ of the counts do not come from the emitter. This is a slight overestimate. Averaged over a bin from $-0.5$ to $+0.5\unit{ns}$, a perfect dip of $8\unit{ns}$ already gives $0.03$ and not zero; allowing for this, $\rho = 0.96$.

**The same light seen by its variance.** At full efficiency $Q = -2(2.0\times10^7)/(1.25\times10^8) = -0.32$. If only $2\%$ of the photons are detected, $Q = -0.0064$, a deviation of less than $1\%$ from Poisson statistics that is hard to separate from instrumental effects. The dip of $g^{(2)}$ is untouched by the losses.

## Checks and limiting cases

- **Number state.** $g^{(2)} = 1 - 1/n$; one photon gives 0.
- **Many emitters.** For $N \to \infty$ the formula gives 1. If all of them radiate into a *single* mode, their waves interfere and the value is 2, as for thermal light.
- **Classical bounds.** $1 + |\gamma(\tau)|^2$ satisfies both inequalities, because $|\gamma| \le 1 = |\gamma(0)|$.
- **Dimensions.** In the example, $R_1R_2\,\delta t$ is a rate; multiplied by a time it is a number.

## Common mistakes and limits

- **Identifying antibunching with sub-Poissonian light.** The first says that $g^{(2)}(\tau)$ rises above its value at zero delay, the second is a statement on the variance in a counting time. They often occur together, but neither implies the other.
- **Ignoring the time resolution.** If the detectors are slower than the structure in $g^{(2)}$, peak and dip are washed out. Light from an ordinary lamp measures $g^{(2)} \approx 1$ for this reason, not because it is coherent.
- **Deducing coherence from $g^{(2)} = 1$.** Any light with steady intensity gives 1, whatever its phase does.
- **Normalizing with the wrong value.** $g^{(2)}$ must tend to 1 at long delays. An emitter with a dark state also bunches at intermediate delays, and this level must not be used as the reference.
- **Saying that $g^{(2)}(0) = 0$ gives a photon on demand.** It says there are never two, not that there is always one.

## Connections

The page joins the counting theory of [photodetection](photodetection.md) with the arrangement of [intensity interferometry](../coherence/intensity-interferometry.md), and extends the beam-splitter argument of [Fock states](fock-states.md) to delays. The emitter with coherent oscillations is studied, with a quantized field, in the *Jaynes-Cummings model*. In *cavity quantum electrodynamics* one atom can make transmitted light antibunched.
