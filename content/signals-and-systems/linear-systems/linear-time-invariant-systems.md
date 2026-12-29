---
id: signals-and-systems/linear-systems/linear-time-invariant-systems
title: "Linear time-invariant systems"
summary: "Why linearity and time invariance make the impulse response a complete description, and how to read causality and stability from it."
prerequisites: [signals-and-systems/linear-systems/continuous-and-discrete-signals, analysis/fourier-analysis-and-transforms/convolution]
tags: [lti-systems, impulse-response, convolution, causality, bibo-stability]
aliases: [sistemi lineari tempo-invarianti, sistemi lineari e stazionari, risposta impulsiva]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Linear time-invariant system"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Linear_time-invariant_system
    license: CC-BY-SA-4.0
    note: "Checked: definitions of linearity, time invariance and causality, output as convolution of input and impulse response, BIBO stability equivalent to a finite L1 norm of the impulse response."
---

Clap once in an empty hall and listen to the sound die away. If the hall treats a quiet clap like a loud one, only quieter, and a clap now like a clap a minute later, then that one recording contains everything needed to predict how a whole concert would sound at your seat, for a source at the place of the clap. A concert is a long run of small claps of different strengths, and each one leaves its own scaled and delayed copy of the same echo. The ear receives their sum. The two assumptions are called **linearity** and **time invariance**, and the recorded echo is the **impulse response**.

## The two properties

A **system** is a rule that turns an input signal $x$ into an output signal $y$. Write $x \to y$. Suppose $x_1 \to y_1$ and $x_2 \to y_2$.

- The system is **linear** if, for all inputs and all constants $a$ and $b$,

$$
a\,x_1 + b\,x_2 \;\to\; a\,y_1 + b\,y_2 .
$$

- It is **time-invariant** if a delayed input gives the same output with the same delay: $x(t-T) \to y(t-T)$ for every $T$. In [discrete time](continuous-and-discrete-signals.md), $x[n-k] \to y[n-k]$ for every integer $k$.

The two are independent, as the following rules show.

| Rule | Linear | Time-invariant |
|---|---|---|
| $y(t) = x(t)^2$ | no | yes |
| $y(t) = t\,x(t)$ | yes | no |
| $y(t) = x(t) + 1$ | no | yes |
| $y(t) = 3\,x(t-2)$ | yes | yes |

The third rule often surprises: its graph is a straight line, but a zero input must give a zero output in a linear system (take $a = b = 0$), and here it gives $1$. A system with both properties is a **linear time-invariant** (LTI) system.

## From one response to all of them

Take the discrete case, where each step is elementary. Let $h[n]$ be the output when the input is the unit impulse $\delta[n]$.

1. By time invariance, $\delta[n-k] \to h[n-k]$.
2. By linearity, multiplying by the number $x[k]$ gives $x[k]\,\delta[n-k] \to x[k]\,h[n-k]$.
3. Any input is a sum of such impulses, $x[n] = \sum_k x[k]\,\delta[n-k]$. By linearity again, the output is the sum of the outputs:

$$
y[n] = \sum_{k=-\infty}^{\infty} x[k]\,h[n-k] .
$$

This is the [convolution](../../analysis/fourier-analysis-and-transforms/convolution.md) of $x$ and $h$, written $y = x * h$. No other information about the inside of the system was used, so two LTI systems with the same $h$ are indistinguishable from outside. When the sum has infinitely many terms, step 3 also assumes that the system respects limits, which is a mild continuity condition satisfied by the systems met in practice.

In continuous time the input is an integral of impulses, $x(t) = \int x(\tau)\,\delta(t-\tau)\,\dd\tau$, and the same argument gives

$$
y(t) = \int_{-\infty}^{\infty} x(\tau)\,h(t-\tau)\,\dd\tau = \int_{-\infty}^{\infty} h(\tau)\,x(t-\tau)\,\dd\tau ,
$$

where $h(t)$ is the response to $\delta(t)$. The second form comes from the substitution $\tau \to t - \tau$. It reads: the output now is a weighted sum of input values, and $h(\tau)$ is the weight given to the input of $\tau$ seconds ago.

**Dimensions.** If $x$ and $y$ are both voltages, $h(t)$ is in $\mathrm{s^{-1}}$, so that $h\,\dd\tau$ is a pure number. In discrete time $h[n]$ is itself a pure number.

![Top: input samples 1, 2 and 1.5 enter a system whose impulse response is one half to the power n. Each sample starts its own scaled and delayed copy, and the circles are their sum. Bottom: a 5 V pulse lasting 2 ms and the output of an RC low-pass filter with a time constant of 1 ms, which reaches 4.32 V and then decays.](../../../figures/signals-and-systems/linear-systems/lti-superposition-of-impulse-responses.svg)

The top panel shows the sum for $h[n] = 0.5^n u[n]$ and an input with $x[0] = 1$, $x[1] = 2$, $x[2] = 1.5$ and zeros elsewhere. At $n = 2$ three copies overlap: $y[2] = 1 \times 0.25 + 2 \times 0.5 + 1.5 \times 1 = 2.75$.

## Worked example: a pulse through an RC filter

A resistor $R = 1\unit{k\Omega}$ feeds a capacitor $C = 1\unit{\mu F}$; the input $x$ is the source voltage and the output $y$ the capacitor voltage, with nothing else connected to the output. The current $C\dot y$ through the resistor equals $(x-y)/R$, so

$$
\tau_0\,\dot y + y = x, \qquad \tau_0 = RC = 1\unit{ms} .
$$

If the capacitor is uncharged before the input arrives, the system is LTI. To find $h$, start from a unit step input: the solution with $y(0) = 0$ is $1 - e^{-t/\tau_0}$ for $t \ge 0$. The impulse is the derivative of the step, and for an LTI system the derivative of the input produces the derivative of the output (it is a limit of differences of shifted copies). Therefore

$$
h(t) = \frac{1}{\tau_0}\,e^{-t/\tau_0}\,u(t) .
$$

Now apply a pulse of $V = 5\unit{V}$ lasting from $0$ to $T = 2\unit{ms}$. For $0 \le t \le T$ the input is on from $0$ to $t$:

$$
y(t) = \int_0^t V\,\frac{1}{\tau_0}\,e^{-(t-\tau)/\tau_0}\,\dd\tau = V\left(1 - e^{-t/\tau_0}\right) .
$$

At $t = 2\unit{ms}$ this is $5(1-e^{-2}) = 4.32\unit{V}$. For $t > T$ the integral stops at $T$:

$$
y(t) = V\left(e^{-(t-T)/\tau_0} - e^{-t/\tau_0}\right) .
$$

At $t = 4\unit{ms}$, $y = 5(e^{-2} - e^{-4}) = 0.585\unit{V}$.

**Check.** The two expressions agree at $t = T$, as they must, because a capacitor voltage does not jump here. The second also follows without any integral: the pulse is a step at $0$ minus a step at $T$, so its response is one step response minus a delayed one. For $T \gg \tau_0$ the output reaches $V$, the value of a steady input, consistent with $\int h\,\dd t = 1$.

## Reading causality and stability

**Causality.** A system is causal if its output at any time depends only on present and past inputs. In $y(t) = \int h(\tau)\,x(t-\tau)\,\dd\tau$, negative values of $\tau$ bring in future inputs $x(t+|\tau|)$. An LTI system is therefore causal exactly when

$$
h(t) = 0 \text{ for } t < 0, \qquad \text{or } h[n] = 0 \text{ for } n < 0 .
$$

A physical device working in real time is causal. A program that processes a stored recording need not be: a centred moving average, with $h[-1] = h[0] = h[1] = 1/3$, uses the next sample.

**Stability.** A system is stable in the bounded-input, bounded-output (BIBO) sense if every bounded input gives a bounded output. For an LTI system this holds exactly when $h$ is absolutely summable:

$$
S = \sum_{n=-\infty}^{\infty} |h[n]| < \infty, \qquad \text{or } \int_{-\infty}^{\infty} |h(t)|\,\dd t < \infty .
$$

*Sufficient.* If $|x[n]| \le B$ for all $n$, then $|y[n]| \le \sum_k |h[k]|\,|x[n-k]| \le BS$.

*Necessary.* Suppose $h$ is real and $S$ is infinite. Choose the input $x[n] = +1$ where $h[-n] \ge 0$ and $-1$ where $h[-n] < 0$. It is bounded by $1$, yet $y[0] = \sum_k h[k]\,x[-k] = \sum_k |h[k]| = S$ is infinite.

For $h[n] = a^n u[n]$ the sum is $1/(1-|a|)$ if $|a| < 1$ and diverges otherwise. The RC filter has $\int |h|\,\dd t = 1$, so its output never exceeds the largest input magnitude. A pure integrator has $h(t) = u(t)$, whose integral diverges: it is not BIBO stable, and a constant input makes its output grow without limit. In continuous time $h$ may also contain impulses, as for a delay, $h(t) = \delta(t-T)$. Each contributes the magnitude of its area to the integral, so a delay is stable.

## Common mistakes and limits

- **Forgetting the initial state.** The equation $\tau_0\dot y + y = x$ describes a linear input-output rule only from zero initial charge. Otherwise the output contains an extra decaying term that does not scale with the input.
- **Thinking that $h \to 0$ guarantees stability.** The sequence $h[n] = 1/n$ for $n \ge 1$ tends to zero, but its sum diverges.
- **Applying the model outside its range.** Real amplifiers saturate and components drift with temperature. LTI behaviour is an approximation, good for a limited range of amplitudes and over a limited time.
- **Mixing up $h(t)$ and the step response.** The first is the derivative of the second.

The LTI property has another consequence. Put $x(t) = e^{\mathrm{j}\omega t}$, with $\mathrm{j}$ the imaginary unit, in the second form of the convolution, for a stable system:

$$
y(t) = \int_{-\infty}^{\infty} h(\tau)\,e^{\mathrm{j}\omega(t-\tau)}\,\dd\tau = H(\omega)\,e^{\mathrm{j}\omega t}, \qquad H(\omega) = \int_{-\infty}^{\infty} h(\tau)\,e^{-\mathrm{j}\omega\tau}\,\dd\tau .
$$

A sinusoid keeps its frequency and changes only in amplitude and phase. $H(\omega)$ is the [Fourier transform](../../analysis/fourier-analysis-and-transforms/fourier-transform.md) of $h$. Extending it to complex frequencies gives the [transfer function](transfer-functions.md), whose [poles](poles-and-zeros.md) offer a quicker test of stability. Discrete systems with a finite $h$ are the [FIR filters](../digital-signal-processing/fir-filters.md) of digital signal processing.
