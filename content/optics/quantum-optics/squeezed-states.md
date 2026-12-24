---
id: optics/quantum-optics/squeezed-states
title: Squeezed states
summary: States with reduced noise in one quadrature at the expense of the other.
prerequisites: [optics/quantum-optics/coherent-states]
tags: [quantum-optics, squeezed-states, quadratures, quantum-noise, homodyne-detection, parametric-amplification]
aliases: [stati compressi, stati squeezed, luce compressa]
references:
  - title: "Understanding Squeezed States of Light Through Wigner's Phase-Space"
    author: "Sibel Başkal, Marilyn E. Noz"
    url: "https://arxiv.org/abs/2606.23102"
    license: "CC-BY-4.0"
    note: "Section 6.2: squeezed vacuum as an ellipse of minimum uncertainty, mean photon number and photon-number variance (its lambda is 2r here)."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Even a perfect laser beam is noisy. In a [coherent state](coherent-states.md) the amplitudes of the cosine and of the sine part of the oscillation are uncertain by the same amount as in the vacuum. This noise does not come from a badly built laser, and no filter removes it. It seems to be a floor below which optics cannot go.

But the uncertainty relation limits only the *product* of the two uncertainties. Nothing prevents one of them from being smaller, if the other is larger. The picture to keep in mind is a balloon held in the hands: press it in one direction and it bulges in the other, with the same volume. In the plane of the two amplitudes, the round spot of the vacuum becomes an ellipse. A light field in such a state is **squeezed**. If the measurement is sensitive only to the narrow direction, it is quieter than the vacuum itself.

## Definition

Take one mode with annihilation operator $a$, $[a,a^\dagger] = 1$, and the quadratures

$$
X_1 = \tfrac12(a+a^\dagger), \qquad X_2 = \tfrac1{2i}(a-a^\dagger), \qquad \Delta X_1\,\Delta X_2 \ge \tfrac14 .
$$

They are pure numbers. Vacuum and coherent states have $\Delta X_1 = \Delta X_2 = \tfrac12$. More generally, the quadrature at the angle $\theta$ is

$$
X_\theta = X_1\cos\theta + X_2\sin\theta = \tfrac12\left(ae^{-i\theta} + a^\dagger e^{i\theta}\right) .
$$

A state is squeezed if there is an angle for which $\Delta X_\theta < \tfrac12$. The basic example is the **squeezed vacuum** $S(r)|0\rangle$, with a real **squeezing parameter** $r$:

$$
S(r) = \exp\left[\tfrac r2\left(a^2 - a^{\dagger2}\right)\right], \qquad \Delta X_1 = \tfrac12e^{-r}, \qquad \Delta X_2 = \tfrac12e^{r} .
$$

The product remains $\tfrac14$. The amount is often quoted in decibels, as the ratio of the noise *power* to that of the vacuum: $-10\log_{10}e^{-2r} = 8.69\,r$ decibels.

## Where it comes from: photons created in pairs

The exponent contains $a^2$ and $a^{\dagger2}$: photons are destroyed and created two at a time. A nonlinear crystal does this when it is illuminated by a strong pump at twice the frequency of the mode. A pump photon of frequency $2\omega$ divides into two of frequency $\omega$. Treat the pump as a classical wave that is not depleted, neglect losses, and use the frame that rotates with the mode, in which the free oscillation $e^{-i\omega t}$ is removed. For a suitable phase of the pump the Hamiltonian is

$$
H = \frac{i\hbar\chi}{2}\left(a^2 - a^{\dagger2}\right),
$$

where $\chi$, in $\mathrm{s^{-1}}$, is proportional to the pump amplitude and to the nonlinearity. Then $e^{-iHt/\hbar} = S(r)$ with $r = \chi t$. In the Heisenberg picture $\dot a = \tfrac i\hbar[H,a]$. Since $[a^2,a] = 0$ and $[a^{\dagger2},a] = -2a^\dagger$,

$$
\dot a = -\frac\chi2\left[a^2 - a^{\dagger2},a\right] = -\frac\chi2\,(2a^\dagger) = -\chi a^\dagger, \qquad \dot a^\dagger = -\chi a .
$$

Sum and difference separate:

$$
\dot X_1 = -\chi X_1, \quad \dot X_2 = +\chi X_2 \quad\Rightarrow\quad X_1(t) = e^{-r}X_1(0), \quad X_2(t) = e^{r}X_2(0) .
$$

One quadrature is deamplified, the other amplified. The crystal is a swing pushed at twice its frequency: the pushes help one phase of the motion and oppose the other. Applied to the vacuum, which has zero mean and equal uncertainties, this gives the result stated above. In terms of $a$,

$$
a(t) = a\cosh r - a^\dagger\sinh r .
$$

**Squeezed light with a mean field.** Displacing the squeezed vacuum by $\alpha$ moves the ellipse without deforming it. If the narrow axis points along the direction of $\alpha$, the amplitude is quiet and the phase is noisy; if it is perpendicular, the reverse.

![Left: noise of three states in the plane of the two quadratures; dashed circles show the vacuum noise. A squeezed vacuum at the origin, a state with reduced amplitude noise and one with reduced phase noise, all with 6 decibels of squeezing. Right: noise of the measured quadrature relative to the vacuum, against its angle, for 10 decibels of squeezing. With a total efficiency of 0.9 (dashed) the minimum rises to about −7 decibels while the maximum hardly changes.](../../../figures/optics/quantum-optics/squeezed-noise-ellipses.svg)

## Photon statistics

**The squeezed vacuum is not empty.** Its mean photon number is

$$
\bar n = \langle a^\dagger(t)a(t)\rangle = \sinh^2r\,\langle0|aa^\dagger|0\rangle = \sinh^2r .
$$

The energy comes from the pump. "Vacuum" means only that the mean field is zero.

**Only even numbers.** Since $a|0\rangle = 0$, the state $S|0\rangle$ is annihilated by $SaS^\dagger = a\cosh r + a^\dagger\sinh r$, the transformation above with $r \to -r$. With $S|0\rangle = \sum c_n|n\rangle$, the coefficient of $|n\rangle$ gives

$$
\sqrt{n+1}\,c_{n+1}\cosh r + \sqrt n\,c_{n-1}\sinh r = 0 .
$$

For $n = 0$, $c_1 = 0$, and so all odd coefficients vanish. For the even ones, repeated use and normalization give

$$
P(2m) = \frac{(2m)!}{2^{2m}(m!)^2}\,\frac{\tanh^{2m}r}{\cosh r} .
$$

This is the signature of photons born in pairs. Counting photons in this state gives strongly super-Poissonian statistics, $g^{(2)}(0) = 3 + 1/\bar n$: squeezing is a property of the field, not of the number.

**Bright amplitude-squeezed light.** For $\alpha$ real and large, $\hat n \approx \alpha^2 + 2\alpha\,\delta X_1$, where $\delta X_1 = X_1 - \alpha$. So $(\Delta n)^2 \approx 4\alpha^2(\Delta X_1)^2 = \bar n\,e^{-2r}$, below the Poisson value. The exact result has an additional term,

$$
(\Delta n)^2 = \alpha^2e^{-2r} + 2\sinh^2r\cosh^2r ,
$$

which comes from the squeezed noise itself and dominates if $r$ is large and $\alpha$ is not.

## How it is measured: homodyne detection

A quadrature is measured by mixing the light with a strong laser beam of the same frequency, the **local oscillator**, on a beam splitter with equal transmission and reflection. Let the local oscillator be in a coherent state of amplitude $\beta$, large enough to be treated as a number. The outputs are $c = (a+i\beta)/\sqrt2$ and $d = (ia+\beta)/\sqrt2$. The difference of the two photocurrents is proportional to

$$
c^\dagger c - d^\dagger d = i\left(a^\dagger\beta - \beta^*a\right) .
$$

Terms with $a^\dagger a$ and $|\beta|^2$ cancel. Writing $i\beta = |\beta|e^{i\theta}$, this is $|\beta|(a^\dagger e^{i\theta} + ae^{-i\theta}) = 2|\beta|X_\theta$. The difference signal is the quadrature, magnified by the strong beam. Changing the phase of the local oscillator chooses $\theta$. With the signal port blocked, one measures the vacuum, which provides the reference level. For the squeezed vacuum

$$
(\Delta X_\theta)^2 = \tfrac14\left(e^{-2r}\cos^2\theta + e^{2r}\sin^2\theta\right) .
$$

## Losses

An absorber, an imperfect mirror or a detector of efficiency $\eta$ mixes the mode with the vacuum of another: $a \to \sqrt\eta\,a + \sqrt{1-\eta}\,b$. The two noises are independent, so their variances add:

$$
4(\Delta X_\theta)^2 \;\to\; \eta\cdot4(\Delta X_\theta)^2 + (1-\eta) .
$$

However strong the initial squeezing, the noise cannot be lower than the fraction $1-\eta$ of the vacuum. With $\eta = 0.95$ the limit is 13 decibels.

## Worked example: ten decibels

A squeezed vacuum of 10 decibels has $e^{-2r} = 0.10$, so $r = 1.151$.

- Uncertainties: $\Delta X_1 = 0.158$ and $\Delta X_2 = 1.58$, against $0.5$ for the vacuum.
- Photons: $\bar n = \sinh^2r = 2.03$. The probabilities of $0$, $2$, $4$ photons are $0.575$, $0.192$, $0.097$.
- After a total efficiency $\eta = 0.90$: the quiet quadrature has $0.90\times0.10 + 0.10 = 0.19$, or $-7.2$ decibels; the noisy one $0.90\times10 + 0.10 = 9.1$, or $+9.6$ decibels. The loss of a tenth of the light almost doubles the noise power of the quiet quadrature, and hardly affects the other. The state no longer has minimum uncertainty.
- An error of $5^\circ$ in $\theta$, without losses, gives $0.10\cos^25^\circ + 10\sin^25^\circ = 0.175$, or $-7.6$ decibels. The more squeezed the light, the more precise the phase must be.
- A bright state with $\alpha^2 = 10^4$ has $\bar n = 1.00\times10^4$ and $(\Delta n)^2 = 1.01\times10^3$, a tenth of the Poisson variance.

**What it is good for.** In an interferometer with a strong laser, the noise in the difference of the two outputs comes from the vacuum that enters by the unused port. If a squeezed vacuum is sent there with the right phase, the noise power due to photon counting falls by $e^{-2r}$, apart from losses. The same reduction would need $e^{2r}$ times more laser power, ten times in this example. For this reason large gravitational-wave detectors inject squeezed light.

## Checks and limiting cases

- **No squeezing.** For $r = 0$, $S = 1$, $\bar n = 0$ and $P(0) = 1$.
- **Commutator preserved.** $[a(t),a^\dagger(t)] = \cosh^2r - \sinh^2r = 1$.
- **Total loss.** For $\eta \to 0$ the variance is that of the vacuum.
- **Weak squeezing.** For $r \ll 1$, $S|0\rangle \approx |0\rangle - (r/\sqrt2)|2\rangle$: rare single pairs.
- **Dimensions.** $\chi t$ is a pure number, as is $r$.

## Common mistakes and limits

- **Thinking that squeezed light violates the uncertainty principle.** An ideal squeezed state reaches the minimum of the product, and one that has suffered losses lies above it. The noise is moved, not eliminated.
- **Expecting an ordinary detector to show less noise with squeezed vacuum.** It counts photons and sees more fluctuations. The benefit appears only in the chosen quadrature.
- **Confusing low noise with low energy.** The squeezed vacuum has more energy than the vacuum.
- **Forgetting that squeezing is fragile.** Attenuation leaves a coherent state coherent, but carries every squeezed state towards the vacuum.
- **Assuming an ideal pump and a single mode.** Real sources squeeze a band of frequencies, usually in a resonator, and pump depletion and phase fluctuations limit $r$.

## Connections

The page deforms the disc of the [coherent states](coherent-states.md). The pair creation is the quantum version of the process described by the *second-order susceptibility*, run backwards from *second-harmonic generation*. The role of losses is the same as in *photodetection*, and $g^{(2)}$ is the subject of *photon correlations*.
