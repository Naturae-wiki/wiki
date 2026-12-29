---
id: electrical-engineering/analog-electronics/single-stage-amplifiers
title: "Single-stage amplifiers"
summary: "Voltage gain, input and output resistance of the common-emitter, common-collector and common-base stages and of their field-effect counterparts."
prerequisites: [electrical-engineering/analog-electronics/small-signal-models]
tags: [amplifier, common-emitter, emitter-follower, common-base, analog-electronics]
aliases: ["amplificatori a singolo stadio", "emettitore comune", "inseguitore di emettitore"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Common emitter"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Common_emitter
    license: CC-BY-SA-4.0
    note: "Compared, common-emitter stage only: inversion, gain and input and output resistance with and without an emitter resistor, gain close to -RC/RE when gm RE is large."
---

A transistor has three terminals, and an amplifier needs an input, an output and a common reference for both. So one terminal is held at a constant voltage, the signal enters at a second one, and the output is taken from the third. Three arrangements are useful, named after the terminal that stays constant: common emitter, common collector and common base. The transistor and its bias current may be identical in all three, yet the stages behave very differently. One gives large gain with inversion, one gives no voltage gain but can drive a heavy load, and one accepts current at a very low resistance. Choosing a stage means matching it to what comes before and after it.

## What describes a stage

Three numbers describe a stage for small signals in the middle of its frequency range:

- the **voltage gain** $A_v = v_\text{out}/v_\text{in}$, with the load $R_L$ connected;
- the **input resistance** $R_\text{in} = v_\text{in}/i_\text{in}$, in $\Omega$, seen by the source;
- the **output resistance** $R_\text{out}$, in $\Omega$, the Thévenin resistance seen by the load when the signal source is set to zero.

A source $v_s$ with internal resistance $R_s$ forms a divider with $R_\text{in}$, so the overall gain is

$$
\frac{v_\text{out}}{v_s} = \frac{R_\text{in}}{R_\text{in} + R_s}\,A_v .
$$

We use the hybrid-pi model of [small-signal models](small-signal-models.md): a resistance $r_\pi = \beta/g_m$ between base and emitter, and a source $g_mv_{be}$ from collector to emitter in parallel with $r_o$. Here $g_m = I_C/V_T$ is the transconductance and $\beta$ the current gain. Constant supplies are ground for the signal, and coupling and bypass capacitors are short circuits. The symbol $\parallel$ means "in parallel with", $R_B = R_1 \parallel R_2$ is the bias divider, $R_C$ the collector resistor and $R_E$ the emitter resistor.

![Top: the three stages as the signal sees them, with the bias divider omitted; the ground symbol marks a constant voltage. Bottom: size of the overall gain from a source of 1 kilohm against the load resistance, for the transistor and resistors of the worked example. The common-emitter and common-base curves fall in proportion to a small load. The common-collector curve stays below 1, at about 0.87 for large loads, and drops noticeably only for loads near or below 100 ohms.](../../../figures/electrical-engineering/analog-electronics/three-stages-and-loaded-gain.svg)

## Common emitter

The emitter is at signal ground, for example through a bypass capacitor across $R_E$. The input voltage is $v_{be}$ itself. The current $g_mv_{be}$ is drawn out of the output node, through everything connected there:

$$
v_\text{out} = -g_mv_\text{in}\,(r_o \parallel R_C \parallel R_L)
\quad\Rightarrow\quad A_v = -g_m\,(r_o \parallel R_C \parallel R_L) .
$$

The minus sign means inversion: a higher base voltage gives more collector current, a larger drop across $R_C$ and a lower output voltage. The source drives $R_B$ and $r_\pi$ in parallel. With the input at zero the controlled source is off, so

$$
R_\text{in} = R_B \parallel r_\pi, \qquad R_\text{out} = R_C \parallel r_o .
$$

**Without the bypass capacitor.** Let $R_E$ stay in the signal path and neglect $r_o$. The emitter current is $(g_m + 1/r_\pi)v_{be} = g_mv_{be}(\beta + 1)/\beta$, so $v_\text{in} = v_{be} + R_E\,g_mv_{be}(\beta + 1)/\beta$. Dividing the output by this input, for $\beta \gg 1$,

$$
A_v \approx -\frac{g_m\,(R_C \parallel R_L)}{1 + g_mR_E} \approx -\frac{R_C \parallel R_L}{R_E} \quad (g_mR_E \gg 1) .
$$

The gain is smaller but set by a ratio of resistors, hardly by the transistor. This is a first example of [negative feedback](feedback-amplifiers.md).

## Common collector, or emitter follower

The collector is at the supply, the input is the base and the output is the emitter. Let $R = R_E \parallel R_L \parallel r_o$. A base current $i_b$ produces the emitter current $(\beta + 1)i_b$, which flows in $R$:

$$
v_\text{out} = (\beta + 1)R\,i_b, \qquad v_\text{in} = r_\pi i_b + (\beta + 1)R\,i_b .
$$

The ratio gives the gain, and $v_\text{in}/i_b$ the resistance at the base:

$$
A_v = \frac{(\beta + 1)R}{r_\pi + (\beta + 1)R}, \qquad R_\text{in} = R_B \parallel \left[r_\pi + (\beta + 1)R\right] .
$$

The gain is positive and below $1$: the emitter follows the base. The resistance in the emitter appears multiplied by $\beta + 1$ at the base. In the other direction it is divided. Set $v_s = 0$; the base then sees $R_s \parallel R_B$ to ground, and a test voltage $v_x$ at the emitter drives a base current $v_x/(r_\pi + R_s \parallel R_B)$ and $\beta + 1$ times as much through the transistor. Hence

$$
R_\text{out} = R_E \parallel r_o \parallel \frac{r_\pi + R_s \parallel R_B}{\beta + 1} .
$$

High input and low output resistance make a **buffer**, placed between a weak source and a heavy load.

## Common base

The base is at signal ground, the input is the emitter and the output is the collector. Now $v_{be} = -v_\text{in}$: raising the emitter turns the transistor down. Neglecting $r_o$,

$$
v_\text{out} = -g_mv_{be}\,(R_C \parallel R_L) = +g_mv_\text{in}\,(R_C \parallel R_L)
\quad\Rightarrow\quad A_v = +g_m\,(R_C \parallel R_L) .
$$

The size of the gain is that of the common emitter, without inversion. The source, however, must supply the whole emitter current $(g_m + 1/r_\pi)v_\text{in}$, so

$$
R_\text{in} = R_E \parallel \frac{r_\pi}{\beta + 1} \approx \frac{1}{g_m}, \qquad R_\text{out} \approx R_C .
$$

Nearly all of the signal current that enters the emitter leaves at the collector. The stage is a current buffer: it takes current at a low resistance and delivers it at a high one.

## Worked example

Use the stage of the [biasing page](transistor-biasing.md): $R_B = 8.25\unit{k\Omega}$, $R_C = 4.7\unit{k\Omega}$, $R_E = 1.0\unit{k\Omega}$, $\beta = 100$, with $g_m = 49.8\unit{mS}$, $r_\pi = 2.01\unit{k\Omega}$ and $r_o = 81.4\unit{k\Omega}$. The source has $R_s = 1.0\unit{k\Omega}$ and the load is $R_L = 10\unit{k\Omega}$.

For the common emitter, $r_o \parallel R_C \parallel R_L = 3.08\unit{k\Omega}$, so

$$
A_v = -49.76\unit{mS}\cdot3.076\unit{k\Omega} = -153, \qquad R_\text{in} = 8.25 \parallel 2.01 = 1.62\unit{k\Omega},
$$

and the overall gain is $-153\cdot1.616/2.616 = -94.6$. The complete set, solved with $r_o$ included in every stage, is

| stage | $A_v$ | $R_\text{in}$ | $R_\text{out}$ | overall gain |
|---|---|---|---|---|
| common emitter | $-153$ | $1.62\unit{k\Omega}$ | $4.44\unit{k\Omega}$ | $-94.6$ |
| same, $R_E$ not bypassed | $-3.10$ | $7.61\unit{k\Omega}$ | $4.69\unit{k\Omega}$ | $-2.74$ |
| common collector | $0.978$ | $7.57\unit{k\Omega}$ | $27.9\unit{\Omega}$ | $0.864$ |
| common base | $153$ | $20.2\unit{\Omega}$ | $4.69\unit{k\Omega}$ | $3.04$ |

The common base has the same $A_v$ as the common emitter in size, but it loads the $1\unit{k\Omega}$ source so heavily that only $2\%$ of $v_s$ reaches its input. The simple ratio $(R_C \parallel R_L)/R_E = 3.20$ predicts the unbypassed stage within about $3\%$.

Now lower the load to $100\unit{\Omega}$. The overall gain of the common emitter falls in size from $94.6$ to $3.01$, a factor of about $31$. That of the follower falls only from $0.864$ to $0.678$. This is why a follower often comes after a gain stage.

## Field-effect counterparts

The common-source, common-drain (source follower) and common-gate stages use the same circuits with $\beta \to \infty$, since the gate draws no current at low frequency. With $r_o$ neglected and $R_D$, $R_S$ the drain and source resistors:

| stage | $A_v$ | $R_\text{in}$ | $R_\text{out}$ |
|---|---|---|---|
| common source | $-g_m(R_D \parallel R_L)$ | $R_G$ | $R_D$ |
| common drain | $\dfrac{g_mR}{1 + g_mR}$, $R = R_S \parallel R_L$ | $R_G$ | $R_S \parallel \dfrac{1}{g_m}$ |
| common gate | $+g_m(R_D \parallel R_L)$ | $R_S \parallel \dfrac{1}{g_m}$ | $R_D$ |

$R_G$, the resistance of the gate bias network, can be of the order of megohms. The gain is usually lower: with $g_m = 2.19\unit{mS}$ and the same $R_C$ and $R_L$ values, the common source gives $-7.0$.

## Checks, mistakes and connections

- **Dimensions.** $g_mR$ is a conductance times a resistance, a pure number.
- **Limiting case.** With $R_L \to \infty$ and $R_C \to \infty$ (an ideal current-source load) the common-emitter gain tends to $-g_mr_o$, here about $-4000$. A larger gain than this is not available from this simple stage.
- **Quoting the gain without the load.** Without $R_L$ the example gives $-221$, not $-153$.
- **Forgetting that $R_\text{in}$ and $R_\text{out}$ can depend on the far side.** In the follower, $R_\text{in}$ contains $R_L$ and $R_\text{out}$ contains $R_s$.
- **Thinking that a gain below 1 is useless.** The follower increases current and power, not voltage.
- **Using the formulas for large signals.** They need $v_{be}$ of a few millivolts, and the output must stay clear of saturation and cut-off.

The formulas ignore capacitances. The [frequency response](amplifier-frequency-response.md) adds them, and shows that the large inverting gain of the common emitter costs bandwidth. Two matched transistors sharing their emitter current form the [differential amplifier](differential-amplifiers.md), the usual input stage of an [operational amplifier](../../electromagnetism/electronics/operational-amplifiers.md).
