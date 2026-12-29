---
id: electrical-engineering/circuit-analysis/laplace-circuit-analysis
title: "Circuits in the Laplace domain"
summary: "Replacing inductors and capacitors by impedances in s, with their initial conditions as sources, to find transients and transfer functions by algebra."
prerequisites: [electrical-engineering/circuit-analysis/nodal-and-mesh-analysis, electromagnetism/circuits/impedance, analysis/fourier-analysis-and-transforms/laplace-transform]
tags: [circuits, laplace-transform, transients, transfer-function]
aliases: [circuiti nel dominio di Laplace, metodo simbolico di Laplace, analisi dei transitori]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Laplace transform"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Laplace_transform
    license: CC-BY-SA-4.0
    note: "Checked: derivative rule sF(s) - f(0-), unchanged resistor, and initial conditions entering s-domain circuits as sources."
---

When a switch closes, the voltages and currents of a circuit with inductors and capacitors do not jump to their final values. They pass through a transient, described by a differential equation. One can write that equation, solve it and fit the constants to the initial state, but the work grows quickly with the number of components. The Laplace method moves the transformation one step earlier: instead of transforming the equation, it transforms the **circuit**. Each inductor and capacitor becomes an [impedance](../../electromagnetism/circuits/impedance.md) that depends on a variable $s$, and the energy it stores at the start becomes a source. What is left can be solved like a network of resistors.

## Elements in the s domain

The one-sided [Laplace transform](../../analysis/fourier-analysis-and-transforms/laplace-transform.md) of a voltage $v(t)$ is

$$
V(s) = \int_{0^-}^{\infty} v(t)\,e^{-st}\,\dd t, \qquad s = \sigma + \mathrm j\omega ,
$$

with $s$ in $\mathrm{s^{-1}}$ and $\mathrm j$ the imaginary unit. The transform of a voltage is in $\mathrm{V\,s}$, that of a current in $\mathrm{A\,s}$. The lower limit $0^-$ is the instant just before the switch acts. Two properties are needed. The transform is linear, so Kirchhoff's laws hold for transforms exactly as they do for the signals. The derivative rule says that $\dot f(t)$ transforms into $sF(s) - f(0^-)$.

Apply them to the three elements, with the current entering the terminal marked positive.

**Resistor.** From $v = Ri$ follows $V(s) = R\,I(s)$. Nothing changes.

**Inductor.** From $v = L\,\dd i/\dd t$, with $i_0 = i(0^-)$,

$$
V(s) = sL\,I(s) - L\,i_0 .
$$

This is an impedance $sL$ in series with a voltage source $L\,i_0$, whose polarity *drives* current in the direction of $i_0$.

**Capacitor.** From $i = C\,\dd v/\dd t$, with $v_0 = v(0^-)$, comes $I(s) = sC\,V(s) - C\,v_0$. Solving for the voltage,

$$
V(s) = \frac{1}{sC}\,I(s) + \frac{v_0}{s} .
$$

This is an impedance $1/sC$ in series with a voltage source $v_0/s$, which is the transform of a constant voltage $v_0$ applied from $t=0$.

For nodal analysis the parallel forms are handier. Divide the inductor equation by $sL$: $I = V/sL + i_0/s$, an impedance in parallel with a current source $i_0/s$. The capacitor equation is already in this form, with a source $C\,v_0$ that pushes current towards the positive terminal.

With zero initial state, series impedances add and parallel admittances add, as for resistors.

## The procedure

1. Find the state just before switching: every inductor current and every capacitor voltage.
2. Draw the circuit for $t>0$ with impedances, initial sources and transformed inputs. A constant $V_0$ switched on at $t=0$ becomes $V_0/s$.
3. Solve for the wanted transform by [nodal or mesh analysis](nodal-and-mesh-analysis.md).
4. Expand in partial fractions and return to the time domain with known pairs.

For step 4 most circuits need three pairs, valid for $t\ge0$:

$$
\frac{1}{s+a} \leftrightarrow e^{-at}, \qquad
\frac{\omega_d}{(s+\alpha)^2+\omega_d^2} \leftrightarrow e^{-\alpha t}\sin\omega_d t, \qquad
\frac{s+\alpha}{(s+\alpha)^2+\omega_d^2} \leftrightarrow e^{-\alpha t}\cos\omega_d t .
$$

## Worked example: switching a series RLC circuit

A source $V_0 = 10\unit{V}$ is connected at $t=0$ to $R = 120\unit{\Omega}$, $L = 10\unit{mH}$ and $C = 1\unit{\mu F}$ in series. The capacitor is already charged to $v_0 = 4\unit{V}$ and the initial current is $i_0 = 0$. Find the current and the capacitor voltage.

![Top: the series circuit in the s domain, with the sources that represent the initial current $i_0$ and the initial capacitor voltage $v_0$ in red. Bottom: the solution for the worked example. The capacitor voltage starts at 4 V, overshoots to 10.57 V and settles at 10 V; the current (dashed, divided by 5 to fit the scale) starts and ends at zero.](../../../figures/electrical-engineering/circuit-analysis/laplace-rlc-circuit-and-transient.svg)

Kirchhoff's voltage law around the single mesh, for a general initial state, is

$$
V_s + L\,i_0 - \frac{v_0}{s} = \left(R + sL + \frac{1}{sC}\right) I .
$$

Put $V_s = V_0/s$ and $i_0 = 0$, then multiply numerator and denominator by $s/L$:

$$
I(s) = \frac{(V_0 - v_0)/L}{s^2 + \dfrac RL\,s + \dfrac1{LC}} = \frac{600}{s^2 + 12\,000\,s + 10^8} ,
$$

in SI units. Completing the square, the denominator is $(s+6000)^2 + 8000^2$, because $6000^2 + 8000^2 = 10^8$. The poles are $-6000 \pm \mathrm j\,8000\unit{s^{-1}}$: decay rate $\alpha = 6000\unit{s^{-1}}$, oscillation at $\omega_d = 8000\unit{rad/s}$. Since $600 = 0.075\cdot8000$, the second pair gives

$$
i(t) = 0.075\,e^{-6000t}\sin(8000t)\unit{A} .
$$

The capacitor voltage includes its initial source, $V_C = v_0/s + I/sC$. With $1/C = 10^6\unit{F^{-1}}$,

$$
V_C(s) = \frac4s + \frac{6\times10^8}{s\,(s^2 + 12\,000\,s + 10^8)}
= \frac4s + 6\left[\frac1s - \frac{s + 12\,000}{(s+6000)^2 + 8000^2}\right] .
$$

The bracket can be checked by putting it over a common denominator: the numerator is $s^2 + 12\,000s + 10^8 - s^2 - 12\,000s = 10^8$. Now split $s + 12\,000 = (s+6000) + 0.75\cdot8000$ and use the pairs:

$$
v_C(t) = 10 - 6\,e^{-6000t}\left[\cos(8000t) + 0.75\sin(8000t)\right]\unit{V} .
$$

The current is largest at $t = 0.116\unit{ms}$, where it is $29.9\unit{mA}$. The voltage peaks when the current next crosses zero, at $8000t = \pi$, or $t = 0.393\unit{ms}$, with $v_C = 10 + 6\,e^{-2.356} = 10.57\unit{V}$.

## Checking without inverting

Two limits test a transform before any inversion. For a transform that is a ratio of polynomials with the numerator of lower degree, the **initial value theorem** gives $f(0^+) = \lim_{s\to\infty} sF(s)$. If in addition all poles of $sF(s)$ have negative real part, the **final value theorem** gives $f(\infty) = \lim_{s\to0} sF(s)$. In the example, $sV_C = 4 + 6\times10^8/(s^2 + 12\,000s + 10^8)$ tends to $4\unit{V}$ for large $s$ and to $4 + 6 = 10\unit{V}$ for $s\to0$. Both are right: the capacitor voltage cannot jump under a finite current, and in the final steady state no current flows.

Dimensions help too. Both $sL$ and $1/sC$ are in ohms, so they can be added to $R$. A sum such as $R + L$ or $1 + s$ signals a lost factor, unless numerical values have already been inserted.

## Transfer functions and the link with phasors

Set the initial state to zero. The output is then proportional to the input, and their ratio, the **transfer function**, depends on the circuit alone. For the capacitor voltage of the series circuit it is a voltage divider:

$$
H(s) = \frac{V_C(s)}{V_s(s)} = \frac{1/sC}{R + sL + 1/sC} = \frac{1}{LC\,s^2 + RC\,s + 1} .
$$

Its poles are those found above. They depend on $R$, $L$ and $C$ and not on the source, so the same decay and the same oscillation appear whatever input excites the circuit from rest, unless a zero of the input's transform cancels a pole.

If all poles have negative real part, the transients die out, and under a sinusoidal source the steady state is described by $H(\mathrm j\omega)$: the impedances $sL$ and $1/sC$ become the familiar $\mathrm j\omega L$ and $1/\mathrm j\omega C$. At $\omega = 10^4\unit{rad/s}$ the example gives $H = 1/(\mathrm j\omega RC) = -0.83\,\mathrm j$: an output of $0.83$ times the input amplitude, lagging by $90^\circ$. Phasors describe this steady state alone, while the Laplace method gives transient and steady state together.

## Common mistakes and limits

- **Leaving out the initial source of the capacitor.** $I/sC$ is only the *change* of voltage. The voltage across the real capacitor includes $v_0/s$.
- **Wrong polarity.** The inductor source $L\,i_0$ aids the initial current. The capacitor source has the same polarity as $v_0$.
- **Final value theorem where it does not apply.** With $R=0$ the voltage oscillates for ever and has no limit, yet $sV_C(s)$ still tends to a finite number as $s\to0$.
- **Using $H(s)$ with a charged circuit.** The transfer function assumes zero initial state. Otherwise add the response to the initial sources, by superposition.
- **Nonlinear or time-varying elements.** A diode, or a switch that keeps operating, has no fixed impedance in $s$. Between two switching instants the method may still be used, restarting with new initial values.

## Connections

The result agrees with the direct solution of the differential equation for [RLC circuits](../../electromagnetism/circuits/rlc-circuits.md). The ideas extend beyond circuits: [transfer functions](../../signals-and-systems/linear-systems/transfer-functions.md) describe any linear time-invariant system, and [poles and zeros](../../signals-and-systems/linear-systems/poles-and-zeros.md) show its behaviour at a glance. In electronics the same impedances are used to design [active filters](../analog-electronics/active-filters.md).
