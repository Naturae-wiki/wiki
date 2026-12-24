---
id: electromagnetism/circuits/phasors
title: Phasors
summary: Representing sinusoidal signals by complex numbers to turn differential equations into algebra.
prerequisites:
- electromagnetism/circuits/alternating-current
tags: [electromagnetism, circuits, phasors, complex-numbers, alternating-current, steady-state]
aliases: [fasori, metodo dei fasori, metodo simbolico]
references:
  - title: "Phasor"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Phasor"
    license: "CC-BY-SA-4.0"
    note: "Definition by amplitude and phase, sums at one frequency, derivative as multiplication by a constant, one-frequency and steady-state limits, product of sinusoids as nonlinear."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Adding two sinusoids of the same frequency gives a third, but finding its amplitude and phase takes a page of trigonometry. Solving a circuit with a coil and a capacitor driven by a sinusoid means solving a differential equation. Both tasks become short once we notice what is common to all the signals in the circuit: the frequency. Every voltage and current oscillates at the rate $\omega$ of the source. They differ only in how large they are and in where they are in the cycle.

Two numbers, an amplitude and a phase, can be packed into a single complex number: its modulus and its argument. That number is the **phasor** of the signal. Picture it as an arrow in the plane. Let the arrow turn at the angular speed $\omega$, and its projection on a fixed axis reproduces the signal. Since all the arrows of a circuit turn together, the pattern they form is rigid. We can stop the clock and work with the arrows at rest.

## From signal to complex number

Euler's formula, $e^{i\alpha} = \cos\alpha + i\sin\alpha$, lets us write a sinusoidal voltage of amplitude $V_0$ (in volts) and phase $\varphi$ as

$$
V(t) = V_0\cos(\omega t + \varphi) = \mathrm{Re}\left[V_0e^{i\varphi}\,e^{i\omega t}\right]
$$

The **phasor** of $V(t)$ is the constant complex number

$$
\tilde V = V_0\,e^{i\varphi},\qquad V(t) = \mathrm{Re}\left[\tilde V e^{i\omega t}\right]
$$

It has the same unit as the signal. The factor $e^{i\omega t}$, common to all the signals, is left out and put back at the end.

To go back, take the modulus and argument: if $\tilde V = a + ib$ then $V_0 = \sqrt{a^2 + b^2}$, and $\varphi$ is the angle with $\cos\varphi = a/V_0$ and $\sin\varphi = b/V_0$. Taking the real part gives

$$
V(t) = a\cos\omega t - b\sin\omega t
$$

A cosine has a real phasor. A sine, $\sin\omega t = \cos(\omega t - \pi/2)$, has the phasor $-i$.

**Conventions.** Engineers write $j$ for the imaginary unit, because $i$ is taken by the current. Some books use the RMS value as the modulus instead of the amplitude; here it is always the amplitude. Finally, circuit theory uses $e^{+i\omega t}$, while the pages on waves and optics use $e^{-i\omega t}$. Changing from one to the other means taking the complex conjugate of every phasor.

## Three rules

**1. One signal, one phasor.** Suppose two phasors $\tilde V_1$ and $\tilde V_2$ give the same signal, and let $\tilde V_1 - \tilde V_2 = a + ib$. Then $a\cos\omega t - b\sin\omega t = 0$ at all times. At $t = 0$ this gives $a = 0$, and at $\omega t = \pi/2$ it gives $b = 0$. So the phasors are equal. This is what allows us to pass from an equation between signals to one between phasors, without the symbol $\mathrm{Re}$.

**2. Sums and real multiples.** The real part of a sum is the sum of the real parts. For signals of the *same frequency* and real constants $c_1$, $c_2$, the signal $c_1V_1 + c_2V_2$ has the phasor $c_1\tilde V_1 + c_2\tilde V_2$. In the plane, phasors add like vectors.

**3. Derivatives and integrals.** Differentiate $V(t) = \mathrm{Re}[\tilde Ve^{i\omega t}]$. The derivative can go inside the real part, because $t$ is real:

$$
\frac{\dd V}{\dd t} = \mathrm{Re}\left[i\omega\tilde V\,e^{i\omega t}\right]
$$

So differentiating a signal multiplies its phasor by $i\omega$. Since $i = e^{i\pi/2}$, this multiplies the amplitude by $\omega$ and moves the phase forward by a quarter of a turn. The sinusoidal integral, with no added constant, divides the phasor by $i\omega$.

Rule 3 is the heart of the method. A linear differential equation with constant coefficients, driven by a sinusoid, turns into an algebraic equation.

![Left: phasors of the voltage across a resistor (3 V, dotted) and a coil (4 V, dashed) carrying the same current, and their sum of 5 V (solid). The real axis is drawn upwards, and all the arrows turn together at the rate of the source. Right: the height of each tip gives the voltage at that moment, marked by a dot; over a full turn the three heights trace three sinusoids](../../../figures/electromagnetism/circuits/rotating-phasors.svg)

## A driven circuit without calculus

A source $V(t) = V_0\cos\omega t$ drives a resistor $R$ (in ohms) and a coil $L$ (in henries) in series. [Kirchhoff's voltage law](kirchhoffs-laws.md) gives

$$
L\,\frac{\dd I}{\dd t} + RI = V(t)
$$

Look for the steady state, in which $I$ is a sinusoid at frequency $\omega$ with phasor $\tilde I$. By the three rules the equation becomes

$$
(i\omega L + R)\,\tilde I = \tilde V\quad\Rightarrow\quad \tilde I = \frac{V_0}{R + i\omega L}
$$

The denominator has modulus $\sqrt{R^2 + \omega^2L^2}$ and argument $\delta$ with $\tan\delta = \omega L/R$. Dividing, the moduli divide and the arguments subtract:

$$
I(t) = \frac{V_0}{\sqrt{R^2 + \omega^2L^2}}\,\cos(\omega t - \delta)
$$

**Check by substitution.** Write $V_0 = |R + i\omega L|\,I_0$. The left side of the circuit equation is $I_0[R\cos(\omega t - \delta) - \omega L\sin(\omega t - \delta)]$. With $R = |R + i\omega L|\cos\delta$ and $\omega L = |R + i\omega L|\sin\delta$, it becomes $V_0[\cos\delta\cos(\omega t - \delta) - \sin\delta\sin(\omega t - \delta)] = V_0\cos\omega t$, as required.

The complete solution also contains the transient $Ae^{-Rt/L}$, a solution of the equation without the source. Phasors say nothing about it. They give the part that remains after a few time constants, whatever the initial current.

A capacitor adds the voltage $Q/C$. Since $I = \dd Q/\dd t$, $\tilde Q = \tilde I/i\omega$, and for the series [RLC circuit](rlc-circuits.md)

$$
\left(R + i\omega L + \frac{1}{i\omega C}\right)\tilde I = \tilde V
$$

## Worked examples

**Adding two voltages.** Add $V_1 = 10\cos\omega t$ and $V_2 = 8\cos(\omega t + 60^\circ)$, in volts. The phasors are $10$ and $8(\cos60^\circ + i\sin60^\circ) = 4 + 6.93i$, with sum $14 + 6.93i$. The amplitude is $\sqrt{14^2 + 6.93^2} = 15.6$ and the phase $\arctan(6.93/14) = 26.3^\circ$:

$$
V_1 + V_2 = 15.6\cos(\omega t + 26.3^\circ)\unit V
$$

**A coil with resistance on the mains.** Take $V_0 = 325\unit V$, $f = 50\unit{Hz}$, $R = 20\unit\Omega$, $L = 0.10\unit H$. Then $\omega L = 31.4\unit\Omega$ and

$$
\tilde I = \frac{325\unit V}{(20 + 31.4i)\unit\Omega} = 8.73\unit A\;e^{-i\,57.5^\circ}
$$

The current has a peak of $8.73\unit A$ and lags the voltage by $57.5^\circ$, that is by $57.5/360\times20\unit{ms} = 3.2\unit{ms}$. The peak voltages are $175\unit V$ on the resistance and $274\unit V$ on the inductance. They add up to $449\unit V$, but as phasors at right angles they give $\sqrt{175^2 + 274^2} = 325\unit V$. The transient dies with time constant $L/R = 5\unit{ms}$.

**An RLC circuit.** With $R = 20\unit\Omega$, $L = 10\unit{mH}$, $C = 1.0\unit{\mu F}$ and a source of amplitude $10\unit V$ at $\omega = 8000\unit{s^{-1}}$, the bracket is $20 + 80i - 125i = 20 - 45i$ ohm, of modulus $49.2\unit\Omega$ and argument $-66^\circ$. So $I_0 = 0.203\unit A$, and the current *leads* the voltage by $66^\circ$. The capacitor has a peak voltage of $0.203\times125 = 25\unit V$, more than the source. This is no contradiction: the coil, with $16\unit V$, is in opposite phase.

**Three phases.** Three voltages of equal amplitude shifted by $120^\circ$ have phasors at the corners of an equilateral triangle centred on the origin. Their sum is zero at every moment. The difference of two of them has $\sqrt3$ times the amplitude: this is why a network with $230\unit V$ between each line and neutral has $400\unit V$ (nominal) between two lines.

## Products need care

Taking the real part does not commute with multiplication: in general $\mathrm{Re}(z_1)\,\mathrm{Re}(z_2) \neq \mathrm{Re}(z_1z_2)$. So power is *not* the real part of $\tilde V\tilde I$. Its average over a period can still be found from the phasors. With $V = V_0\cos(\omega t + \varphi_V)$ and $I = I_0\cos(\omega t + \varphi_I)$,

$$
VI = \tfrac12V_0I_0\left[\cos(\varphi_V - \varphi_I) + \cos(2\omega t + \varphi_V + \varphi_I)\right]
$$

The second term averages to zero. The first is a real part, with $\tilde I^*$ the complex conjugate of $\tilde I$:

$$
\langle P\rangle = \tfrac12V_0I_0\cos(\varphi_V - \varphi_I) = \tfrac12\mathrm{Re}\left[\tilde V\tilde I^*\right]
$$

For the coil above it gives $\tfrac12\times325\times8.73\times\cos57.5^\circ = 762\unit W$, equal to $\tfrac12RI_0^2$, the heat in the resistance.

## Checks

- **Dimensions.** $i\omega L\tilde I$ is in $\mathrm{s^{-1}\,\Omega\,s\,A = V}$.
- **Slow limit.** For $\omega\to0$, $\tilde I\to V_0/R$, the steady current of a battery.
- **Fast limit.** For $\omega L\gg R$, $\tilde I\approx V_0/i\omega L$: small, and a quarter of a period late.
- **Two derivatives.** They multiply by $(i\omega)^2 = -\omega^2$, as differentiating a cosine twice does.

## Common mistakes and limits

- **Mixing frequencies.** Phasors of signals with different $\omega$ turn at different rates and can't be added. For a source with several frequencies, solve for each separately and add the *signals* in time.
- **Using them in nonlinear circuits.** A *diode* driven by a sinusoid produces other frequencies. The method needs linear components with constant values.
- **Forgetting the quadrant.** $\arctan(b/a)$ alone can't tell $a + ib$ from $-a - ib$. Look at the signs of both parts.
- **Expecting the switching-on transient.** It is not in the phasor.
- **Reading the phasor as the voltage itself.** The measured voltage is real. The imaginary part is a bookkeeping device that records the phase.

## Connections

The page turns the sinusoids of [alternating current](alternating-current.md) into complex numbers. The ratio $\tilde V/\tilde I$ is the *impedance*, with which a circuit of coils and capacitors is solved like one of resistors. The same complex solution describes the [driven oscillator](../../mechanics/oscillations/driven-oscillator.md). When the source is not sinusoidal, the [Fourier transform](../../analysis/fourier-analysis-and-transforms/fourier-transform.md) splits it into sinusoids and the method applies to each of them.
