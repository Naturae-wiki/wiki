---
id: electrical-engineering/power-electronics/boost-and-buck-boost-converters
title: "Boost and buck-boost converters"
summary: "Switching converters that raise or invert a voltage, their ideal conversion ratios, and how parasitic resistance limits the gain."
prerequisites: [electrical-engineering/power-electronics/buck-converter]
tags: [boost-converter, buck-boost-converter, power-electronics, switching-converter]
aliases: [convertitore boost, convertitore elevatore, convertitore buck-boost]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Boost converter"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Boost_converter
    license: CC-BY-SA-4.0
    note: "Checked for the boost only: the two switch states, zero mean inductor voltage, output rising with D, light-load discontinuous conduction, LED from one cell. Buck-boost and winding losses not covered."
---

A [buck converter](buck-converter.md) can only lower a voltage. A torch that lights a string of LEDs from one battery cell needs the opposite. A transformer cannot do this directly, because it does not work with a constant voltage. The trick is to use an inductor as a temporary store of energy. First connect it across the source, so that its current grows. Then break that path. The inductor current cannot stop at once, so the inductor develops whatever voltage is needed to push it along the remaining path, even into an output whose voltage is higher than that of the source.

A **boost converter** places the source in series with the inductor during this second phase, so the two voltages add. A **buck-boost converter** lets the inductor alone feed the output. The output can then be larger or smaller than the input, and in the basic circuit its sign is reversed. Both use the same four parts as the buck converter: a switch, a diode, an inductor and a capacitor.

## The two circuits and their states

The switch S is closed for a time $DT$ in every period $T = 1/f$, where $f$ is the switching frequency (in $\mathrm{Hz}$) and $D$ is the duty cycle, between 0 and 1. The input is $V_\text{in}$, the output $V_o$, the load resistance $R$ (in $\mathrm{\Omega}$), the load current $I_o = V_o/R$, the inductance $L$ (in $\mathrm{H}$) and the output capacitance $C$ (in $\mathrm{F}$). Assume ideal parts, a periodic steady state, a small output ripple and **continuous conduction**, which means that the inductor current never stays at zero.

- **Boost, switch closed.** The inductor is directly across the source, so $v_L = V_\text{in}$ and its current rises. The diode is reverse biased, and the capacitor alone supplies the load.
- **Boost, switch open.** The current flows through the diode to the output, and $v_L = V_\text{in} - V_o$. For $V_o > V_\text{in}$ this is negative, so the current falls.
- **Buck-boost, switch closed.** Again $v_L = V_\text{in}$ and the capacitor feeds the load.
- **Buck-boost, switch open.** The inductor current continues downwards through $L$ and returns through the load and the diode. It enters the load at the lower terminal, so the output is negative with respect to the common rail: $v_L = V_o < 0$.

![Top: boost and inverting buck-boost circuits with switch S, diode D, inductor, capacitor and load. Bottom: voltage gain against duty cycle in continuous conduction. The ideal gains grow without limit as the duty cycle approaches 1. With inductor resistance the boost gain has a maximum, marked by a dot: 7.7 for a resistance ratio of 1/240 and 2.5 for 1/25.](../../../figures/electrical-engineering/power-electronics/boost-and-buck-boost-gain.svg)

## Ideal conversion ratios

In the steady state the inductor current repeats every period, so the mean of $v_L = L\,\dd i_L/\dd t$ is zero. This is the volt-second balance used for the buck converter. For the boost converter,

$$
V_\text{in}\,DT + (V_\text{in} - V_o)(1-D)T = 0
\quad\Longrightarrow\quad
\frac{V_o}{V_\text{in}} = \frac{1}{1-D} .
$$

For the buck-boost converter,

$$
V_\text{in}\,DT + V_o\,(1-D)T = 0
\quad\Longrightarrow\quad
\frac{V_o}{V_\text{in}} = -\frac{D}{1-D} .
$$

Its magnitude is below 1 for $D < 1/2$ and above 1 for $D > 1/2$.

The capacitor gives a second balance: its mean current is zero. The diode conducts only while the switch is open, so it delivers a mean current $(1-D)I_L$, where $I_L$ is the mean inductor current. This must equal the load current:

$$
I_L = \frac{|I_o|}{1-D} .
$$

This holds for both circuits. In the boost converter $I_L$ is also the input current. Multiplying gives $V_\text{in}I_L = V_o I_o$: the power is conserved, and a higher voltage is paid for with a larger input current.

The ripples follow from the closed state, when $v_L = V_\text{in}$ and the capacitor alone supplies the load:

$$
\Delta I = \frac{V_\text{in}D}{Lf},
\qquad
\Delta V_o = \frac{|I_o|\,D}{fC} .
$$

## Why the gain has a limit

The ideal formula promises any gain, given a duty cycle close enough to 1. A real inductor has a winding resistance $R_L$, which we now include in the boost converter. If the current ripple is small, the inductor resistance drops $R_LI_L$ in both states. Volt-second balance becomes

$$
D\,(V_\text{in} - R_LI_L) + (1-D)(V_\text{in} - R_LI_L - V_o) = 0
\quad\Longrightarrow\quad
V_\text{in} = R_LI_L + (1-D)V_o .
$$

Capacitor balance is unchanged, so $I_L = V_o/[(1-D)R]$. Insert it and solve for the ratio:

$$
\frac{V_o}{V_\text{in}} = \frac{1-D}{(1-D)^2 + R_L/R} .
$$

Write $x = 1-D$ and $r = R_L/R$. The inverse ratio is $x + r/x$, whose derivative $1 - r/x^2$ vanishes at $x = \sqrt r$. Hence

$$
\left(\frac{V_o}{V_\text{in}}\right)_\text{max} = \frac12\sqrt{\frac{R}{R_L}}
\quad\text{at}\quad D = 1 - \sqrt{\frac{R_L}{R}} .
$$

Beyond this point a longer closed time *lowers* the output. The inductor current grows, its resistance takes most of the input voltage, and too little time remains to pass energy to the output. The efficiency is $V_oI_o/(V_\text{in}I_L) = 1/(1 + r/x^2)$. At the maximum gain it is only one half. Useful designs therefore stay well below the maximum. The resistance of the switch and the voltage drop of the diode lower the gain further.

## Worked example: 5 V to 12 V

Take $V_\text{in} = 5\unit{V}$, $V_o = 12\unit{V}$, $I_o = 1\unit{A}$ (so $R = 12\unit{\Omega}$), $f = 500\unit{kHz}$, $L = 10\unit{\mu H}$ and $C = 22\unit{\mu F}$. First treat the parts as ideal.

- **Duty cycle:** $D = 1 - 5/12 = 0.583$.
- **Inductor current:** the mean is $1/0.417 = 2.4\unit{A}$, not $1\unit{A}$. The ripple is $\Delta I = 5\times0.583/(10^{-5}\times5\times10^5) = 0.583\unit{A}$, so the peak is $2.69\unit{A}$. The switch and the inductor must tolerate it.
- **Output ripple:** $\Delta V_o = 1\times0.583/(5\times10^5\times2.2\times10^{-5}) = 53\unit{mV}$, or 0.44% of the output.
- **Limit of continuous conduction:** the mean inductor current equals $\Delta I/2$ when $I_o = 0.417\times0.292 = 0.122\unit{A}$.

Now add $R_L = 50\unit{m\Omega}$, so $r = 1/240$. With the duty cycle unchanged, the output falls to $11.7\unit{V}$. Solving the quadratic $x^2 - x/2.4 + r = 0$ and taking the larger root gives $D = 0.594$ to restore $12\unit{V}$. Then $I_L = 2.46\unit{A}$, the winding dissipates $0.30\unit{W}$ and the efficiency is 97.5%. The other root, $D = 0.990$, also gives $12\unit{V}$, but with an efficiency of 2.5%. The maximum gain is $7.7$ at $D = 0.935$, so this circuit could not exceed $39\unit{V}$ into $12\unit{\Omega}$.

A buck-boost converter that makes $-12\unit{V}$ from the same input needs $D = 12/17 = 0.706$. Its mean inductor current is $3.4\unit{A}$, and its open switch must block $V_\text{in} + |V_o| = 17\unit{V}$. The boost switch blocks only $12\unit{V}$.

**Checks.** The unit of $\Delta V_o$ is $\mathrm{A\,s/F} = \mathrm{V}$. At $D = 0$ the ideal boost gives $V_o = V_\text{in}$, because the source feeds the load through the inductor and the diode. The buck-boost gives zero there, because its switch never connects the source. For $R_L \to 0$ the loaded formula returns $1/(1-D)$.

## Common mistakes and limits

- **Running a boost converter without a load at fixed $D$.** Conduction becomes discontinuous and the formula fails. Every cycle still sends a packet of energy to the capacitor, so with ideal parts the voltage climbs until something breaks down. A controller or a protective circuit must stop it.
- **Sizing the inductor for the load current.** In both circuits it carries $1/(1-D)$ times that current.
- **Expecting the switch to turn off a short circuit.** In the basic boost converter there is a path from source to load through $L$ and the diode even when S is open. The output cannot be brought to zero, and an output fault needs separate protection.
- **Using the buck ripple formula.** In a buck converter the inductor feeds the output all the time. Here the output current through the diode is chopped, so the capacitor has a harder task.
- **Assuming that more $D$ means more output at once.** When $D$ is raised, the diode conducts for a shorter time, and the output first dips. It rises only after the inductor current has grown. In the linear model this is a zero in the right half-plane, discussed in [poles and zeros](../../signals-and-systems/linear-systems/poles-and-zeros.md). It limits the speed of the [feedback loop](../../control-engineering/classical-control/feedback-control-systems.md).

The losses in the diode and the transistor are treated in [power semiconductor switches](power-semiconductor-switches.md). When a large ratio or electrical separation is required, a transformer is added: the flyback converter in [isolated DC-DC converters](isolated-dc-dc-converters.md) is a buck-boost converter whose inductor has two windings.
