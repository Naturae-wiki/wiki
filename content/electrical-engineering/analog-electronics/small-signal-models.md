---
id: electrical-engineering/analog-electronics/small-signal-models
title: "Small-signal transistor models"
summary: "Linearising a transistor around its operating point: transconductance, input and output resistance, and the hybrid-pi equivalent circuit."
prerequisites: [electrical-engineering/analog-electronics/transistor-biasing]
tags: [transistor, small-signal, hybrid-pi, transconductance, analog-electronics]
aliases: ["modello per piccoli segnali", "circuito equivalente a pi greco ibrido", "transconduttanza"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Hybrid-pi model"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Hybrid-pi_model
    license: CC-BY-SA-4.0
    note: "Compared: gm = IC/VT, r_pi = beta/gm, ro = (VA + VCE)/IC, thermal voltage, and for the MOSFET gm = 2 ID/Vov and the output resistance."
  - title: "Small-signal model"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Small-signal_model
    license: CC-BY-SA-4.0
    note: "Compared: notation for bias, signal and total quantities, first-order expansion (tangent) at the Q point, parameters that depend on the bias."
---

A transistor is a strongly nonlinear device: its collector current depends exponentially on the base-emitter voltage. Yet a good amplifier returns an enlarged copy of its input, which is the behaviour of a linear circuit. The two facts are compatible because the signal is small. [Biasing](transistor-biasing.md) puts the transistor at a resting point $Q$, and the signal moves it only slightly around that point. Over a short enough stretch, a curve is almost the same as its tangent. If we replace the curve by the tangent, the transistor becomes a few resistors and one controlled source, and ordinary linear circuit analysis gives the gain. This replacement is the **small-signal model**.

## Splitting bias and signal

Write each quantity as a constant plus a small change. Capital letters denote the bias values and lower-case letters the changes:

$$
v_{BE} = V_{BE} + v_{be}, \qquad i_C = I_C + i_c, \qquad i_B = I_B + i_b, \qquad v_{CE} = V_{CE} + v_{ce} .
$$

Voltages are in $\mathrm{V}$ and currents in $\mathrm{A}$. In the active region an npn bipolar transistor obeys, to a good approximation,

$$
i_C = I_S\,e^{v_{BE}/V_T}\left(1 + \frac{v_{CE}}{V_A}\right), \qquad i_B = \frac{I_S}{\beta}\,e^{v_{BE}/V_T} .
$$

Here $I_S$ is a constant of the device, $\beta$ is the current gain, and $V_T = k_BT/q$ is the thermal voltage, with $k_B$ the Boltzmann constant, $T$ the absolute temperature and $q$ the elementary charge. At $300\unit{K}$, $V_T = 25.85\unit{mV}$. The **Early voltage** $V_A$, typically tens of volts or more, describes the slight upward slope of the output curves.

The current $i_C$ is a function of two voltages. To first order, its change is

$$
i_c = \left.\frac{\partial i_C}{\partial v_{BE}}\right|_Q v_{be} + \left.\frac{\partial i_C}{\partial v_{CE}}\right|_Q v_{ce} .
$$

The partial derivatives are evaluated at $Q$, so they are constants. The model consists of these constants.

## The three parameters

**Transconductance.** Differentiating the exponential brings down a factor $1/V_T$ and leaves the current itself:

$$
g_m = \left.\frac{\partial i_C}{\partial v_{BE}}\right|_Q = \frac{I_C}{V_T} .
$$

It is measured in siemens, $1\unit{S} = 1\unit{A/V}$. It depends on the bias current and the temperature, and on nothing else in this model: neither $\beta$ nor the size of the transistor appears.

**Input resistance.** The base current changes by $i_b = (I_B/V_T)\,v_{be}$. Since $I_B = I_C/\beta$ (neglecting the small Early correction),

$$
r_\pi = \frac{v_{be}}{i_b} = \frac{V_T}{I_B} = \frac{\beta}{g_m} .
$$

**Output resistance.** Differentiate with respect to $v_{CE}$, then use the expression of $I_C$ to eliminate the exponential:

$$
\frac{1}{r_o} = \left.\frac{\partial i_C}{\partial v_{CE}}\right|_Q = \frac{I_S\,e^{V_{BE}/V_T}}{V_A} = \frac{I_C}{V_A + V_{CE}}
\quad\Rightarrow\quad r_o = \frac{V_A + V_{CE}}{I_C} \approx \frac{V_A}{I_C} .
$$

The approximation holds for $V_{CE} \ll V_A$.

## The hybrid-pi circuit

The linear equations are now

$$
i_b = \frac{v_{be}}{r_\pi}, \qquad i_c = g_m v_{be} + \frac{v_{ce}}{r_o} .
$$

They can be read as a circuit. Between base and emitter there is a resistor $r_\pi$. Between collector and emitter there is a current source $g_mv_{be}$, controlled by the base-emitter voltage, in parallel with $r_o$. This is the **hybrid-pi model**, on the right of the figure.

![Left: collector current against the change of base-emitter voltage from its bias value, for a bias current of 1.29 mA at 300 K, with the tangent at the operating point Q. The tangent meets the axis one thermal voltage, 25.85 mV, to the left of Q, because its slope is the current divided by that voltage. Right: the hybrid-pi circuit that represents the tangent.](../../../figures/electrical-engineering/analog-electronics/tangent-and-hybrid-pi.svg)

Because $g_mv_{be} = g_mr_\pi i_b = \beta i_b$, the source can equally be described as controlled by the base current.

Seen from the emitter, with the base held constant and $r_o$ neglected, the same circuit shows a much smaller resistance. The emitter carries the base current and the collector current together, $\beta + 1$ times the base current, so the resistance is $r_\pi/(\beta + 1) \approx 1/g_m$. This value reappears in every stage driven or loaded at the emitter.

To analyse a whole amplifier, the rest of the circuit must also be reduced to changes:

1. Find $Q$ with the direct-current circuit and compute $g_m$, $r_\pi$, $r_o$.
2. Set every constant source to zero change: an ideal voltage supply becomes a short circuit to ground, an ideal current source an open circuit.
3. Replace large coupling and bypass capacitors by short circuits, if their impedance is negligible at the signal frequency.
4. Replace the transistor by its model and solve the linear circuit.

## Worked example

Take the divider-biased stage of the [biasing page](transistor-biasing.md): $I_C = 1.286\unit{mA}$, $V_{CE} = 4.66\unit{V}$, $\beta = 100$. Assume $V_A = 100\unit{V}$ and $T = 300\unit{K}$. Then

$$
g_m = \frac{1.286\unit{mA}}{25.85\unit{mV}} = 49.8\unit{mS}, \qquad r_\pi = \frac{100}{49.8\unit{mS}} = 2.01\unit{k\Omega},
$$

$$
r_o = \frac{104.66\unit{V}}{1.286\unit{mA}} = 81.4\unit{k\Omega} .
$$

A change $v_{be} = 5\unit{mV}$ with $v_{ce} = 0$ gives $i_c = 49.8\cdot5\unit{\mu A} = 249\unit{\mu A}$ and $i_b = 2.49\unit{\mu A}$.

**How small is small?** The exact change follows from the exponential:

$$
i_c = I_C\left(e^{v_{be}/V_T} - 1\right) = g_mv_{be}\left(1 + \frac{v_{be}}{2V_T} + \dots\right) .
$$

So the relative error of the tangent is about $v_{be}/(2V_T)$:

| $v_{be}$ | exact $i_c$ | linear $i_c$ | exact / linear |
|---|---|---|---|
| $1\unit{mV}$ | $50.7\unit{\mu A}$ | $49.8\unit{\mu A}$ | $1.02$ |
| $5\unit{mV}$ | $274\unit{\mu A}$ | $249\unit{\mu A}$ | $1.10$ |
| $10\unit{mV}$ | $608\unit{\mu A}$ | $498\unit{\mu A}$ | $1.22$ |
| $-10\unit{mV}$ | $-413\unit{\mu A}$ | $-498\unit{\mu A}$ | $0.83$ |

The condition is $v_{be} \ll 2V_T \approx 52\unit{mV}$: a few millivolts, not a few volts. Positive and negative swings have errors of opposite kind, so a larger sine wave comes out stretched on one side and flattened on the other.

## Field-effect transistors

The same steps apply to a MOSFET in saturation, where $i_D = \tfrac12k(v_{GS} - V_\text{t})^2$, with $k$ in $\mathrm{A/V^2}$ and $V_\text{t}$ the threshold voltage. Call $V_\text{ov} = V_{GS} - V_\text{t}$ the overdrive voltage. Then

$$
g_m = kV_\text{ov} = \frac{2I_D}{V_\text{ov}} = \sqrt{2kI_D} .
$$

The insulated gate draws practically no current at low frequency, so $r_\pi$ is replaced by an open circuit. An output resistance $r_o$ remains, of the order of a voltage similar to $V_A$ divided by $I_D$.

For the example with $k = 2\unit{mA/V^2}$ and $I_D = 1.20\unit{mA}$, $V_\text{ov} = 1.10\unit{V}$ and $g_m = 2.19\unit{mS}$. A bipolar transistor at the same current has $46.5\unit{mS}$, about $21$ times more. In exchange, the MOSFET stays nearly linear for a larger input: the condition becomes $v_{gs} \ll 2V_\text{ov}$.

## Checks, mistakes and connections

- **Dimensions.** $I_C/V_T$ is a current over a voltage, a conductance; $\beta/g_m$ and $V_A/I_C$ are resistances.
- **Limiting case.** For $V_A \to \infty$ the output curves are flat and $r_o \to \infty$: the collector is an ideal controlled current source.
- **Scaling.** Doubling $I_C$ doubles $g_m$ and halves both resistances, at fixed $\beta$ and $V_A$. The product $g_mr_o \approx V_A/V_T$ hardly changes.
- **Using $V_{BE}/I_B$ as input resistance.** That ratio of bias values is not the slope of the curve. Here it is $0.7\unit{V}/12.9\unit{\mu A} = 54\unit{k\Omega}$, far from $2.01\unit{k\Omega}$.
- **Reversing the source for a pnp transistor.** With the same definitions of $v_{be}$ and $i_c$ (into the collector), the circuit is identical for npn and pnp. Only the bias quantities change sign, so $g_m = |I_C|/V_T$.
- **Reading bias values from the model.** It contains only changes. Whether the transistor is active, or whether the output clips, must be checked on the original circuit.

The model as given holds at low frequency. At high frequency capacitances must be added between base and emitter and between base and collector; they limit the [frequency response of amplifiers](amplifier-frequency-response.md). At low and medium frequencies the three parameters suffice to compute the gain and the resistances of [single-stage amplifiers](single-stage-amplifiers.md) and of [differential amplifiers](differential-amplifiers.md).
