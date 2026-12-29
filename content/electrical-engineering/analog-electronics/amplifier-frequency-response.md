---
id: electrical-engineering/analog-electronics/amplifier-frequency-response
title: "Frequency response of amplifiers"
summary: "Coupling and parasitic capacitances, the Miller effect, bandwidth, and the constant gain-bandwidth product of a one-pole amplifier."
prerequisites: [signals-and-systems/linear-systems/bode-plots, electrical-engineering/analog-electronics/single-stage-amplifiers]
tags: [frequency-response, miller-effect, bandwidth, amplifier, analog-electronics]
aliases: ["risposta in frequenza degli amplificatori", "effetto Miller", "prodotto guadagno-banda"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Miller effect"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Miller_effect
    license: CC-BY-SA-4.0
    note: "Checked in words: input-output capacitance multiplied through the gain of an inverting stage, low-pass with the source resistance, cascode or follower as remedy, validity below the roll-off."
---

The gain of a [single-stage amplifier](single-stage-amplifiers.md) is usually calculated as if capacitors were either perfect connections or absent. This works over a middle range of frequencies, the **midband**. At low frequency the capacitors that couple the signal in and out no longer pass it easily, and the gain falls. At high frequency tiny capacitances inside the transistor, a few picofarads, begin to short the signal away, and the gain falls again. The amplifier has a window between a lower and an upper limit. The surprise is how low the upper limit can be: the amplifier's own gain makes one of its smallest capacitances look a hundred times larger. This is the **Miller effect**.

## Bandwidth and corner frequencies

Let $A(\mathrm{j}\omega)$ be the gain for a sine wave of angular frequency $\omega = 2\pi f$, in $\mathrm{rad/s}$, with $\mathrm{j}$ the imaginary unit. The **cutoff frequencies** $f_L$ and $f_H$, in $\mathrm{Hz}$, are those at which $|A|$ has fallen to $1/\sqrt2$ of the midband value, a loss of $3.01$ dB. The **bandwidth** is $f_H - f_L$, practically $f_H$ when $f_L$ is much smaller.

A capacitor $C$ (in $\mathrm{F}$) that sees a resistance $R$ (in $\Omega$) produces a corner at

$$
f_c = \frac{1}{2\pi RC},
$$

where $R$ is the Thévenin resistance at the capacitor's terminals. If the capacitor is in the signal path it cuts the frequencies below $f_c$. If it leads from the signal path to ground it cuts those above. The straight-line rules of [Bode plots](../../signals-and-systems/linear-systems/bode-plots.md) then give the shape.

## The low-frequency end

Three external capacitors act in the common-emitter stage: the input coupling, the output coupling and the emitter bypass. Take the stage of the [single-stage page](single-stage-amplifiers.md), with source resistance $R_s = 1.0\unit{k\Omega}$, $R_\text{in} = 1.62\unit{k\Omega}$, output resistance $4.44\unit{k\Omega}$ and load $R_L = 10\unit{k\Omega}$, and assume the capacitor values below. Consider each capacitor with the other two as short circuits.

- **Input coupling, $10\unit{\mu F}$.** It sees $R_s + R_\text{in} = 2.62\unit{k\Omega}$: $f = 6.1\unit{Hz}$.
- **Output coupling, $10\unit{\mu F}$.** It sees $4.44 + 10 = 14.4\unit{k\Omega}$: $f = 1.1\unit{Hz}$.
- **Emitter bypass, $100\unit{\mu F}$.** It sees the resistance at the emitter, $R_E$ in parallel with $(r_\pi + R_s \parallel R_B)/(\beta + 1)$, which is $27.9\unit{\Omega}$: $f = 57\unit{Hz}$. Although it leads to ground, it acts at the low end: below its corner $R_E$ is no longer shorted and reduces the gain.

The largest of these corners dominates. The bypass capacitor sets $f_L$ although it is the largest capacitor, because it sees the smallest resistance. A complete calculation gives $f_L = 59\unit{Hz}$.

## The Miller effect

At high frequency the coupling and bypass capacitors are short circuits. Two internal capacitances matter: $C_\pi$ between base and emitter, and $C_\mu$ between base and collector. The circuit is at the top of the figure. The source and all resistances at the base are reduced to a Thévenin source $v_\text{Th}$ with resistance $R_1 = R_s \parallel R_B \parallel r_\pi$, and all resistances at the collector to $R_2 = r_o \parallel R_C \parallel R_L$.

![Top: high-frequency circuit of the common-emitter stage. Bottom: calculated size of its overall gain with all five capacitances, for loads of 10 and 1 kilohm. The shading marks, for the 10 kilohm load, roughly where the coupling and bypass capacitors (left) and the transistor capacitances (right) take over. The smaller load gives less gain and more bandwidth.](../../../figures/electrical-engineering/analog-electronics/common-emitter-frequency-response.svg)

$C_\mu$ connects the base, at $v_b$, to the collector, at about $-g_mR_2v_b$. The voltage across it is their difference, so with the Laplace variable $s$ its current is

$$
i = sC_\mu\,(v_b - v_\text{out}) = sC_\mu\,(1 + g_mR_2)\,v_b .
$$

Seen from the base, this is the current of a capacitor to ground of value

$$
C_M = C_\mu\,(1 + g_mR_2) .
$$

When the base rises by one unit, the collector falls by $g_mR_2$ units, and the source must charge $C_\mu$ through the whole difference. The input is then a low-pass circuit with the corner

$$
f_H \approx \frac{1}{2\pi R_1\,\left[C_\pi + C_\mu(1 + g_mR_2)\right]} .
$$

This **Miller approximation** used the midband gain in $C_M$, so it holds while the collector still follows the base with that gain.

## The exact circuit

The two current balances test the approximation. At the base and at the collector,

$$
\frac{v_\text{Th} - v_b}{R_1} = sC_\pi v_b + sC_\mu(v_b - v_\text{out}), \qquad
sC_\mu(v_b - v_\text{out}) = g_mv_b + \frac{v_\text{out}}{R_2} .
$$

From the second, $v_b = -v_\text{out}\,(1 + sR_2C_\mu)/\left[R_2(g_m - sC_\mu)\right]$. Insert this in the first and collect the powers of $s$:

$$
\frac{v_\text{out}}{v_\text{Th}} = \frac{-g_mR_2\,(1 - sC_\mu/g_m)}{1 + a_1s + a_2s^2},
$$

$$
a_1 = R_1C_\pi + R_1C_\mu(1 + g_mR_2) + R_2C_\mu, \qquad a_2 = R_1R_2C_\pi C_\mu .
$$

There are two poles. If one is far below the other, it lies near $1/(2\pi a_1)$. This is the Miller result with one additional term, $R_2C_\mu$, for the charging of $C_\mu$ from the collector side.

## Worked example

The transistor has $g_m = 49.8\unit{mS}$. Assume $C_\pi = 30\unit{pF}$ and $C_\mu = 3.0\unit{pF}$. With the values of the stage, $R_1 = 618\unit{\Omega}$, $R_2 = 3.08\unit{k\Omega}$ and $g_mR_2 = 153$. Then

$$
C_M = 3.0\unit{pF}\cdot154 = 462\unit{pF}, \qquad f_H \approx \frac{1}{2\pi\cdot618\unit{\Omega}\cdot492\unit{pF}} = 523\unit{kHz} .
$$

The term $C_M$ is about $15$ times $C_\pi$, although $C_\mu$ itself is ten times smaller than $C_\pi$. Without multiplication, with $33\unit{pF}$ in total, the corner would be at $7.8\unit{MHz}$. The exact poles are at $509\unit{kHz}$ and $291\unit{MHz}$, so the estimate is within $3\%$. With a smaller load the figures change:

| $R_L$ | overall midband gain | $f_H$ exact | gain times $f_H$ |
|---|---|---|---|
| $10\unit{k\Omega}$ | $94.6$ | $509\unit{kHz}$ | $48.1\unit{MHz}$ |
| $1.0\unit{k\Omega}$ | $25.1$ | $1.63\unit{MHz}$ | $40.9\unit{MHz}$ |
| $100\unit{\Omega}$ | $3.01$ | $5.39\unit{MHz}$ | $16.2\unit{MHz}$ |

Reducing the gain buys bandwidth, at a nearly constant rate at first. When $C_M$ is no longer the main part of the input capacitance, the trade becomes poor.

## The gain-bandwidth product

The trade is exact in a **one-pole amplifier**. Let a transconductance $g_m$ feed a resistance $R$ in parallel with a capacitance $C$, all the rest being fast. Then

$$
|A(\mathrm{j}\omega)| = \frac{g_mR}{\sqrt{1 + (f/f_H)^2}}, \qquad f_H = \frac{1}{2\pi RC},
\qquad g_mR\cdot f_H = \frac{g_m}{2\pi C} .
$$

The resistance cancels in the product. A larger $R$ raises the midband gain and lowers the cutoff by the same factor. For $f \gg f_H$ the gain is $g_m/(2\pi fC)$ whatever $R$ is, so all the curves share the same falling line. That line reaches gain $1$ at $f = g_m/(2\pi C)$, if the midband gain is much larger than $1$.

The transistor itself has a similar limit. Its **transition frequency**, where the short-circuit current gain falls to $1$, is $f_T \approx g_m/\left[2\pi(C_\pi + C_\mu)\right]$, here $240\unit{MHz}$.

## Checks, mistakes and connections

- **Dimensions.** $\Omega\,\mathrm{F} = \mathrm{s}$, so $1/(2\pi RC)$ is a frequency. Also $g_m/C$ is in $\mathrm{s^{-1}}$.
- **Limiting case.** For $C_\mu \to 0$ the exact formula has the single pole $1/(2\pi R_1C_\pi)$.
- **Ignoring the source resistance.** With $R_1 \to 0$ the input corner disappears and only $R_2C_\mu$ remains. The bandwidth is a property of stage *and* source.
- **Applying Miller to a follower.** There the output moves with the input, the gain is close to $+1$, and the capacitance between them looks *smaller*.
- **Using the Miller corner above its range.** The approximation misses the second pole and the right half-plane zero at $g_m/(2\pi C_\mu)$, here $2.6\unit{GHz}$.
- **Treating the product as universal.** It is constant for one dominant pole, and only if the capacitance does not change with the gain.

A common-base transistor placed on the collector (a *cascode*) keeps the collector voltage nearly still and so removes most of the multiplication. A follower ahead of the stage lowers the resistance that drives it. The most general way of exchanging gain for bandwidth is [negative feedback](feedback-amplifiers.md), and there the phase shift of the higher poles, harmless here, decides whether the circuit is stable.
