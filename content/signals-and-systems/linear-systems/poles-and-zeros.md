---
id: signals-and-systems/linear-systems/poles-and-zeros
title: "Poles and zeros"
summary: "How the roots of the denominator and numerator of a transfer function set modes, stability, transients and frequency response."
prerequisites: [signals-and-systems/linear-systems/transfer-functions]
tags: [linear-systems, poles, zeros, stability, transient-response]
aliases: [poli e zeri, diagramma poli-zeri, poli e zeri della funzione di trasferimento]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Pole–zero plot"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Pole%E2%80%93zero_plot
    license: CC-BY-SA-4.0
    note: "Checked: zeros and poles as roots of numerator and denominator, the X and O plotting symbols, and BIBO stability when the region of convergence includes the imaginary axis."
---

Strike a bell and it rings in its own way, whatever you struck it with. The pitch and the rate at which the sound dies away belong to the bell. A linear system behaves alike: it has a few natural motions, and any disturbance excites a mixture of them. The **poles** of the transfer function are the list of these natural motions. The **zeros** belong to the way the input and output are attached to the system: they set how much of each motion appears at the output, and which signals are blocked. A handful of points in the complex plane therefore tells us whether the system is stable, how fast it settles, whether it oscillates and which frequencies it favours.

## Definition

Let the [transfer function](transfer-functions.md) be a ratio of two polynomials with real coefficients and no common root. Factor both:

$$
H(s) = K\,\frac{(s - z_1)(s - z_2)\cdots(s - z_m)}{(s - p_1)(s - p_2)\cdots(s - p_n)} .
$$

- The **zeros** $z_i$ are the roots of the numerator, where $H = 0$.
- The **poles** $p_i$ are the roots of the denominator, where $|H|$ grows without bound.
- $K$ is a real constant.

Here $s = \sigma + \mathrm{j}\omega$, with $\mathrm{j}$ the imaginary unit. Poles and zeros have the unit of $s$, which is $\mathrm{s^{-1}}$; the imaginary part is usually quoted in $\mathrm{rad/s}$. Because the coefficients are real, complex poles and zeros come in conjugate pairs. On a **pole-zero map** poles are drawn as crosses and zeros as circles. The map fixes $H$ except for the constant $K$. We assume $m \le n$, as for the usual models of physical systems.

## Poles: modes and stability

Apply an input with transform $X(s)$ to the system at rest. If the poles are distinct, and different from those of $X$, the partial fractions of $Y = HX$ contain one term for each pole of $H$:

$$
Y(s) = \sum_{i=1}^{n}\frac{r_i}{s - p_i} + (\text{terms from the poles of } X) .
$$

Transforming back, each term gives an exponential $r_i\,e^{p_it}$, called a **mode**. The input changes the constants $r_i$ but not the exponents. With $p = \sigma + \mathrm{j}\omega_\text d$,

$$
e^{pt} = e^{\sigma t}\left(\cos\omega_\text dt + \mathrm{j}\sin\omega_\text dt\right),
$$

and a conjugate pair combines into a real term $A\,e^{\sigma t}\cos(\omega_\text dt + \theta)$. The position of a pole can now be read directly:

- **Real part**: the rate of decay. If $\sigma < 0$, the envelope has time constant $1/|\sigma|$. Poles further to the left die away faster.
- **Imaginary part**: the angular frequency of the oscillation. A real pole gives no oscillation.
- **Repeated pole**: a pole of multiplicity $k$ also gives terms $t\,e^{pt}, \dots, t^{k-1}e^{pt}$.

An exponential with $\sigma < 0$ beats any power of $t$. With $m \le n$, this gives the stability rule: every bounded input produces a bounded output if and only if **all poles have a negative real part**. A pole with $\sigma > 0$ gives a growing mode. A simple pole on the imaginary axis is a borderline case: its mode neither grows nor decays, but a bounded input at that same frequency makes the output grow. An integrator, $H = 1/s$, turns a constant input into a ramp.

## Zeros: blocked signals and changed weights

Zeros do not appear in the exponents. They act in two ways.

**They block a signal.** Let the input be $e^{zt}$, whose transform is $1/(s - z)$. If $H(z) = 0$, the factor $s - z$ in the numerator cancels this pole, and the output contains no term $e^{zt}$. Only the modes of the system remain. A pair of zeros at $\pm\mathrm{j}\omega_0$ therefore removes a sinusoid of frequency $\omega_0$ from the steady state, which is how a notch filter works.

**They change the weights of the modes.** The constant $r_i$ contains the factor $(p_i - z_1)\cdots(p_i - z_m)$. A zero close to a pole makes this product small, and that mode is hardly visible at the output.

The effect on a transient has a simple form. Take a system $H_0(s)$ without zeros and add a real zero at $z$ without changing the gain at $s = 0$:

$$
H(s) = \left(1 - \frac{s}{z}\right)H_0(s) \quad\Rightarrow\quad y(t) = y_0(t) - \frac1z\,\dot y_0(t) .
$$

Multiplication by $s$ is a derivative, for an output that starts from zero. A zero in the left half-plane ($z < 0$) adds some of the derivative and makes the response faster. A zero in the right half-plane subtracts it, so the output can first move the wrong way. The effect is strong when $|z|$ is small and disappears as $|z| \to \infty$.

## Frequency response from the map

In the steady state, the gain and phase for a sinusoid of angular frequency $\omega$ are those of $H(\mathrm{j}\omega)$. Each factor $\mathrm{j}\omega - p_i$ is the arrow from the pole to the point $\mathrm{j}\omega$ on the imaginary axis. Hence

$$
|H(\mathrm{j}\omega)| = |K|\,\frac{\text{product of distances from the zeros}}{\text{product of distances from the poles}},
$$

and, for $K > 0$, the phase is the sum of the angles of the arrows from the zeros minus the sum of those from the poles. As $\omega$ increases, the point climbs the axis. When it passes near a pole, one distance in the denominator becomes small and the gain tends to peak: this is [resonance](../../mechanics/oscillations/resonance.md). When it passes near a zero, the gain dips.

## Worked example

Consider

$$
H(s) = \frac{2(s + 5)}{s^2 + 2s + 10} .
$$

The zero is at $s = -5$. The poles solve $s^2 + 2s + 10 = 0$, so $p = -1 \pm \sqrt{1 - 10} = -1 \pm 3\mathrm{j}$. Both have a negative real part and the system is stable. Its modes oscillate at $3\unit{rad/s}$, with period $2\pi/3 = 2.09\unit{s}$, inside an envelope with time constant $1\unit{s}$.

**Gain at $\omega = 3\unit{rad/s}$.** The distances to the point $3\mathrm{j}$ are $\sqrt{5^2 + 3^2} = 5.83$ from the zero, $1$ from the upper pole and $\sqrt{1^2 + 6^2} = 6.08$ from the lower one:

$$
|H(3\mathrm{j})| = 2\cdot\frac{5.83}{1\cdot6.08} = 1.92, \qquad
\varphi = 31.0^\circ - (0^\circ + 80.5^\circ) = -49.6^\circ .
$$

At $\omega = 0$ the gain is $2\cdot5/(\sqrt{10}\cdot\sqrt{10}) = 1$. The nearby pole almost doubles the response.

**Unit step.** Without the zero, $H_0 = 10/(s^2 + 2s + 10)$, and

$$
\frac{H_0(s)}{s} = \frac1s - \frac{s + 2}{(s + 1)^2 + 9} \quad\Rightarrow\quad y_0(t) = 1 - e^{-t}\left(\cos3t + \tfrac13\sin3t\right) .
$$

Its derivative is $\dot y_0 = \tfrac{10}{3}e^{-t}\sin3t$. With the zero at $z = -5$ we add $\tfrac15\dot y_0 = \tfrac23e^{-t}\sin3t$; with a zero at $z = +5$ we subtract it:

$$
y_{-5}(t) = 1 - e^{-t}\left(\cos3t - \tfrac13\sin3t\right), \qquad
y_{+5}(t) = 1 - e^{-t}\left(\cos3t + \sin3t\right) .
$$

![Left: pole-zero map of $H(s) = 2(s+5)/(s^2+2s+10)$, with the distances from the two poles (crosses) and the zero (circle) to the point $3\mathrm{j}$. Right: unit step responses of three systems with these same poles and the same final value 1. Only the zero differs: at $-5$ (dashed), absent (solid), at $+5$ (dash-dotted).](../../../figures/signals-and-systems/linear-systems/pole-zero-map-and-step-responses.svg)

| Zero | highest value | reached at | lowest value |
|---|---|---|---|
| $-5\unit{s^{-1}}$ | $1.43$ | $0.83\unit{s}$ | $0$ |
| none | $1.35$ | $1.05\unit{s}$ | $0$ |
| $+5\unit{s^{-1}}$ | $1.40$ | $1.20\unit{s}$ | $-0.15$ |

The three curves share the same envelope time constant and the same oscillation, because they share the poles. The zero changes the overshoot and the timing. With the zero at $+5$ the output first goes negative, reaching $-0.15$ at $0.15\unit{s}$, although the system is stable.

## Checks, mistakes and limits

- **Dimensions.** The exponent $p_it$ is an inverse time multiplied by a time, so it is a pure number.
- **High frequency.** Far from the origin all distances approach $\omega$. The example has one more pole than zeros, so its gain falls as $2/\omega$; without the zero it falls as $10/\omega^2$.
- **"A zero in the right half-plane makes the system unstable."** It does not: stability depends on the poles. It does limit how fast a feedback loop around the system can be made.
- **Cancelling an unstable pole with a zero.** On paper $(s - 1)/(s - 1)$ disappears. In a real cascade the two numbers never match exactly, and even with a perfect match the growing mode still exists inside the system. The transfer function no longer shows it, but a small disturbance or a nonzero initial state can start it.
- **Judging speed from the poles alone.** The pole nearest the imaginary axis usually dominates the late response, but a zero close to it can make its weight negligible.
- **Limits.** A pure delay has the transfer function $e^{-sT}$, which is not a ratio of polynomials and has no finite poles or zeros. Nonlinear systems have poles only through a linear approximation.

## Where it leads

[Bode plots](bode-plots.md) turn each pole and zero into a change of slope in the gain curve. The [transient response](../../control-engineering/classical-control/transient-response.md) page links pole position to overshoot and settling time. The [Routh-Hurwitz criterion](../../control-engineering/classical-control/routh-hurwitz-criterion.md) tests stability without computing the roots, and the [root locus](../../control-engineering/classical-control/root-locus.md) follows the poles as a feedback gain changes. For discrete-time systems the [z-transform](../digital-signal-processing/z-transform.md) gives the same picture with the unit circle in place of the imaginary axis.
