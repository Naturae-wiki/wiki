---
id: experimental-methods/instrumentation/lock-in-amplifier
title: "Lock-in amplifier"
summary: "An instrument that extracts a signal at a known frequency from noise by phase-sensitive detection."
prerequisites: [experimental-methods/instrumentation/noise-in-measurements]
tags: [instrumentation, lock-in-amplifier, phase-sensitive-detection, modulation, noise, demodulation]
aliases: [amplificatore lock-in, rivelazione sensibile alla fase, rivelazione sincrona]
references:
  - title: Lock-in amplifier
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Lock-in_amplifier
    license: CC-BY-SA-4.0
    note: Checked the principle (multiplication, low-pass filter, two phases), the history (Cosens 1934, Michels and Curtis 1941, Dicke and his company), and the examples of use.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A faint lamp must be measured in a bright room. The detector sees the lamp, the daylight, the flicker of the ceiling lights and its own noise, all added together. Now put in front of the lamp a rotating wheel with slots, so that its light is switched on and off a thousand times a second. The lamp's signal is no longer one constant among others: it is the only thing in the room that blinks in time with the wheel. An instrument that also watches the wheel can pick out what blinks with it and ignore the rest.

That instrument is the **lock-in amplifier**. It needs two inputs: the noisy signal, and a **reference** that tells it the frequency and phase to look for. It multiplies the one by the other and averages. Anything not in step with the reference is as often multiplied by a positive as by a negative number, and averages to zero.

There are two gains. The signal is moved away from low frequencies, where [flicker noise and drift](noise-in-measurements.md) are worst. And the averaging makes a filter around the chosen frequency far narrower than one could easily build as a tuned circuit, and which follows the reference if its frequency wanders.

## Phase-sensitive detection

Let the input contain a signal of amplitude $A$ (in volts) at the reference frequency $f_r$, with $\omega_r = 2\pi f_r$ and phase $\theta$ relative to the reference:

$$
V_\text{in}(t) = A\cos(\omega_rt+\theta) .
$$

**Multiply** by $2\cos\omega_rt$. The identity $2\cos a\cos b = \cos(a-b)+\cos(a+b)$ gives

$$
2\cos(\omega_rt)\,V_\text{in} = A\cos\theta+A\cos(2\omega_rt+\theta) .
$$

The product is a constant plus an oscillation at $2f_r$. A **low-pass filter** removes the oscillation and leaves

$$
X = A\cos\theta .
$$

Hence the name *phase-sensitive detection*: the output depends on the phase. It is largest for $\theta = 0$, and it vanishes for $\theta = 90^\circ$, however strong the signal.

**Two phases.** Multiply the same input also by the reference shifted by a quarter of a period, $-2\sin\omega_rt$. Since $-2\sin a\cos b = \sin(b-a)-\sin(a+b)$, the product is $A\sin\theta-A\sin(2\omega_rt+\theta)$, and after the filter

$$
Y = A\sin\theta .
$$

The two outputs, *in phase* and *in quadrature*, are the components of a plane vector. From them we get amplitude and phase without adjusting anything:

$$
R = \sqrt{X^2+Y^2} = A, \qquad \theta = \operatorname{atan2}(Y, X) ,
$$

where $\operatorname{atan2}$ is the arctangent that chooses the quadrant from the signs of $X$ and $Y$. Commercial instruments often display r.m.s. values, $A/\sqrt2$, instead of the amplitude $A$.

![Top: a dual-phase lock-in. The input is multiplied by the reference and by its copy shifted by 90°, and each product is filtered. Bottom left: the product over two periods of the reference. Its mean is A for a signal in phase (solid) and zero for a signal 90° out of phase (dashed). Bottom right: simulated output for a signal of 100 nV switched on at 5 s, in noise of 10 nV per root hertz, with a two-pole filter of time constant 1 s. The band shows the calculated r.m.s. noise, 5 nV on either side.](../../../figures/experimental-methods/instrumentation/lock-in-principle.svg)

## What happens to other frequencies

Let a disturbance $C\cos(2\pi ft)$ be present. The same identity turns it into two terms of amplitude $C$, at the frequencies $|f-f_r|$ and $f+f_r$. Only what lies within the pass band of the low-pass filter survives. So the instrument responds to input frequencies in a narrow window on both sides of $f_r$, and the shape of the window is that of the low-pass filter, $|H(f-f_r)|$.

The filter is usually a chain of $n$ equal RC stages, or their digital equivalent, separated so that they do not load each other. With the **time constant** $\tau$ (in seconds) of each stage,

$$
|H(\delta)| = \frac1{\left[1+(2\pi\delta\tau)^2\right]^{n/2}}, \qquad \delta = f-f_r .
$$

A window one hertz wide around $100\unit{kHz}$ is easily made. A tuned circuit would need a quality factor of $100\,000$.

## The noise that remains

Let the input noise have the spectral density $S(f)$, in $\mathrm{V^2/Hz}$, over positive frequencies. The multiplication brings to a small frequency $\delta$ the noise from both $f_r+\delta$ and $f_r-\delta$, each with its amplitude unchanged. These two contributions are independent, so their densities add. If $S$ is nearly constant across the window, the noise after the multiplier has the density $2S(f_r)$, and the output has the variance

$$
\sigma_X^2 = 2S(f_r)\,B, \qquad B = \int_0^\infty|H(\delta)|^2\,\dd\delta .
$$

$B$ is the noise bandwidth of the low-pass filter. For one stage we know that $B = \frac\pi2\cdot\frac1{2\pi\tau} = 1/(4\tau)$. For two stages, with $u = 2\pi\delta\tau$,

$$
B = \frac1{2\pi\tau}\int_0^\infty\frac{\dd u}{(1+u^2)^2} = \frac1{2\pi\tau}\cdot\frac\pi4 = \frac1{8\tau} .
$$

(Put $u = \tan\alpha$: the integrand becomes $\cos^2\alpha\,\dd\alpha$, from $0$ to $\pi/2$.) The signal-to-noise ratio, in amplitude and at the best phase, is therefore

$$
\frac A{\sigma_X} = \frac A{\sqrt{2S(f_r)B}} \propto\sqrt\tau .
$$

With a sinusoidal reference, what counts is the density near $f_r$. That is the reason for choosing $f_r$ well above the corner frequency of the flicker noise, and away from the harmonics of the mains.

**The price.** The output follows changes of the signal only as fast as the filter allows. After a step, one stage needs $4.6\,\tau$ to come within $1\%$ of the final value, two stages $6.6\,\tau$ and four stages $10\,\tau$. More stages reject nearby frequencies better, but respond more slowly for the same $\tau$.

## Worked example: 100 nV under a millivolt of hum

A signal of amplitude $A = 100\unit{nV}$ is modulated at $f_r = 1037\unit{Hz}$. The amplifier has white noise of $10\unit{nV/\sqrt{Hz}}$, a corner frequency of $10\unit{Hz}$ and a bandwidth of $100\unit{kHz}$. The mains adds $1.0\unit{mV}$ at $50\unit{Hz}$, ten thousand times the signal.

**Before the lock-in.** The noise alone is $10\unit{nV/\sqrt{Hz}}\times\sqrt{10^5\unit{Hz}} = 3.2\unit{\mu V}$ r.m.s. On an oscilloscope the signal is invisible.

**Noise after it.** At $f_r$ flicker noise adds only $1\%$ to the density. With two stages and $\tau = 1.0\unit s$, $B = 0.125\unit{Hz}$ and

$$
\sigma_X = \sqrt{2\times100\unit{nV^2/Hz}\times0.125\unit{Hz}} = 5.0\unit{nV} .
$$

The ratio is 20, as the figure shows.

**The hum.** It appears at $1037-50 = 987\unit{Hz}$ and at $1087\unit{Hz}$. One RC stage would reduce the first to $1\unit{mV}/(2\pi\times987) = 161\unit{nV}$, still larger than the signal. The second stage divides again by $6200$ and leaves $0.03\unit{nV}$. The ripple of the signal itself at $2f_r = 2074\unit{Hz}$ is smaller still.

**Better precision.** To reach $\sigma_X = 0.5\unit{nV}$, ten times less, we need a time constant one hundred times longer, $100\unit s$, and about eleven minutes of settling before the first reading.

**A phase error.** If only $X$ is read, and $\theta$ is $10^\circ$ instead of zero, the reading is $1.5\%$ low. At $60^\circ$ it is half the true value.

## Modulating the quantity itself

Often there is no lamp to chop, but some parameter $x$ of the experiment can be varied slightly: a voltage, a magnetic field, the frequency of a laser. Let the response be $F(x)$, and set $x = x_0+a\cos\omega_rt$ with small $a$. By Taylor's formula and $\cos^2 = \frac12(1+\cos2\omega_rt)$,

$$
F(x) \approx F(x_0)+\frac{a^2}4F''(x_0)+aF'(x_0)\cos\omega_rt+\frac{a^2}4F''(x_0)\cos2\omega_rt .
$$

A lock-in at $f_r$ measures $aF'(x_0)$: the *derivative* of the response. Set to $2f_r$, it measures the second derivative. A broad, flat background, with small derivatives, disappears, and a narrow line stands out. The derivative is also zero at the peak of a line and changes sign across it, which makes it a good error signal for holding a laser on the line. The amplitude $a$ is a compromise. A larger one gives more signal, but if $a$ is comparable with the width of the line, the next terms of the expansion distort it.

## Checks and limiting cases

- **Dimensions.** $S B$ is $\mathrm{(V^2/Hz)\,Hz = V^2}$.
- **Zero frequency.** If $f_r$ is lowered towards zero, the window moves into the flicker noise and drift. Once $f_r$ is no longer large compared with $1/\tau$, the term at $2f_r$ is not removed either, and the instrument has no advantage over a voltmeter that averages.
- **Long averaging.** For $\tau\to\infty$ the window closes on $f_r$ and $\sigma_X\to0$, as long as signal and reference stay in step.

## Common mistakes and limits

- **Modulating too late.** The modulation must act on the wanted quantity *before* the noise is added. Chopping the detector's output after the amplifier modulates signal and noise together. In the same way, a wheel placed in front of the detector, instead of the lamp, chops the daylight too.
- **Expecting it to reject coherent pickup.** If the reference leaks into the signal cable, the leakage has exactly the right frequency. It shows up as an output that remains when the lamp is covered.
- **Reading before the filter has settled.** Scanning a parameter faster than several $\tau$ per point smears and shifts the features.
- **Trusting $R$ when the signal is weak.** $R$ is never negative, so noise alone gives a mean $R$ of $\sqrt{\pi/2}\,\sigma_X = 1.25\,\sigma_X$. For a small signal of known phase use $X$, which averages to zero.
- **Forgetting the harmonics.** A square reference also contains $3f_r, 5f_r, \dots$ with relative amplitudes $\frac13, \frac15, \dots$. An instrument that multiplies by a square wave responds to noise there too.
- **Overloading the input.** The hum must pass the input stages undistorted before it can be averaged away. How much larger than full scale a disturbance may be is called the **dynamic reserve**.

## Connections

The page puts to work the spectra and the averaging of [noise in measurements](noise-in-measurements.md), and the RC filter of [signals and signal processing](signals-and-signal-processing.md). In the language of the [Fourier transform](../../analysis/fourier-analysis-and-transforms/fourier-transform.md), multiplication by the reference shifts the spectrum by $f_r$, the same operation that a radio receiver uses. The instrument is older than its usual attribution to Robert Dicke, who made it popular and whose company sold it: a paper by C. R. Cosens on a detector for alternating-current bridges dates from 1934, and one by Michels and Curtis, with the name "lock-in amplifier" in its title, from 1941.
