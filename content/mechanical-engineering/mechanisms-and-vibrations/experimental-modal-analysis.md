---
id: mechanical-engineering/mechanisms-and-vibrations/experimental-modal-analysis
title: "Experimental modal analysis"
summary: "Natural frequencies, damping and mode shapes of a structure from measured frequency responses."
prerequisites: [mechanics/oscillations/normal-modes, signals-and-systems/digital-signal-processing/spectral-leakage-and-windows]
tags: [vibration, modal-analysis, frequency-response, measurement]
aliases: [analisi modale sperimentale, prova modale]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Modal analysis"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Modal_analysis
    license: CC-BY-SA-4.0
    note: "Compared: response as a sum of modes, reciprocity of the transfer function, one excitation point with many responses, parameters found by fitting, use to check computer models."
  - title: "Modal testing"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Modal_testing
    license: CC-BY-SA-4.0
    note: "Compared: frequency response from response and force spectra, curve fitting, hammer as a short broadband pulse of low energy, shaker with sweep or noise that can alter the structure."
---

Tap a wine glass and it rings at a definite pitch, which dies away in a definite time. Tap a car door, a bridge or a turbine blade and the same happens, with several pitches at once. Each belongs to a [normal mode](../../mechanics/oscillations/normal-modes.md): a pattern of motion with its own frequency and its own rate of decay. **Experimental modal analysis** finds these patterns from measurements. We push the structure with a *known* force at one point, measure how other points respond, and divide response by force, frequency by frequency. The peaks of this ratio give the natural frequencies, their width gives the damping, and the way their size and sign change from point to point gives the shape of the motion.

## The frequency response function

Let $F_k(\omega)$ be the spectrum of a force applied at point $k$ (in $\mathrm N$) and $X_j(\omega)$ that of the displacement at point $j$ (in $\mathrm m$), with $\omega$ in $\mathrm{rad/s}$. If the structure is linear and does not change in time, and nothing else excites it, their ratio depends only on the structure:

$$
H_{jk}(\omega) = \frac{X_j(\omega)}{F_k(\omega)} .
$$

This **frequency response function**, here a *receptance* in $\mathrm{m/N}$, is the [transfer function](../../signals-and-systems/linear-systems/transfer-functions.md) on the imaginary axis. Sensors usually measure acceleration. Since two derivatives multiply a spectrum by $-\omega^2$, the measured *accelerance* is $-\omega^2H_{jk}$, and it is divided by $-\omega^2$ to return to displacement.

## Why each mode is a peak

A structure described by $n$ coordinates $\vec q$ obeys $M\ddot{\vec q} + C\dot{\vec q} + K\vec q = \vec F$, with mass, damping and stiffness matrices. Let $\vec\phi_i$ be its undamped mode shapes, scaled so that $\vec\phi_i^{\,\mathsf T}M\vec\phi_i = 1$ (*mass normalised*). They satisfy $\vec\phi_i^{\,\mathsf T}M\vec\phi_l = 0$ and $\vec\phi_i^{\,\mathsf T}K\vec\phi_l = 0$ for $i \ne l$, and $\vec\phi_i^{\,\mathsf T}K\vec\phi_i = \omega_i^2$. Assume that the damping matrix does not couple the modes either, and write $\vec\phi_i^{\,\mathsf T}C\vec\phi_i = 2\zeta_i\omega_i$, which defines the damping ratio $\zeta_i$ of the mode.

Insert $\vec q = \sum_l Q_l\vec\phi_l$ and multiply on the left by $\vec\phi_i^{\,\mathsf T}$. All products of different modes vanish, and each mode is a separate [driven oscillator](../../mechanics/oscillations/driven-oscillator.md):

$$
\ddot Q_i + 2\zeta_i\omega_i\dot Q_i + \omega_i^2Q_i = \vec\phi_i^{\,\mathsf T}\vec F .
$$

With a force at point $k$ only, the right-hand side is $\phi_{ki}F_k$, where $\phi_{ki}$ is the entry of mode $i$ at point $k$. In the frequency domain, with $\mathrm j$ the imaginary unit, $Q_i = \phi_{ki}F_k/(\omega_i^2 - \omega^2 + 2\mathrm j\zeta_i\omega_i\omega)$. The response at $j$ is $X_j = \sum_i\phi_{ji}Q_i$, so

$$
\boxed{H_{jk}(\omega) = \sum_{i=1}^n\frac{\phi_{ji}\,\phi_{ki}}{\omega_i^2 - \omega^2 + 2\mathrm j\,\zeta_i\omega_i\,\omega}} .
$$

The denominators depend only on the mode, and the numerators only on the points. So the frequencies and dampings are the same in every measured curve, while the height and sign of each peak carry the mode shape. The formula is also symmetric, $H_{jk} = H_{kj}$: exchanging the points of force and measurement gives the same curve.

## Reading the modes from the curve

Suppose that the modes are lightly damped and well separated. Near $\omega_i$ one term dominates the sum.

- **Frequency.** The peak of $|H|$ lies at $\omega \approx \omega_i$.
- **Damping.** Near the peak $\omega_i^2 - \omega^2 \approx 2\omega_i(\omega_i - \omega)$, so $|H|$ is proportional to $1/\sqrt{(\omega_i - \omega)^2 + (\zeta_i\omega_i)^2}$. It drops to $1/\sqrt2$ of its maximum ($-3\unit{dB}$) at $\omega = \omega_i \pm \zeta_i\omega_i$. Between these two points $f_1$ and $f_2$,

$$
\zeta_i = \frac{f_2 - f_1}{2f_i} .
$$

- **Shape.** At $\omega = \omega_i$ the dominant term is purely imaginary,

$$
\mathrm{Im}\,H_{jk}(\omega_i) \approx -\frac{\phi_{ji}\,\phi_{ki}}{2\zeta_i\omega_i^2} .
$$

Keep $k$ fixed and move the sensor over the points $j$. The imaginary parts trace out the mode shape with its signs, up to a common factor. If the driving point itself is measured ($j = k$), the same formula gives $\phi_{ki}^2$, hence the scale. One row or one column of the matrix $H$ is therefore enough.

These hand methods show the principle. Software normally fits the full sum to all curves at once, which also separates modes whose peaks overlap.

## Worked example

Three masses of $2.0\unit{kg}$ in a line are joined to each other and to two walls by four equal springs of $2.0\times10^5\unit{N/m}$. All modes have $\zeta = 0.01$. We tap mass 1 and measure all three. The curves below are calculated from the boxed formula and treated as data.

![Left: size of the receptance at mass 1 and mass 2 for a force on mass 1. Dotted lines mark the natural frequencies, in Hz. The curve of mass 2 has no peak at 71.2 Hz. Right: the three mode shapes drawn from the imaginary parts at the peaks; displacements along the line are drawn vertically.](../../../figures/mechanical-engineering/mechanisms-and-vibrations/modal-test-three-masses.svg)

**First peak.** $|H_{11}|$ has its maximum, $1.07\times10^{-4}\unit{m/N}$, at $38.51\unit{Hz}$, and falls to $1/\sqrt2$ of it at $38.11$ and $38.88\unit{Hz}$. So $\zeta = (38.88 - 38.11)/(2\cdot38.51) = 0.010$. The imaginary parts at masses 1, 2 and 3 are $-1.07$, $-1.51$ and $-1.07$ in units of $10^{-4}\unit{m/N}$: the shape is $(1,\ 1.41,\ 1)$.

**Second peak**, at $71.2\unit{Hz}$: $-6.25$, $0.00$ and $+6.25$ in units of $10^{-5}\unit{m/N}$. The shape is $(1, 0, -1)$, the outer masses moving in opposition around a still centre.

**Third peak**, at $93.0\unit{Hz}$: $-1.84$, $+2.59$ and $-1.82$ in units of $10^{-5}\unit{m/N}$, a shape $(1, -1.41, 0.99)$.

**Comparison with theory.** The [eigenvalue problem](../../algebra/linear-algebra/eigenvalues-and-eigenvectors.md) for this chain gives $\omega_i = 2\sqrt{k/m}\,\sin(i\pi/8)$, that is $38.5$, $71.2$ and $93.0\unit{Hz}$, with shapes $(1, \sqrt2, 1)$, $(1, 0, -1)$ and $(1, -\sqrt2, 1)$. The small error in the third shape comes from the tails of the other two modes.

**A hidden mode.** Tap mass 2 instead. It is a *node* of the second mode, $\phi_{22} = 0$, and the peak at $71.2\unit{Hz}$ is absent from every curve.

## From signals to a usable curve

**Excitation.** An instrumented *hammer* gives a short pulse, which contains a broad band of frequencies: quick, but with little energy. A *shaker*, driven with a sweep or noise through a force sensor, gives better control but is attached to the structure and can load it.

**Averaging.** Real records contain noise. Several records are averaged: with $S_{xF}$ the averaged product $X\,F^*$ and $S_{FF}$ the averaged $|F|^2$ (the star is the complex conjugate), the estimate is $H = S_{xF}/S_{FF}$. Noise in $x$ that is unrelated to $F$ averages out. The **coherence**

$$
\gamma^2 = \frac{|S_{xF}|^2}{S_{FF}\,S_{xx}}, \qquad 0 \le \gamma^2 \le 1 ,
$$

shows which fraction of the response power is linearly related to the measured force. Values well below $1$ at a peak are a warning of noise, leakage or nonlinearity. For a single record $\gamma^2 = 1$ always, so it says nothing without averaging.

**Resolution.** A record of length $T_\text{rec}$ gives spectral lines $1/T_\text{rec}$ apart. The first peak above is $0.77\unit{Hz}$ wide. To have five line spacings across it we need $T_\text{rec} = 5/0.77 = 6.5\unit s$. With $1\unit s$ the spacing exceeds the width, and the peak looks lower and broader than it is.

**Windows.** If the ringing has not died away at the end of the record, there is [spectral leakage](../../signals-and-systems/digital-signal-processing/spectral-leakage-and-windows.md). A Hann window would erase the start of a hammer response, where the signal is. An *exponential window* $e^{-t/\tau}$ is used instead. A mode decays as $e^{-\zeta_i\omega_it}$, so the product decays at the rate $\zeta_i\omega_i + 1/\tau$: the window adds an apparent damping $1/(\tau\omega_i)$, to be subtracted. With $\tau = 0.80\unit s$ the first mode would appear to have $\zeta = 0.0152$ instead of $0.0100$.

## Checks, mistakes and limits

- **Dimensions.** A mass-normalised $\phi$ has unit $\mathrm{kg^{-1/2}}$, so $H$ is in $\mathrm{kg^{-1}\,s^2} = \mathrm{m/N}$.
- **Slow limit.** For $\omega \to 0$, $H_{11} = \sum_i\phi_{1i}^2/\omega_i^2 = 3.75\times10^{-6}\unit{m/N}$. This equals $3/(4k)$, the static flexibility of mass 1 between springs $k$ and, on the other side, $k/3$.
- **"Every peak is a mode."** A peak in the *response* alone can come from the excitation, such as a motor. Dividing by the measured force guards against this.
- **Trusting one driving point.** It may be near a node. Compare at least two.
- **Too few sensors.** Two different modes can look the same at the points measured.

The method assumes linearity. Doubling the force should leave $H$ unchanged; if it does not, joints, gaps or large displacements are at work. The results are used to correct computer models, to check that a machine does not run at a natural frequency, and to tune a [tuned mass damper](tuned-mass-damper.md).
