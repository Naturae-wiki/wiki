---
id: electrical-engineering/power-electronics/inverters-and-pulse-width-modulation
title: "Inverters and pulse-width modulation"
summary: "Turning direct into alternating voltage with a switching bridge, sinusoidal pulse-width modulation, and the harmonics it leaves."
prerequisites: [analysis/fourier-analysis-and-transforms/fourier-series, electrical-engineering/power-electronics/power-semiconductor-switches]
tags: [inverter, pulse-width-modulation, power-electronics, harmonics]
aliases: [inverter, modulazione di larghezza di impulso, modulazione a larghezza d'impulso]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Power inverter"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Power_inverter
    license: CC-BY-SA-4.0
    note: "Checked: bridge switching, antiparallel diodes, odd harmonics and 48.3% THD of a square wave, easier filtering at high frequency. Sine-triangle PWM, modulation index and dead time not covered."
---

A solar panel or a battery supplies a constant voltage, while the mains and most large motors work with alternating voltage. An **inverter** converts the first into the second. It could do so with a linear amplifier, but the transistors would then carry current and voltage together and waste much of the power. An efficient inverter uses transistors only as switches, fully on or fully off.

A switch can connect the load to the supply in one direction, or in the other, but it cannot produce the values in between. The way out is to alternate quickly and to control the *proportion* of time spent in each state. If the switching is much faster than the load can follow, the load responds to the local mean. Let that mean rise and fall slowly along a sine curve, and the load sees a sinusoidal voltage plus a rapid agitation that a small filter can remove. This method is **sinusoidal pulse-width modulation** (PWM).

## The bridge

The single-phase full bridge has two *legs*, each with two switches in series across the direct supply $V_\text{dc}$. The load is connected between their midpoints A and B, and its voltage is $v = v_A - v_B$.

- S1 and S4 closed: $v = +V_\text{dc}$.
- S2 and S3 closed: $v = -V_\text{dc}$.
- S1 and S3 closed, or S2 and S4 closed: $v = 0$.

The two switches of one leg must not conduct together, because they would short-circuit the supply. Transistors need time to turn off, so a short **dead time** is left between opening one and closing the other. The current of an inductive load cannot stop during this interval. The diodes in parallel with the switches give it a path. They also conduct whenever the current and the voltage have opposite signs, and energy then returns from the load to the supply. The devices are described in [power semiconductor switches](power-semiconductor-switches.md).

## The square wave and its harmonics

The simplest control applies $+V_\text{dc}$ for half of the output period and $-V_\text{dc}$ for the other half. The [Fourier series](../../analysis/fourier-analysis-and-transforms/fourier-series.md) of this square wave is

$$
v(t) = \frac{4V_\text{dc}}{\pi}\left(\sin\omega t + \frac13\sin 3\omega t + \frac15\sin5\omega t + \dots\right),
$$

where $\omega = 2\pi f_1$ is the angular frequency in $\mathrm{rad/s}$ and $f_1$ the output frequency in $\mathrm{Hz}$. This has two defects. The amplitude of the fundamental is fixed by the supply. The harmonics start at $3f_1$, so close to $f_1$ that a filter able to remove them would be large.

A common measure of the distortion is the **total harmonic distortion**, the rms value of all harmonics divided by the rms value $V_1$ of the fundamental. The square wave has a total rms value $V_\text{dc}$, and mean squares of different harmonics add, so

$$
\mathrm{THD} = \frac{\sqrt{V_\text{rms}^2 - V_1^2}}{V_1} = \sqrt{\frac{\pi^2}{8} - 1} = 0.483 .
$$

## Sinusoidal pulse-width modulation

Compare a sinusoidal reference $u(t) = m\sin\omega t$ with a triangular carrier that moves between $-1$ and $+1$ at a much higher frequency $f_c$. While the reference is above the carrier, close S1 and S4. Otherwise close S2 and S3. The number $m$ is the **modulation index**, with $0 \le m \le 1$, and the ratio $N = f_c/f_1$ is the number of carrier periods in one output period.

![Top: full bridge with four switches, their diodes, and the load between A and B. Second: sinusoidal reference of amplitude 0.8 and triangular carrier with 15 periods per cycle. Third: the resulting bridge voltage, with its fundamental dashed. Bottom: harmonic amplitudes of a square wave (circles) and of the PWM voltage (squares; components below 0.02 omitted). PWM moves the harmonics to groups around orders 15 and 30.](../../../figures/electrical-engineering/power-electronics/sinusoidal-pwm-inverter.svg)

During one short carrier period $u$ is nearly constant. The carrier ramps are straight, so it spends equal times at all levels between $-1$ and $+1$. The fraction of time it lies below $u$ is the length from $-1$ to $u$ divided by the total length 2:

$$
d = \frac{1+u}{2} .
$$

The voltage is $+V_\text{dc}$ for the fraction $d$ and $-V_\text{dc}$ for the rest. Its mean over the carrier period is

$$
\bar v = dV_\text{dc} - (1-d)V_\text{dc} = (2d-1)V_\text{dc} = m V_\text{dc}\sin\omega t .
$$

The local mean copies the reference. The fundamental has the peak value $mV_\text{dc}$, so $m$ sets the amplitude and the reference sets the frequency, both without changing the supply.

### What happens to the harmonics

This two-level voltage always has magnitude $V_\text{dc}$, so its rms value is $V_\text{dc}$ for every $m$. The rms value of all the unwanted components together is therefore

$$
V_h = \sqrt{V_\text{dc}^2 - \frac{m^2V_\text{dc}^2}{2}} = V_\text{dc}\sqrt{1 - \frac{m^2}{2}} .
$$

At $m = 0.8$ this gives $\mathrm{THD} = \sqrt{2/m^2 - 1} = 1.46$, about three times the value of the square wave. PWM does not remove the distortion. It *moves* it to frequencies around $f_c$, $2f_c$ and so on, where filtering is easy. In the figure the component at order 15 is even slightly larger than the fundamental ($0.818$ against $0.8$), but apart from the fundamental there is nothing appreciable at low orders.

A better pattern, **unipolar** PWM, controls leg A with $u$ and leg B with $-u$, using the same carrier. The voltage then alternates between $0$ and $+V_\text{dc}$ in one half cycle and between $0$ and $-V_\text{dc}$ in the other. The components around $f_c$ cancel between the legs, and the first group appears around $2f_c$. At $m = 0.8$ the distortion falls to $0.77$.

## Worked example: 230 V, 50 Hz from 400 V

Take $V_\text{dc} = 400\unit{V}$, $f_1 = 50\unit{Hz}$, $f_c = 20\unit{kHz}$ and two-level PWM.

- **Modulation index:** the peak of $230\unit{V}$ rms is $325\unit{V}$, so $m = 325/400 = 0.813$. There are $N = 400$ carrier periods in each cycle.
- **Unwanted voltage:** $V_h = 400\sqrt{1 - 0.813^2/2} = 327\unit{V}$ rms, larger than the wanted $230\unit{V}$. A numerical Fourier analysis shows that the component at $20\unit{kHz}$ has a peak of $322\unit{V}$.
- **Filter:** put $L = 1\unit{mH}$ in series and $C = 10\unit{\mu F}$ across the load. The resonance is at $f_0 = 1/(2\pi\sqrt{LC}) = 1.59\unit{kHz}$, far above $50\unit{Hz}$ and far below $20\unit{kHz}$.
- **Result without load:** the filter multiplies a component of frequency $f$ by $1/|1 - (f/f_0)^2|$. At $20\unit{kHz}$ this is $1/157$, which leaves a peak of $2.1\unit{V}$, or 0.63% of the fundamental. At $50\unit{Hz}$ the factor is $1.001$.

The same filter would be useless for a square wave: at the third harmonic, $150\unit{Hz}$, its factor is $1.009$.

**Checks.** For $m = 0$ the duty fraction is $1/2$ and the mean voltage is zero, yet $V_h = V_\text{dc}$: the load still receives a full square wave at $f_c$. The peak of the fundamental cannot exceed $V_\text{dc}$ for $m \le 1$, below the square wave's $1.27\,V_\text{dc}$.

## Common mistakes and limits

- **Asking for more than the supply can give.** For $m > 1$ the reference passes the carrier peaks and pulses disappear. The fundamental grows less than in proportion to $m$, and low harmonics return. This is **overmodulation**.
- **Thinking that a filter is always a separate box.** In a motor drive the winding inductance smooths the current, although the voltage at the terminals remains a train of pulses.
- **Raising $f_c$ without counting the cost.** Filters shrink, but switching losses grow roughly in proportion to $f_c$.
- **Ignoring dead time.** With a dead time $t_d$ per transition, two-level PWM has a mean voltage error of magnitude about $2V_\text{dc}t_df_c$ that opposes the load current. In the example $1\unit{\mu s}$ gives $16\unit{V}$. The error changes sign with the current, so it adds low harmonics.
- **Using a carrier only a few times faster than the reference.** The groups of harmonics are wide, and their lower edges approach the fundamental.

A three-phase inverter uses three legs with references shifted by $120^\circ$. It feeds [three-phase circuits](../circuit-analysis/three-phase-circuits.md) and, by varying frequency and amplitude together, controls the speed of [induction motors](../electrical-machines/induction-motors.md) and [brushless motors](../electrical-machines/brushless-and-stepper-motors.md). Each leg on its own is a [buck converter](buck-converter.md) with two active switches whose duty cycle varies in time. Multiplying a slow signal by a fast one to shift its spectrum is also the idea of [amplitude modulation](../../signals-and-systems/communications/amplitude-modulation.md). The fast edges radiate, a problem of [electromagnetic compatibility](../integrated-and-embedded-electronics/electromagnetic-compatibility.md).
