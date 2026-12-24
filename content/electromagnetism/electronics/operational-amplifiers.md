---
id: electromagnetism/electronics/operational-amplifiers
title: Operational amplifiers
summary: High-gain differential amplifiers used with feedback to build amplifiers, integrators and comparators.
prerequisites:
- electromagnetism/electronics/transistors
tags: [electromagnetism, electronics, operational-amplifier, negative-feedback, integrator, comparator]
aliases: [amplificatore operazionale, amplificatori operazionali, operazionale]
references:
  - title: "Operational amplifier"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Operational_amplifier"
    license: "CC-BY-SA-4.0"
    note: "Ideal properties, the two rules, non-inverting gain, open-loop gain of 100,000 or more, constant gain-bandwidth product, output current of about 25 mA, input offset voltage."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

A single [transistor](transistors.md) amplifies, but its gain depends on the specimen, on the temperature and on the current. An instrument can't be built on such a number. The way out seems perverse: make an amplifier with an *enormous* gain, a hundred thousand or more, and then throw nearly all of it away.

The trick is **negative feedback**. Send a known fraction of the output back to the input, so that it opposes the signal. The amplifier then drives its output to whatever value makes the fraction agree with the input, like a driver who steers to keep the car on the line. How strongly the driver reacts hardly matters, provided the reaction is strong. What counts is the fraction, and that is fixed by two resistors, which can be made accurate and stable. An **operational amplifier**, or op-amp, is an amplifier made for this use: many transistors on one chip, sold as a single component.

## The device

An op-amp has two inputs, called **non-inverting** ($+$) and **inverting** ($-$), and one output. Two supply terminals, often at $+15$ and $-15\unit V$, feed it and are usually left out of drawings. All voltages are measured from a common ground. In its working range

$$
V_\text{out} = A\,(V_+ - V_-)
$$

$V_+$ and $V_-$ are the voltages of the two inputs, in volts, not of the supplies. The pure number $A$ is the **open-loop gain**, typically $10^5$ or more for slow signals. The amplifier responds to the *difference* of its inputs. The output can't go beyond the supplies: if the formula asks for more, it stops at a limit $\pm V_\text{sat}$ near them, and the amplifier is *saturated*.

The **ideal op-amp** has $A\to\infty$, inputs that draw no current, and an output that supplies any current without a drop in voltage. In a real one the input currents range from picoamperes to a fraction of a microampere, and the output gives some tens of milliamperes.

With $A = 10^5$, an output of $10\unit V$ needs an input difference of only $0.1\unit{mV}$. Used alone, the device would saturate at the slightest disturbance.

## The two rules

Suppose that the output is connected back to the *inverting* input, directly or through resistors, that the circuit is stable, and that the output is not saturated. Then $V_+ - V_- = V_\text{out}/A$ is negligible, and for an ideal op-amp

1. the two inputs are at the same voltage, $V_+ = V_-$;
2. no current enters either input.

With [Kirchhoff's laws](../circuits/kirchhoffs-laws.md) these rules solve most circuits in a few lines. The first is not a property of the device. The amplifier *makes* it true by adjusting its output, and only as long as it can.

## Three amplifiers

**Non-inverting.** The signal $V_\text{in}$ goes to the $+$ input. A resistor $R_2$ connects the output to the $-$ input, and $R_1$ connects that input to ground. No current is lost at the input, so the two resistors form a voltage divider:

$$
V_- = b\,V_\text{out},\qquad b = \frac{R_1}{R_1 + R_2}
$$

Rule 1 says $V_\text{in} = bV_\text{out}$, hence

$$
G = \frac{V_\text{out}}{V_\text{in}} = \frac1b = 1 + \frac{R_2}{R_1}
$$

With $R_2 = 0$ and no $R_1$, $G = 1$. This *voltage follower* looks useless, but it takes almost no current from the source and can deliver plenty to a load.

**Inverting.** Ground the $+$ input and apply the signal through $R_1$ to the $-$ input, with $R_2$ from output to $-$ input as before. By rule 1 the $-$ input is held at $0\unit V$ without being connected to ground, a **virtual ground**. The current $V_\text{in}/R_1$ arriving through $R_1$ can't enter the op-amp, so it goes on through $R_2$, and the output lies lower by $R_2$ times this current:

$$
V_\text{out} = -\frac{R_2}{R_1}\,V_\text{in}
$$

**Adder.** If several signals reach the virtual ground, each through its own resistor $R_k$, their currents add without influencing each other, and $V_\text{out} = -R_2\sum_kV_k/R_k$. Such circuits once performed arithmetic in analogue computers, and gave the *operational* amplifier its name.

![Left: the inverting amplifier; the current through the first resistor continues through the second, because none enters the amplifier. Right: gain against frequency, on logarithmic scales, for an op-amp with open-loop gain 1e5 and gain-bandwidth product 1 MHz: alone (solid), and as a non-inverting amplifier of gain 101 (dashed) and 11 (dotted). Less gain leaves more bandwidth](../../../figures/electromagnetism/electronics/op-amp-circuit-and-bandwidth.svg)

## Why the gain of the device drops out

Take the non-inverting circuit with finite $A$:

$$
V_\text{out} = A\,(V_\text{in} - bV_\text{out})\quad\Rightarrow\quad V_\text{out}(1 + Ab) = AV_\text{in}
$$

$$
G = \frac{A}{1 + Ab} = \frac1b\,\frac{1}{1 + 1/(Ab)}
$$

If the **loop gain** $Ab$ is much larger than 1, $G$ is $1/b$ with a relative error of about $1/(Ab)$. For $R_1 = 1.0\unit{k\Omega}$ and $R_2 = 10\unit{k\Omega}$, $1/b = 11$, and $A = 10^5$ gives $G = 10.9988$. Replace the op-amp by one with *half* the gain, and $G = 10.9976$. A change of $50\%$ has become one of $0.01\%$.

For the inverting circuit, equating the currents in the two resistors with $V_- = -V_\text{out}/A$ gives $V_\text{out}/V_\text{in} = -(R_2/R_1)/(1 + 1/(Ab))$, with the same $b$.

## Speed

A real op-amp needs time to move its output. Many types are designed to follow, for small signals, the law

$$
\frac{\dd V_\text{out}}{\dd t} = \omega_T(V_+ - V_-) - \frac{\omega_T}{A}\,V_\text{out}
$$

where $\omega_T$, in $\mathrm{rad/s}$, is a constant of the device. In the steady state it gives back $V_\text{out} = A(V_+ - V_-)$.

**Why the feedback must be negative.** With $V_+ = V_\text{in}$ and $V_- = bV_\text{out}$, neglecting the last term (it is smaller than the feedback term by $1/(Ab)$),

$$
\frac{\dd V_\text{out}}{\dd t} = \omega_T(V_\text{in} - bV_\text{out})
$$

If the output is too low it rises, if too high it falls: it settles exponentially at $V_\text{in}/b$, in a time of order $1/(b\omega_T)$. Exchange the two inputs and the sign changes. The output then runs *away* from the balance until it saturates, although the equation of balance is the same.

**Bandwidth.** Let the output be $V_0\cos\omega t$. The equation requires the input

$$
V_\text{in} = bV_0\cos\omega t - \frac{\omega}{\omega_T}V_0\sin\omega t
$$

A cosine and a sine of the same frequency add up to a sinusoid whose amplitude is the root of the sum of the squares. So the ratio of the amplitudes is

$$
|G| = \frac{1}{\sqrt{b^2 + (\omega/\omega_T)^2}} = \frac{1/b}{\sqrt{1 + (f/f_c)^2}},\qquad f_c = b f_T,\quad f_T = \frac{\omega_T}{2\pi}
$$

The gain is constant up to about $f_c$ and then falls in proportion to $1/f$. The product of gain and bandwidth, $(1/b)\,f_c = f_T$, is the same for all choices of $b$: the **gain-bandwidth product**. For $f_T = 1.0\unit{MHz}$ a gain of $11$ is available up to $91\unit{kHz}$, one of $101$ only up to $9.9\unit{kHz}$.

For large signals there is a second limit. The output can't change faster than the **slew rate**. If this is $0.50\unit{V/\mu s}$, a sinusoid of amplitude $10\unit V$, whose steepest slope is $2\pi f\times10\unit V$, is reproduced only up to $8.0\unit{kHz}$.

## An integrator

Replace $R_2$ in the inverting circuit by a capacitor $C$ (in farads), whose current is $C$ times the rate of change of its voltage. The current $V_\text{in}/R_1$ now charges the capacitor, whose voltage is $0 - V_\text{out}$:

$$
\frac{V_\text{in}}{R_1} = -C\,\frac{\dd V_\text{out}}{\dd t}\quad\Rightarrow\quad V_\text{out}(t) = V_\text{out}(0) - \frac{1}{R_1C}\int_0^tV_\text{in}\,\dd t'
$$

With $R_1 = 10\unit{k\Omega}$ and $C = 0.10\unit{\mu F}$, $R_1C = 1.0\unit{ms}$. A constant input of $1.0\unit V$ produces a ramp of $-1.0\unit V$ per millisecond. After $5.0\unit{ms}$ the output has fallen by $5.0\unit V$. A square wave at the input becomes a triangular wave.

In practice a small constant error at the input is integrated too, and the output drifts slowly to saturation. An error of $1\unit{mV}$ gives $1\unit{V/s}$ here. A large resistor in parallel with $C$, or a switch that empties it, keeps the drift within bounds.

## Comparators

Without feedback the output is almost always at one of its limits, and shows which input is higher. If $V_-$ is a reference,

$$
V_\text{out} = +V_\text{sat}\ \text{ for } V_+ > V_-,\qquad -V_\text{sat}\ \text{ for } V_+ < V_-
$$

This **comparator** turns a continuous voltage into a yes or no, the first step from analogue to digital. (Components made for the purpose switch faster than ordinary op-amps.)

A noisy input that crosses the reference slowly would make the output flicker. The cure is a little *positive* feedback. Apply the signal to the $-$ input, and connect the $+$ input to a divider that brings back a fraction $b$ of the output. The threshold is then $+bV_\text{sat}$ while the output is high and $-bV_\text{sat}$ while it is low. With $V_\text{sat} = 12\unit V$ and $b = 0.10$, the output goes low when the input rises above $1.2\unit V$, and high again only when it falls below $-1.2\unit V$. Once the output has switched, a disturbance smaller than the gap of $2.4\unit V$ can't switch it back. This is a *Schmitt trigger*, and its response is a loop with memory.

## Checks

- **Dimensions.** $R_1C$ is in $\mathrm{\Omega\,F = s}$. $G$, $A$ and $b$ are pure numbers.
- **No feedback.** For $b\to0$ the exact formula gives $G\to A$.
- **Follower.** For $b = 1$, $G = A/(1 + A)$, just below 1, with the largest bandwidth, $f_T$.
- **Slow and fast.** For $f\gg f_c$, $|G|\approx f_T/f$ whatever $b$ is: the curves in the figure merge.

## Common mistakes and limits

- **Applying rule 1 to a comparator or a saturated amplifier.** It holds only with working negative feedback.
- **Forgetting the supplies.** A gain of 11 with $2\unit V$ at the input can't give $22\unit V$ from a $15\unit V$ supply.
- **Leaving an input without a path for direct current.** The tiny input current then charges any capacitance connected to it until the output saturates.
- **Neglecting the input offset.** Real inputs balance at a small difference, from microvolts to millivolts. It is amplified: $1\unit{mV}$ becomes $0.1\unit V$ at a gain of $101$.
- **Taking the output resistance of the source for granted.** The inverting circuit loads the source with $R_1$. The non-inverting one hardly loads it at all.
- **Assuming stability.** Additional delays in the amplifier or a capacitive load can turn negative feedback into positive at high frequency, and the circuit oscillates.

## Connections

The page develops the feedback idea that appeared with the emitter resistor of the [transistor](transistors.md). Op-amps with resistors and capacitors make active *filters*. Comparators and integrators are the building blocks of *analog-to-digital converters*, and the adder with weighted resistors is a simple *digital-to-analog converter*.
