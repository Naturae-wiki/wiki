---
id: electrical-engineering/analog-electronics/differential-amplifiers
title: "Differential amplifiers and current mirrors"
summary: "The matched transistor pair that amplifies a difference and rejects what is common, biased and loaded by current mirrors."
prerequisites: [electrical-engineering/analog-electronics/single-stage-amplifiers]
tags: [differential-amplifier, current-mirror, common-mode-rejection, analog-electronics]
aliases: ["amplificatore differenziale", "coppia differenziale", "specchio di corrente"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Differential amplifier"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Differential_amplifier
    license: CC-BY-SA-4.0
    note: "Checked: definition of CMRR, common-mode gain falls as the tail resistance rises, mirror load adds the two signal currents, a change above about 100 mV turns one transistor off."
---

Many signals arrive on two wires, and only the voltage *between* the wires carries information. Both wires also pick up the same interference, or sit at the same unwanted constant voltage. A **differential amplifier** responds to the difference and largely ignores what is common. Its heart is a pair of equal transistors that share one constant current, like two people sharing a fixed sum of money: what one gains, the other loses. A difference between the inputs moves current from one side to the other. An equal change of both inputs gives neither side an advantage, so almost nothing happens. The constant current comes from a second useful circuit, the **current mirror**, which copies a current from one transistor to another.

## Differential and common-mode signals

Let $v_1$ and $v_2$ be the two input voltages, in $\mathrm{V}$, measured from ground. Define the **differential** and the **common-mode** input

$$
v_d = v_1 - v_2, \qquad v_{cm} = \frac{v_1 + v_2}{2},
\qquad\text{so that}\qquad v_1 = v_{cm} + \frac{v_d}{2}, \quad v_2 = v_{cm} - \frac{v_d}{2} .
$$

For small signals the output of a linear stage is $v_o = A_dv_d + A_{cm}v_{cm}$. The quality of the stage is its **common-mode rejection ratio**, a pure number often given in decibels:

$$
\mathrm{CMRR} = \left|\frac{A_d}{A_{cm}}\right|, \qquad \mathrm{CMRR_{dB}} = 20\log_{10}\left|\frac{A_d}{A_{cm}}\right| .
$$

![Left: a matched pair Q1, Q2 with collector resistors. The mirror Q4, Q3 copies the current of the reference resistor into the tail. Right: collector currents of the pair, as fractions of the tail current, against the differential input at 300 K, with large current gain. The dotted tangent at the centre reaches 0 and 1 at 51.7 mV on either side, twice the thermal voltage.](../../../figures/electrical-engineering/analog-electronics/differential-pair-and-current-split.svg)

## How the pair splits the current

Q1 and Q2 have the same saturation current $I_S$ and the same temperature. Their emitters are joined, so $v_{BE1} - v_{BE2} = v_1 - v_2 = v_d$. Neglect the Early effect. The exponential law $i_C = I_Se^{v_{BE}/V_T}$ of the [transistor](small-signal-models.md), with thermal voltage $V_T$, gives for the ratio of the currents

$$
\frac{i_{C1}}{i_{C2}} = e^{v_d/V_T} .
$$

The unknown emitter voltage has cancelled. If the current gain $\beta$ is large, the collector currents add up to the tail current, $i_{C1} + i_{C2} = I_\text{EE}$. Solving the two equations,

$$
i_{C1} = \frac{I_\text{EE}}{1 + e^{-v_d/V_T}}, \qquad i_{C2} = \frac{I_\text{EE}}{1 + e^{v_d/V_T}}, \qquad
i_{C1} - i_{C2} = I_\text{EE}\tanh\frac{v_d}{2V_T} .
$$

The common-mode voltage does not appear, as long as the tail current is constant and the transistors stay active. At $v_d = 0$ each side carries $I_\text{EE}/2$, so each transistor has $g_m = I_\text{EE}/(2V_T)$. For small $v_d$, $\tanh x \approx x$ and the difference of the currents is $g_mv_d$. The even powers of $v_d$ cancel, which makes the pair more linear than one transistor. At $v_d = 10\unit{mV}$, that is $5\unit{mV}$ per transistor, the tangent is only $1.2\%$ too high, against the $10\%$ error of a single transistor at $5\unit{mV}$. At $100\unit{mV}$, however, one side already takes $98\%$ of the current.

## Gains from half circuits

Now add the finite resistance $R_\text{EE}$, in $\Omega$, that the tail source has for signals. By symmetry the two cases separate.

**Differential input.** One transistor receives $+v_d/2$, the other $-v_d/2$. The currents change by opposite amounts, so the current in the tail and the voltage of the joined emitters do not change. That node is a signal ground. Each half is a [common-emitter stage](single-stage-amplifiers.md) with input $\pm v_d/2$:

$$
v_{c1} = -g_mR_C\frac{v_d}{2}, \quad v_{c2} = +g_mR_C\frac{v_d}{2}
\quad\Rightarrow\quad A_d = \frac{v_{c1} - v_{c2}}{v_d} = -g_mR_C .
$$

If the output is taken from one collector alone, the size of the gain is half of this. Here $r_o \gg R_C$ is assumed. The base current is $(v_d/2)/r_\pi$, so the input resistance between the bases is $v_d/i_b = 2r_\pi$.

**Common-mode input.** Both transistors receive $v_{cm}$ and change their currents equally, by $i_e$ each. The tail carries $2i_e$ and its voltage is $2R_\text{EE}i_e$. Each half therefore behaves as if it had its own emitter resistor $2R_\text{EE}$. From the common-emitter stage without bypass capacitor, for $\beta \gg 1$ and $2g_mR_\text{EE} \gg 1$,

$$
\frac{v_{c1}}{v_{cm}} = \frac{v_{c2}}{v_{cm}} \approx -\frac{R_C}{2R_\text{EE}} .
$$

With a single-ended output the rejection is the ratio of $g_mR_C/2$ to this value:

$$
\mathrm{CMRR} \approx g_mR_\text{EE} .
$$

A good pair needs a tail with a large resistance that still lets the bias current flow. An ordinary resistor can do that only with a very high supply voltage. A transistor can do it at a few volts.

## The current mirror

Join the collector and base of Q4 and send the reference current $I_\text{ref}$ into them. Q4 settles at the base-emitter voltage that carries this current. Q3 has the same base-emitter voltage and is an equal transistor, so its collector current is the same, $I_C$. The reference current must supply the collector of Q4 and both bases:

$$
I_\text{ref} = I_C + \frac{2I_C}{\beta} \quad\Rightarrow\quad \frac{I_\text{out}}{I_\text{ref}} = \frac{1}{1 + 2/\beta} .
$$

For $\beta = 100$ the ratio is $0.980$. The copy also rises slightly with the collector voltage of Q3, because its output resistance is $r_o \approx V_A/I_\text{out}$, with $V_A$ the Early voltage. This $r_o$ is the $R_\text{EE}$ of the pair.

A mirror made of pnp transistors can also replace the two collector resistors. It copies the signal current of Q1 to the output node, where it adds to the opposite current of Q2. The output current is then $g_mv_d$, the full value from a single output terminal, and it flows into the output resistances of Q2 and of the mirror transistor:

$$
|A_d| = g_m\,(r_{o,\text{pair}} \parallel r_{o,\text{mirror}}) .
$$

## Worked example

Take $I_\text{EE} = 1.0\unit{mA}$, $R_C = 10\unit{k\Omega}$, supplies of $\pm15\unit{V}$, $\beta = 100$, $V_A = 100\unit{V}$ and $V_T = 25.85\unit{mV}$.

1. Each transistor carries $0.50\unit{mA}$: $g_m = 19.3\unit{mS}$ and $r_\pi = 5.17\unit{k\Omega}$. The collectors rest at $15 - 0.50\cdot10 = 10\unit{V}$.
2. The differential gain is $A_d = -19.3\unit{mS}\cdot10\unit{k\Omega} = -193$, or $96.7$ in size from one collector. The input resistance is $10.3\unit{k\Omega}$.
3. The mirror gives $R_\text{EE} \approx 100\unit{V}/1.0\unit{mA} = 100\unit{k\Omega}$. The common-mode gain is $-10/(2\cdot100) = -0.050$.
4. The single-ended rejection is $19.3\unit{mS}\cdot100\unit{k\Omega} = 1.93\times10^3$, or $65.7$ dB.
5. The mirror needs $I_\text{ref} = 1.02\unit{mA}$. With $0.7\unit{V}$ across Q4, $R_\text{ref} = 29.3\unit{V}/1.02\unit{mA} = 28.7\unit{k\Omega}$.

A difference of $1\unit{mV}$ moves one collector by $97\unit{mV}$. A common change of $1\unit{V}$, a thousand times larger, moves it by only $50\unit{mV}$, and moves both collectors equally. With a pnp mirror as load, and the same $V_A$ assumed for its transistors, $r_o \approx 200\unit{k\Omega}$ on each side, and the gain rises to $19.3\unit{mS}\cdot100\unit{k\Omega} \approx 1900$.

## Checks, mistakes and limits

- **Dimensions.** $g_mR_C$ and $g_mR_\text{EE}$ are conductances times resistances, pure numbers.
- **Limiting case.** For $R_\text{EE} \to \infty$ the common-mode gain vanishes. For $v_d \to \pm\infty$ one side takes the whole tail current, and the output cannot change further.
- **"A symmetrical output rejects everything."** With perfect matching the common part of $v_{c1} - v_{c2}$ is zero. Real parts differ: a $1\%$ difference between the collector resistors here turns common-mode voltage into differential output with gain $5\times10^{-4}$, and limits the CMRR to about $112$ dB.
- **Forgetting the offset.** If the saturation currents differ by $1\%$, balance needs $v_d = V_T\ln1.01 = 0.26\unit{mV}$. This input offset voltage is amplified like a signal.
- **Using $V_T$ at different temperatures.** The cancellation assumes both transistors are equally warm, which is easier when they lie side by side on one chip.
- **Ignoring the common-mode range.** If $v_{cm}$ rises too close to the collector voltage, Q1 and Q2 saturate. If it falls too low, the tail transistor does.

The differential pair is a typical input stage of an [operational amplifier](../../electromagnetism/electronics/operational-amplifiers.md), and its second input is a natural place to return part of the output in [feedback amplifiers](feedback-amplifiers.md). With field-effect transistors the same symmetry argument holds, with the current split set by the square law instead of the exponential. How fast the pair can follow a signal is a question of [frequency response](amplifier-frequency-response.md).
