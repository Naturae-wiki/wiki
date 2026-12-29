---
id: electrical-engineering/power-electronics/buck-converter
title: "Buck converter"
summary: "The step-down switching converter: volt-second balance, inductor ripple, output ripple and the limit of continuous conduction."
prerequisites: [electromagnetism/circuits/rc-and-rl-circuits, electrical-engineering/power-electronics/power-semiconductor-switches]
tags: [buck-converter, power-electronics, switching-converter, ripple]
aliases: [convertitore buck, convertitore abbassatore, convertitore step-down]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: Buck converter
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Buck_converter
    license: CC-BY-SA-4.0
    note: "Checked: output voltage linear in the duty cycle, output ripple dV = dI T/(8C), conduction limit when the inductor current just reaches zero at the end of the cycle."
---

To obtain $5\unit{V}$ from a $12\unit{V}$ supply, one could drop the other $7\unit{V}$ across a transistor. At $1\unit{A}$ that transistor would turn $7\unit{W}$ into heat to deliver $5\unit{W}$. A **buck converter** avoids this waste. It connects the input to the output path fully, then disconnects it fully, many thousands of times a second. An ideal switch dissipates nothing in either state: when closed it has no voltage across it, and when open it carries no current.

The switched voltage jumps between $12\unit{V}$ and zero, but its *mean* can be set anywhere between them by choosing the fraction of time the switch is closed. An inductor and a capacitor then pass the mean to the load and hold back most of the switching component. The picture to keep in mind is a heavy flywheel pushed in regular bursts: its speed hardly changes between one push and the next. The inductor current plays the part of the speed.

## The circuit and its two states

The switch S, usually a MOSFET, closes for a time $DT$ in every period $T = 1/f$. Here $f$ is the switching frequency in $\mathrm{Hz}$ and $D$, a number between 0 and 1, is the **duty cycle**. The input is $V_\text{in}$, the output $V_o$, the inductance $L$ (in $\mathrm{H}$), the output capacitance $C$ (in $\mathrm{F}$) and the load current $I_o$ (in $\mathrm{A}$). Assume ideal components, a periodic steady state, and an output ripple so small that $V_o$ is constant when we compute the inductor current.

- **Switch closed, for $DT$.** The diode is reverse biased. The inductor has $V_\text{in}$ at one end and $V_o$ at the other, so $v_L = V_\text{in} - V_o > 0$ and its current rises.
- **Switch open, for $(1-D)T$.** The inductor current cannot jump, so it continues through the diode, which connects the left end of the inductor to the return rail. Now $v_L = -V_o$ and the current falls.

The diode is essential: it gives the current a path when the switch opens. Without it, the inductor would produce a large voltage across the opening switch. The choice of these devices is discussed in [power semiconductor switches](power-semiconductor-switches.md).

![Top: buck converter with switch S, diode D, inductor and output capacitor. Middle: inductor voltage in continuous conduction for 12 V in and 5 V out; the two shaded areas are equal. Bottom: inductor current with 10 microhenries at 500 kHz for three loads. At 0.1 A the current stops for part of the period, and the duty cycle has been reduced to 0.24 to keep 5 V.](../../../figures/electrical-engineering/power-electronics/buck-converter-waveforms.svg)

## Volt-second balance and the conversion ratio

The inductor obeys $v_L = L\,\dd i_L/\dd t$. Integrate over one period:

$$
\int_0^T v_L\,\dd t = L\left[i_L(T) - i_L(0)\right] .
$$

In the steady state the current repeats every period, so the right-hand side is zero. Hence the mean inductor voltage is zero. This is **volt-second balance**, and it holds for the inductor of any converter in periodic operation. Suppose that the current never falls to zero, which is **continuous conduction**. Then the two states above fill the whole period and

$$
(V_\text{in} - V_o)\,DT - V_o\,(1-D)\,T = 0
\quad\Longrightarrow\quad
V_o = D\,V_\text{in} .
$$

The terms in $DV_o$ cancel. The output depends on the duty cycle and the input, but not on the load, on $L$ or on $f$. With no losses, input and output power are equal, so the mean input current is $I_\text{in} = D I_o$: the converter lowers the voltage and raises the current, like an ideal transformer for direct current.

## Ripple in the inductor and at the output

While the switch is open the current falls at the rate $V_o/L$ for a time $(1-D)T$. The peak-to-peak inductor ripple is therefore

$$
\Delta I = \frac{V_o\,(1-D)}{L f} .
$$

The capacitor carries no mean current in the steady state, so the mean inductor current is $I_o$, and $i_L$ swings between $I_o - \Delta I/2$ and $I_o + \Delta I/2$.

If the capacitor impedance at $f$ is much lower than the load resistance, almost all the triangular ripple flows into $C$. The capacitor charges while $i_L > I_o$. That part of the waveform is a triangle of height $\Delta I/2$, and it lasts $T/2$, because each straight ramp crosses its mean at its midpoint. The charge delivered is the area of the triangle:

$$
\Delta Q = \frac12\cdot\frac{\Delta I}{2}\cdot\frac T2 = \frac{\Delta I}{8f},
\qquad
\Delta V_o = \frac{\Delta Q}{C} = \frac{\Delta I}{8 f C} .
$$

Inserting $\Delta I$ gives $\Delta V_o/V_o = (1-D)/(8LCf^2)$. The ripple falls as $1/f^2$, which is why a high switching frequency allows small components. The price is a switching loss that grows with $f$.

## The limit of continuous conduction

If the load current decreases, the triangle in the figure moves down without changing shape. Its lowest point touches zero when

$$
I_o = I_\text{crit} = \frac{\Delta I}{2} = \frac{V_o\,(1-D)}{2Lf} .
$$

Below this value the diode blocks the reverse current, $i_L$ stays at zero for part of each period, and conduction is **discontinuous**. A third interval appears, in which $v_L = 0$, and $V_o = DV_\text{in}$ no longer holds. To find the new ratio, note that the current starts from zero and reaches $I_\text{pk} = (V_\text{in}-V_o)D/(Lf)$. Volt-second balance says that the time from the start of the pulse to its end is $DT\,V_\text{in}/V_o$. The mean of the triangular pulse must equal the load current:

$$
I_o = \frac12\,I_\text{pk}\,\frac{D V_\text{in}}{V_o}
\quad\Longrightarrow\quad
\frac{V_o}{V_\text{in}} = \frac{D^2}{D^2 + 2LfI_o/V_\text{in}} .
$$

The output now depends on the load. When $I_o \to 0$ at a fixed $D$, it rises towards $V_\text{in}$. At $I_o = I_\text{crit}$ the formula gives back $D$, so the two descriptions join.

## Worked example: 12 V to 5 V

Take $V_\text{in} = 12\unit{V}$, $V_o = 5\unit{V}$, $I_o = 1\unit{A}$, $f = 500\unit{kHz}$, $L = 10\unit{\mu H}$ and $C = 22\unit{\mu F}$.

- **Duty cycle:** $D = 5/12 = 0.417$, so the switch is closed for $0.83\unit{\mu s}$ of each $2\unit{\mu s}$.
- **Inductor ripple:** $\Delta I = 5\times 0.583/(10^{-5}\times 5\times10^5) = 0.583\unit{A}$. The current peaks at $1.29\unit{A}$, and the inductor must not saturate at that value.
- **Output ripple:** $\Delta V_o = 0.583/(8\times 5\times10^5\times 2.2\times10^{-5}) = 6.6\unit{mV}$, about 0.13% of the output. The assumption of constant $V_o$ is justified.
- **Limit of continuous conduction:** $I_\text{crit} = 0.292\unit{A}$, a load of $17.1\unit{\Omega}$.

At a load of $0.1\unit{A}$ with the duty cycle left at $0.417$, the discontinuous formula gives $V_o = 8.1\unit{V}$, far above the target. A controller must reduce $D$ to $0.244$ to restore $5\unit{V}$.

**Checks.** The unit of $V/(Lf)$ is $\mathrm{V\,s/H} = \mathrm{A}$. For $D \to 1$ the switch stays closed, $V_o \to V_\text{in}$ and the ripple vanishes. For $D \to 0$ the output goes to zero. With $V_\text{in}$ fixed, $\Delta I = V_\text{in}D(1-D)/(Lf)$ is largest at $D = 1/2$.

## Common mistakes and limits

- **Using $V_o = DV_\text{in}$ at light load.** It requires continuous conduction. A lower load current, a smaller $L$ or a lower $f$ can break this condition.
- **Forgetting the diode drop.** With a drop $V_D$ the open-switch voltage is $-(V_o + V_D)$, and balance gives $D = (V_o+V_D)/(V_\text{in}+V_D)$. For $V_D = 0.5\unit{V}$ the example needs $D = 0.44$, and the diode dissipates $0.5\times 1\times 0.56 = 0.28\unit{W}$. A **synchronous** converter replaces the diode with a second MOSFET to reduce this loss. If that MOSFET is kept on, the current can reverse, and conduction stays continuous at light load.
- **Treating the capacitor as ideal.** Its equivalent series resistance adds a ripple of about $\Delta I$ times that resistance. Here $10\unit{m\Omega}$ would contribute $5.8\unit{mV}$, comparable with the capacitive part. The two do not peak together, so they do not simply add.
- **Expecting a smooth input current.** The switch current is chopped, so the input needs its own capacitor close to the switch. Poor layout of this loop is a common source of [electromagnetic interference](../integrated-and-embedded-electronics/electromagnetic-compatibility.md).

The model above is a steady-state one. During a load step the $LC$ filter behaves as an [RLC circuit](../../electromagnetism/circuits/rlc-circuits.md) and may ring, so practical converters adjust $D$ through a [feedback loop](../../control-engineering/classical-control/feedback-control-systems.md). The exponential current ramps of a real inductor with resistance, treated in [RC and RL circuits](../../electromagnetism/circuits/rc-and-rl-circuits.md), look straight here because the period is much shorter than $L/R$.

The same two tools, volt-second balance and the ripple triangle, also explain [boost and buck-boost converters](boost-and-buck-boost-converters.md), which move the same parts around to raise or invert the voltage. Buck converters are often fed from a [rectifier with a reservoir capacitor](../analog-electronics/rectifiers-and-smoothing.md).
