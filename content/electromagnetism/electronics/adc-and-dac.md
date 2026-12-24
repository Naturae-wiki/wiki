---
id: electromagnetism/electronics/adc-and-dac
title: Analog-to-digital and digital-to-analog converters
summary: Circuits converting between continuous signals and digital numbers, with resolution and sampling.
prerequisites:
- electromagnetism/electronics/operational-amplifiers
- electromagnetism/electronics/digital-electronics
tags: [electromagnetism, electronics, analog-to-digital-converter, digital-to-analog-converter, quantization, sampling]
aliases: [convertitori analogico-digitali e digitale-analogici, convertitore A/D, convertitore D/A]
references:
- title: Analog-to-digital converter
  author: Wikipedia contributors
  url: https://en.wikipedia.org/wiki/Analog-to-digital_converter
  license: CC-BY-SA-4.0
  note: Checked the principles of flash, successive-approximation, dual-slope and sigma-delta converters, oversampling, dither, and the dependence of the jitter error on frequency.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A thermometer with a scale in whole degrees, read once an hour, turns the weather into a list of numbers. Two things are lost on the way. Fractions of a degree disappear, because each reading is *rounded*. And whatever happened between two readings was never seen, because the temperature was *sampled*.

An **analog-to-digital converter**, or ADC, does the same with a voltage, perhaps a million times a second. A **digital-to-analog converter**, or DAC, goes the other way and turns numbers into voltages. Between the two lies everything that computers do with sound, images and measurements. The main questions about a converter are the two of the thermometer: how fine are the steps, and how often does it look?

## Codes, steps and range

A converter with $N$ bits has $2^N$ **codes**, the whole numbers $n$ from $0$ to $2^N - 1$. In terms of the bits $b_k$, each 0 or 1, $n = \sum_{k=0}^{N-1}b_k2^k$. Let the range go from $0$ to a reference voltage $V_\text{ref}$ (in volts). The step, also called the *least significant bit* or LSB, is

$$
q = \frac{V_\text{ref}}{2^N}
$$

An ideal DAC delivers $V = nq$. An ideal ADC, in the simplest convention, delivers the number of whole steps contained in the input, $n = \lfloor V_\text{in}/q\rfloor$, for $0\le V_\text{in}<V_\text{ref}$. Inputs outside the range give the first or last code.

With $V_\text{ref} = 4.096\unit V$ and 12 bits there are $4096$ codes and $q = 1.00\unit{mV}$.

## From number to voltage

**Weighted resistors.** The adder built with an [operational amplifier](operational-amplifiers.md) does the job at once. Connect each bit, as a voltage $b_kV_\text{ref}$, to the virtual ground through a resistor $R/2^k$. The currents add, each twice the previous one. But the resistors span a ratio of $2^{N-1}$, and the largest current must be right to within a fraction of the smallest. For 12 bits, keeping the error of the largest below half a step needs a precision of about $1$ part in $4000$ over a ratio of $2048$ in resistance. That is hard to manufacture.

**The R-2R ladder** uses only two values. It is a chain of nodes joined by resistors $R$. From each node a resistor $2R$ goes to a switch, which connects it to $V_\text{ref}$ if the bit is 1 and to ground if it is 0. The first node, that of the least significant bit $b_0$, also has a $2R$ to ground.

Suppose that the ladder up to a certain node acts like a source of voltage $V_k$ with resistance $R$. Seen from the next node, through the linking resistor, it is $V_k$ behind $2R$. There it meets the branch of the next bit, $b_{k+1}V_\text{ref}$ behind $2R$. With nothing else connected, the current law at the node gives

$$
\frac{V_{k+1} - V_k}{2R} + \frac{V_{k+1} - b_{k+1}V_\text{ref}}{2R} = 0\quad\Rightarrow\quad V_{k+1} = \frac{V_k + b_{k+1}V_\text{ref}}{2}
$$

The resistance is that of $2R$ and $2R$ in parallel, again $R$, so the argument repeats. At the first node $V_0 = b_0V_\text{ref}/2$, with resistance $R$. Each stage halves what came before and adds its own bit, so after $N$ stages

$$
V = V_\text{ref}\left(\frac{b_{N-1}}{2} + \frac{b_{N-2}}{4} + \dots + \frac{b_0}{2^N}\right) = nq
$$

A voltage follower then drives the load without disturbing the ladder. The output holds each value until the next number arrives, so it is a staircase, and a low-pass filter smooths it.

## From voltage to number

**Flash.** A chain of equal resistors divides $V_\text{ref}$ into steps, and one [comparator](operational-amplifiers.md) for each internal level tells whether the input is above it. Logic converts the pattern into a code. The answer comes in a single step, but $2^N - 1$ comparators are needed: $255$ for 8 bits, $4095$ for 12.

**Successive approximation.** This is how one guesses a number by halves. An internal DAC tries the code with only the top bit set, and a single comparator says whether the input is at least as high. If so, the bit is kept, otherwise cleared. Then comes the next bit. After $N$ comparisons the code is complete. The input must stand still meanwhile, so a **sample-and-hold** circuit, a switch with a capacitor and a follower, freezes it.

*Example.* $V_\text{ref} = 5.00\unit V$, 4 bits, $V_\text{in} = 3.30\unit V$, so $q = 0.3125\unit V$. The trials are $2.500\unit V$ (keep), $3.750\unit V$ (drop), $3.125\unit V$ (keep), $3.4375\unit V$ (drop). The code is $1010$, that is $10$, and indeed $3.30/0.3125 = 10.56$.

![Left: code of a 3-bit converter with a 5 V range against its input, compared with a straight line; below, the error made if each code is read as the middle of its step, always between −q/2 and +q/2. Right: the trial voltages of a 4-bit successive approximation for an input of 3.30 V, dashed. A bit is kept when its trial voltage does not exceed the input](../../../figures/electromagnetism/electronics/quantization-and-successive-approximation.svg)

**Dual slope.** An op-amp integrator with constant $RC$ receives $V_\text{in}$ for a fixed time $T_1$, and then the reference with opposite sign until its output is back at zero, after a time $T_2$ which a counter measures. The rise and the fall are equal:

$$
\frac{V_\text{in}T_1}{RC} = \frac{V_\text{ref}T_2}{RC}\quad\Rightarrow\quad V_\text{in} = V_\text{ref}\,\frac{T_2}{T_1}
$$

$R$ and $C$ drop out, and so does the clock frequency, since both times are counted with the same clock. If $V_\text{in}$ varies, its *average* over $T_1$ is measured. With $T_1 = 20\unit{ms}$, a disturbance at $50\unit{Hz}$ averages to zero. The method is slow and accurate, and suits a digital voltmeter.

**Sigma-delta.** An integrator accumulates the difference between the input and a feedback voltage, which a comparator switches between two values so as to push the integrator back towards zero. If the output of the integrator stays bounded, the mean difference over a time $T$ tends to zero as $1/T$. So the *average* of the two-valued output tends to the input, and a digital filter extracts it. One coarse decision taken very often replaces a fine one taken rarely.

## Rounding error

Read each code as the middle of its step. The error $\epsilon$ then lies between $-q/2$ and $q/2$. If the signal is busy, crossing many steps in an irregular way, all values are about equally likely, and

$$
\langle\epsilon^2\rangle = \frac1q\int_{-q/2}^{q/2}\epsilon^2\,\dd\epsilon = \frac{q^2}{12}
$$

The r.m.s. error is $q/\sqrt{12} = 0.29\,q$. A sinusoid that fills the range has amplitude $2^Nq/2$ and mean square $2^{2N}q^2/8$. The ratio of the mean squares is $\tfrac32\,2^{2N}$, or in decibels (ten times the logarithm in base ten)

$$
\mathrm{SNR} = 6.02\,N + 1.76
$$

An ideal 12-bit converter reaches $74.0\unit{dB}$. For a real one, the measured ratio put into this formula and solved for $N$ gives the **effective number of bits**, less than the nominal one.

**Trading speed for bits.** Under the same assumption the error behaves like noise spread evenly over frequencies up to half the sampling rate $f_s$. If the signal occupies only frequencies up to $B$, a digital filter can remove the rest. The mean square of the error falls by $2B/f_s$, that is $3\unit{dB}$, or half a bit, each time $f_s$ is doubled. A sigma-delta converter does better, because its loop pushes most of the error to high frequencies.

## Sampling

Take readings at $t = m/f_s$, with $m$ a whole number. Two tones with frequencies $f$ and $f + f_s$ give

$$
\cos\left(2\pi(f + f_s)\frac{m}{f_s}\right) = \cos\left(2\pi f\frac{m}{f_s} + 2\pi m\right) = \cos\left(2\pi f\frac{m}{f_s}\right)
$$

the same readings. This is **aliasing**. The [sampling theorem](../../analysis/fourier-analysis-and-transforms/sampling-theorem.md) states the remedy: if the signal contains only frequencies below $f_s/2$, the samples determine it completely. A low-pass filter must enforce this *before* the converter.

The instant of sampling matters too. If it fluctuates by $\sigma_t$ (r.m.s., in seconds), a sinusoid $V_0\sin2\pi ft$ is read with an error equal to its slope times the shift. The mean square of the slope is $(2\pi fV_0)^2/2$, that of the signal $V_0^2/2$, so the ratio of the r.m.s. error to the r.m.s. signal is $2\pi f\sigma_t$, as long as this is small. At $f = 10\unit{MHz}$, a jitter of only $10\unit{ps}$ gives $6.3\times10^{-4}$, or $64\unit{dB}$. The converter is then worth at most about $10.3$ bits, however many it has.

## Checks

- **Extremes of the DAC.** All bits zero give $0$. All ones give $V_\text{ref}(1 - 2^{-N})$, one step below the reference.
- **One more bit** halves $q$ and gains $20\log_{10}2 = 6.02\unit{dB}$, as the formula says.
- **Dimensions.** $V_\text{in}T_1/(RC)$ is in volts; $2\pi f\sigma_t$ is a pure number.

## Common mistakes and limits

- **Confusing resolution with accuracy.** Steps of $1\unit{mV}$ don't help if the reference is wrong by $1\%$. Offset, gain error and unequal steps are separate from $q$.
- **Wasting the range.** A signal of $10\unit{mV}$ on a range of $4.096\unit V$ uses ten codes. Amplify first.
- **Using $q^2/12$ for a steady input.** A constant voltage gives always the same code, and averaging many readings doesn't improve it. A little noise, comparable to $q$, makes the codes fluctuate and averaging useful. When added on purpose it is called *dither*.
- **Filtering after sampling.** An alias can't be told from a true signal.
- **Glitches.** If the switches of a DAC don't act together, at the change from $0111$ to $1000$ the output may jump for an instant.

## Connections

The page combines the adder, the integrator and the comparator of [operational amplifiers](operational-amplifiers.md) with the counters and flip-flops of [digital electronics](digital-electronics.md). How steps, filters and sampling rate are chosen in an experiment is the subject of *signals and signal processing*. The noise that hides the last bits comes from *electronic noise*.
