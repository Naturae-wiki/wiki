---
id: electrical-engineering/analog-electronics/phase-locked-loops
title: "Phase-locked loops"
summary: "A feedback loop that makes an oscillator follow the phase of a reference: its linear model, loop filter, lock and use in frequency synthesis."
prerequisites: [electrical-engineering/analog-electronics/electronic-oscillators, control-engineering/classical-control/feedback-control-systems]
tags: [phase-locked-loop, feedback, frequency-synthesis, oscillators]
aliases: [anello ad aggancio di fase, circuito PLL]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Phase-locked loop"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Phase-locked_loop
    license: CC-BY-SA-4.0
    note: "Checked in words: loop blocks and gain units, damping near 0.707, pendulum form of the phase equation, synthesis with a feedback divider, hold-in and pull-in ranges."
---

Two people walk side by side. One keeps a steady pace; the other watches and lengthens or shortens the pace a little whenever they fall out of step. After a while they walk in step, and as long as the watching continues they stay so. A **phase-locked loop** (PLL) does this with electrical oscillations. It contains an oscillator whose frequency can be adjusted by a voltage. A detector compares its phase with that of a reference, and the difference is used to correct the frequency. In lock the two phases keep a constant difference, so the two frequencies are equal on average, not just close. If a counter is placed between the oscillator and the detector, the output can be a multiple of the reference frequency, as stable in the long term as the reference itself.

## The blocks and the linear model

The loop has four blocks, shown in the figure. Phases $\theta$ are in radians.

- The **phase detector** gives an average voltage proportional to the phase difference, $v_d = K_d(\theta_r - \theta_f)$, where $\theta_r$ is the phase of the reference, $\theta_f$ that of the signal fed back, and $K_d$ is in $\mathrm{V/rad}$.
- The **loop filter** $F(s)$ smooths this voltage and shapes the dynamics. Its output is the control voltage $v_c$.
- The **voltage-controlled oscillator** (VCO) is an [oscillator](electronic-oscillators.md) whose angular frequency is $\omega_o = \omega_\text{free} + K_ov_c$, with $K_o$ in $\mathrm{rad/(s\,V)}$.
- The **divider** counts $N$ output cycles for each cycle that it delivers, so $\theta_f = \theta_o/N$. Without a divider, $N = 1$.

![Phase model of the loop. The signals entering and leaving the detector and the oscillator are phases, not voltages. The oscillator acts as an integrator, because phase is the integral of frequency.](../../../figures/electrical-engineering/analog-electronics/pll-phase-model.svg)

The key step is that the detector senses phase while $v_c$ sets frequency. Phase is the integral of angular frequency, so for deviations from a steady state $\dot\theta_o = K_ov_c$. With the Laplace variable $s = \sigma + \mathrm{j}\omega$, where $\mathrm{j}$ is the imaginary unit, this becomes $\Theta_o(s) = K_oV_c(s)/s$. The oscillator is an integrator inside the loop. The [loop gain](../../control-engineering/classical-control/feedback-control-systems.md) is therefore

$$
L(s) = \frac{K_dK_o}{N}\,\frac{F(s)}{s} .
$$

Define $H = \Theta_f/\Theta_r$. From $\Theta_f = L(\Theta_r - \Theta_f)$ it follows that

$$
H(s) = \frac{L}{1+L}, \qquad \frac{\Theta_r - \Theta_f}{\Theta_r} = \frac{1}{1+L} = 1 - H .
$$

## Choosing the loop filter

**No filter.** With $F = 1$ and $K = K_dK_o/N$, the closed loop is $H = K/(s + K)$, a first-order system. Suppose the reference frequency shifts by $\Delta\omega$. To follow, the oscillator needs a constant control voltage, and only a constant phase error can supply it. The final error is $\Delta\omega/K$: the frequency is exact but the phase is not.

**Proportional-integral filter.** An integrator can hold a voltage with zero input, so it removes this error. An op-amp with input resistor $R_1$ and with $R_2$ and $C$ in series as feedback gives, apart from a sign that is corrected by exchanging the detector inputs,

$$
F(s) = \frac{1 + s\tau_2}{s\tau_1}, \qquad \tau_1 = R_1C, \quad \tau_2 = R_2C .
$$

Insert it into $L$ and define $\omega_n^2 = K_dK_o/(N\tau_1)$:

$$
L(s) = \frac{\omega_n^2(1 + s\tau_2)}{s^2}
\quad\Rightarrow\quad
H(s) = \frac{\omega_n^2 + \omega_n^2\tau_2\,s}{s^2 + \omega_n^2\tau_2\,s + \omega_n^2} .
$$

Compare the denominator with the standard [second-order form](../../control-engineering/classical-control/transient-response.md) $s^2 + 2\zeta\omega_ns + \omega_n^2$. The coefficient of $s$ gives $2\zeta\omega_n = \omega_n^2\tau_2$, so

$$
\omega_n = \sqrt{\frac{K_dK_o}{N\tau_1}}, \qquad \zeta = \frac{\omega_n\tau_2}{2}, \qquad
H(s) = \frac{2\zeta\omega_ns + \omega_n^2}{s^2 + 2\zeta\omega_ns + \omega_n^2} .
$$

Here $\omega_n$ is the natural angular frequency in $\mathrm{rad/s}$ and $\zeta$ the dimensionless damping ratio. The resistor $R_2$ is essential: with $\tau_2 = 0$ the damping is zero and the loop oscillates about lock. Values of $\zeta$ near $0.7$ are a common compromise.

For the error, $1 - H = s^2/(s^2 + 2\zeta\omega_ns + \omega_n^2)$. A step $\Delta\omega$ in the reference frequency is a ramp of phase, with transform $\Delta\omega/s^2$. The error transform is $\Delta\omega/(s^2 + 2\zeta\omega_ns + \omega_n^2)$, and for $\zeta < 1$ this is the damped sine

$$
\theta_e(t) = \frac{\Delta\omega}{\omega_d}\,e^{-\zeta\omega_nt}\sin\omega_dt, \qquad \omega_d = \omega_n\sqrt{1 - \zeta^2} ,
$$

which tends to zero as announced.

## Bandwidth: whom to trust

The function $H$ passes slow changes and blocks fast ones, while $1 - H$ does the opposite. Phase noise of the reference reaches the output multiplied by $NH$. Phase noise that the VCO adds of its own reaches it multiplied by $1 - H$. So the output copies the reference for slow fluctuations and the free oscillator for fast ones, with a crossover near $\omega_n$, as the left panel below shows. A wide loop suits a clean reference and a noisy VCO. A narrow loop suits a noisy reference.

Within the band the noise of the reference is multiplied by $N$, that is by $20\log_{10}N$ decibels. This is not a defect of the circuit: the same time error is a larger phase angle at a higher frequency.

![Left: gain from the reference phase to the divided output phase (solid) and from the phase noise of the oscillator to the output (dashed), for a natural frequency of 10 kHz and damping ratio 0.707. Right: output frequency of the loop in the example after the divider changes from 100 to 101, for the design damping (solid) and for a smaller one (dashed).](../../../figures/electrical-engineering/analog-electronics/pll-closed-loop-responses.svg)

## Worked example: a synthesiser

A synthesiser must produce $100\unit{MHz}$ in steps of $1\unit{MHz}$. Choose a reference $f_r = 1\unit{MHz}$ and a programmable divider with $N = 100$, because in lock

$$
\frac{f_o}{N} = f_r \quad\Rightarrow\quad f_o = Nf_r .
$$

The detector gives $K_d = 3.3/(4\pi) = 0.263\unit{V/rad}$ and the VCO changes by $10\unit{MHz}$ per volt, so $K_o = 2\pi\times10^7 = 6.28\times10^7\unit{rad/(s\,V)}$. Aim for a natural frequency of $10\unit{kHz}$, that is $\omega_n = 6.28\times10^4\unit{rad/s}$, and $\zeta = 0.707$:

$$
\tau_1 = \frac{K_dK_o}{N\omega_n^2} = \frac{0.263\cdot6.28\times10^7}{100\cdot(6.28\times10^4)^2} = 41.8\unit{\mu s}, \qquad
\tau_2 = \frac{2\zeta}{\omega_n} = 22.5\unit{\mu s} .
$$

With $C = 10\unit{nF}$ these require $R_1 = 4.18\unit{k\Omega}$ and $R_2 = 2.25\unit{k\Omega}$.

Now change $N$ to 101. The divided frequency drops at once to $100/101 = 0.9901\unit{MHz}$, an error of $9.90\unit{kHz}$ at the detector. The new divider changes the loop slightly: $\omega_n/2\pi = 9.95\unit{kHz}$ and $\zeta = 0.704$. The phase error rises to a maximum of $0.455\unit{rad}$, about $26^\circ$, after $18\unit{\mu s}$ and then disappears. The output overshoots by $0.21\unit{MHz}$ and stays within $1\unit{kHz}$ of $101\unit{MHz}$ after $148\unit{\mu s}$. The control voltage has risen by $0.10\unit{V}$.

In-band reference noise is raised by $20\log_{10}100 = 40\unit{dB}$.

## Checks, lock range and mistakes

- **Dimensions.** $K_dK_o$ is $\mathrm{(V/rad)\cdot(rad/(s\,V)) = s^{-1}}$. Divided by $\tau_1$ it is $\mathrm{s^{-2}}$, as $\omega_n^2$ must be.
- **Limit.** For $s \to 0$, $H \to 1$: slow changes of the reference are followed exactly.
- **The linear model describes a loop that is already in lock.** A multiplying detector gives $K_d\sin\theta_e$, not $K_d\theta_e$. Without a filter the error then obeys $\dot\theta_e = \Delta\omega - K\sin\theta_e$, where $\Delta\omega$ is the reference angular frequency minus that of the divided free oscillator. A constant solution exists only if $|\Delta\omega| \le K$. Beyond that the error grows without end and the loop slips cycles.
- **One "lock range" is not enough.** The range over which a locked loop can be held by slow changes and the range over which it acquires lock by itself are different in general, and the second is not larger than the first.
- **The detector acts once per reference cycle.** The continuous model holds when the bandwidth is far below $f_r$; one tenth is a usual upper guide. Here the $-3\unit{dB}$ bandwidth is $2.06\,\omega_n$, or $20.6\unit{kHz}$, about $f_r/49$. A faster loop also lets more of the reference ripple reach the VCO, which appears as unwanted spectral lines.
- **Finer steps cost speed.** With this divider the step equals $f_r$, so a small step forces a low $f_r$, a narrow loop and a large $N$. Fractional dividers, which alternate between two values of $N$, relax this limit.

The design is a case of [proportional-integral control](../../control-engineering/classical-control/pid-control.md), and its stability can be read from the [phase margin](../../control-engineering/classical-control/gain-and-phase-margins.md), here $65.5^\circ$. The same loop, with the output taken at $v_c$, recovers the message from a frequency-modulated signal, because $v_c$ follows the frequency. PLLs also produce the clocks of [microcontrollers](../integrated-and-embedded-electronics/microcontrollers.md).
