---
id: signals-and-systems/linear-systems/continuous-and-discrete-signals
title: "Continuous and discrete signals"
summary: "Signals as functions of time or sequences of numbers: steps, impulses, exponentials and sinusoids, energy and power, periodicity."
prerequisites: [analysis/distributions-and-function-spaces/dirac-delta]
tags: [signals, sequences, unit-impulse, signal-energy, periodicity]
aliases: [segnali a tempo continuo e a tempo discreto, segnali di energia e di potenza, segnali elementari]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Energy (signal processing)"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Energy_(signal_processing)
    license: CC-BY-SA-4.0
    note: "Checked: continuous-time signal energy as the area under the squared magnitude, its unit volt squared second for a voltage, and division by the load impedance to get joules."
---

The voltage from a microphone has a value at every instant. The file recorded from it is a list of numbers, one for each tick of a clock. Both are **signals**: quantities that carry information by varying. The first is a function of a real variable, the time; the second is a sequence, indexed by an integer. Much of signal theory exists in two parallel versions, one with integrals and one with sums. This page sets up the vocabulary of both, and points out where the parallel breaks: at the impulse, and at the meaning of "periodic".

## Two kinds of signal

A **continuous-time signal** $x(t)$ assigns a value to every real time $t$, in seconds. "Continuous" describes the time axis, not the graph: a signal that jumps is still a continuous-time signal. A **discrete-time signal** $x[n]$ assigns a value to every integer $n$. The index $n$ has no unit, and $x[n]$ is not zero between two integers; it is simply not defined there.

Many discrete signals come from **sampling** a continuous one every $T_s$ seconds:

$$
x[n] = x(nT_s), \qquad f_s = \frac{1}{T_s},
$$

where $f_s$ is the sampling frequency in $\mathrm{Hz}$. Others are discrete from the start, such as a daily count. Sampling makes time discrete; rounding the values to a finite set of levels is a separate step, treated under [quantisation noise](../digital-signal-processing/quantisation-noise.md).

![Top: a voltage pulse that starts at 5 V and decays with a time constant of 2 ms, with its samples every 0.5 ms drawn as dots on stems. Middle and bottom: two sampled cosines, with the continuous curves dashed. The middle sequence repeats every 8 samples. The bottom one does not repeat, although the dashed curve through it does.](../../../figures/signals-and-systems/linear-systems/continuous-and-discrete-signals-examples.svg)

## The elementary signals

**Step.** The unit step switches something on: $u(t) = 0$ for $t < 0$ and $u(t) = 1$ for $t > 0$. Its value at $t = 0$ is a convention and rarely matters in an integral. The discrete step has no such doubt: $u[n] = 0$ for $n < 0$ and $u[n] = 1$ for $n \ge 0$.

**Impulse.** The discrete unit impulse is an ordinary sequence: $\delta[n] = 1$ at $n = 0$ and $0$ elsewhere. The continuous impulse $\delta(t)$ is the [Dirac delta](../../analysis/distributions-and-function-spaces/dirac-delta.md), which is not a function with a value at $t = 0$. It is defined by what it does inside an integral, and since $\int\delta(t)\,\dd t = 1$, it has the unit $\mathrm{s^{-1}}$. Step and impulse are linked by

$$
\delta[n] = u[n] - u[n-1], \qquad \delta(t) = \frac{\dd u}{\dd t},
$$

with the derivative taken in the sense of distributions.

Impulses are the building blocks of all other signals. Take a sequence and look at the product $x[k]\,\delta[n-k]$: it equals $x[k]$ when $n = k$ and zero otherwise. Adding these products over all $k$ puts each sample back in its place. The continuous version is the sifting property of the delta:

$$
x[n] = \sum_{k=-\infty}^{\infty} x[k]\,\delta[n-k], \qquad
x(t) = \int_{-\infty}^{\infty} x(\tau)\,\delta(t-\tau)\,\dd\tau .
$$

**Exponentials.** The real exponential $e^{-t/\tau}u(t)$, with time constant $\tau > 0$ in seconds, describes a discharging capacitor. Its samples form a geometric sequence, $a^n u[n]$ with $a = e^{-T_s/\tau}$. The complex exponential $e^{\mathrm{j}\omega t}$, where $\mathrm{j}$ is the imaginary unit and $\omega$ the angular frequency in $\mathrm{rad/s}$, contains both sinusoids: $e^{\mathrm{j}\omega t} = \cos\omega t + \mathrm{j}\sin\omega t$. Sampling it gives $e^{\mathrm{j}\Omega n}$ with $\Omega = \omega T_s$, an angle in radians per sample.

## Periodicity

A continuous signal is periodic if some $T > 0$ satisfies $x(t+T) = x(t)$ for all $t$. Every sinusoid with $\omega \neq 0$ qualifies, with smallest period $T = 2\pi/|\omega|$. A sequence is periodic if $x[n+N] = x[n]$ for all $n$, where $N$ must be a positive **integer**. That condition changes the result. For $e^{\mathrm{j}\Omega n}$ we need

$$
e^{\mathrm{j}\Omega(n+N)} = e^{\mathrm{j}\Omega n}
\;\Longleftrightarrow\; e^{\mathrm{j}\Omega N} = 1
\;\Longleftrightarrow\; \Omega N = 2\pi m
\;\Longleftrightarrow\; \frac{\Omega}{2\pi} = \frac{m}{N},
$$

with $m$ an integer. So a discrete sinusoid is periodic only when $\Omega/2\pi$ is a **rational** number. For $\cos(2\pi n/8)$ the ratio is $1/8$ and the period is $8$. For $\cos(n)$ the ratio is $1/2\pi$, which is irrational, so the sequence never repeats exactly. It does come close: $\cos(44) = 0.99984$, because $44$ is almost $7 \times 2\pi$.

A second difference follows from $e^{\mathrm{j}2\pi n} = 1$ for integer $n$: the frequencies $\Omega$ and $\Omega + 2\pi$ give the *same* sequence. Discrete frequencies are distinct only within an interval of length $2\pi$. This is the root of [aliasing](../digital-signal-processing/aliasing-and-reconstruction.md).

## Energy and power

The **energy** of a signal is the total of its squared magnitude, and its **average power** is the mean of the same quantity over a long time:

$$
E_x = \int_{-\infty}^{\infty} |x(t)|^2\,\dd t, \qquad
P_x = \lim_{T\to\infty} \frac{1}{2T}\int_{-T}^{T} |x(t)|^2\,\dd t ,
$$

$$
E_x = \sum_{n=-\infty}^{\infty} |x[n]|^2, \qquad
P_x = \lim_{N\to\infty} \frac{1}{2N+1}\sum_{n=-N}^{N} |x[n]|^2 .
$$

If $x$ is a voltage in $\mathrm{V}$, the continuous $E_x$ is in $\mathrm{V^2\,s}$, not in joules. Dividing by the resistance $R$ that the voltage is applied to gives the physical energy, since $\mathrm{V^2\,s/\Omega} = \mathrm{W\,s} = \mathrm{J}$.

A signal with finite, non-zero $E_x$ is an **energy signal**; dividing a finite number by a growing $T$ shows that its average power is zero. A signal with finite, non-zero $P_x$ is a **power signal**, and its energy is infinite. A single pulse belongs to the first class. A non-zero periodic signal with finite energy per period belongs to the second. Some signals belong to neither: the ramp $t\,u(t)$ has infinite energy and infinite power.

**A pulse.** Let $v(t) = A e^{-t/\tau}u(t)$ with $A = 5\unit{V}$ and $\tau = 2\unit{ms}$. Then

$$
E_v = A^2\int_0^\infty e^{-2t/\tau}\,\dd t = \frac{A^2\tau}{2} = \frac{25 \times 0.002}{2} = 0.025\unit{V^2\,s} .
$$

Across $R = 1\unit{k\Omega}$ the pulse delivers $0.025/1000 = 25\unit{\mu J}$. Now sample it every $T_s = 0.5\unit{ms}$, taking $v[0] = A$. The ratio of successive samples is $a = e^{-0.25} = 0.779$, and the geometric series gives

$$
E_{v[n]} = A^2\sum_{n=0}^{\infty} a^{2n} = \frac{A^2}{1-a^2} = \frac{25}{1-e^{-0.5}} = 63.5\unit{V^2} .
$$

The two energies do not even have the same unit. Multiplying the sum by $T_s$ turns it into an approximation of the integral: $63.5 \times 0.0005 = 0.0318\unit{V^2\,s}$, which is $27\%$ too large, because each sample is the highest value in the interval that follows it. With $T_s = 0.05\unit{ms}$ the result is $0.0256\unit{V^2\,s}$, and the excess falls to $2.5\%$.

**A sinusoid.** For $x(t) = A\cos(\omega t + \varphi)$ with $\omega \neq 0$, use $\cos^2\theta = \tfrac12(1+\cos 2\theta)$. The oscillating term averages to zero, so $P_x = A^2/2$. A sinusoidal supply of $230\unit{V}$ rms has peak value $A = \sqrt2 \times 230 = 325\unit{V}$ and $P_x = 230^2 = 52\,900\unit{V^2}$: the average power of a signal is the square of its rms value. Across $1\unit{k\Omega}$ this is $52.9\unit{W}$.

**Check.** For a constant signal, $\omega = 0$ and $x = A\cos\varphi$. The average is then $A^2\cos^2\varphi$, not $A^2/2$. The formula fails there because $\cos(2\varphi)$ no longer oscillates, which is why the condition $\omega \ne 0$ was stated.

## Common mistakes

- **Treating $\delta(t)$ as a tall version of $\delta[n]$.** The sequence $\delta[n]$ has the value $1$ and can be squared. The delta $\delta(t)$ has area $1$, and its square is not defined, so it has no signal energy.
- **Giving $\Omega$ in hertz.** It is an angle per sample. The frequency in hertz is $f = \Omega f_s/2\pi$, and it cannot be known without $f_s$.
- **Assuming that a sampled periodic signal is periodic.** It is when $T_s/T$ is rational; otherwise it need not be, as $\cos(n)$ shows.
- **Reading $E_x$ as joules.** A resistance, or another physical constant, is needed first.

The decomposition into impulses is what makes [linear time-invariant systems](linear-time-invariant-systems.md) so simple to describe: the response to one impulse gives the response to every sum of impulses. The decomposition into complex exponentials leads instead to the [Fourier transform](../../analysis/fourier-analysis-and-transforms/fourier-transform.md), and [Parseval's theorem](../../analysis/fourier-analysis-and-transforms/parseval-and-plancherel-theorems.md) shows that energy can be computed equally well from the spectrum. How often a signal must be sampled for nothing to be lost is answered by the [sampling theorem](../../analysis/fourier-analysis-and-transforms/sampling-theorem.md).
