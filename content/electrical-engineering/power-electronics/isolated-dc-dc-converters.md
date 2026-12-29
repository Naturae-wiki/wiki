---
id: electrical-engineering/power-electronics/isolated-dc-dc-converters
title: "Isolated DC-DC converters"
summary: "Flyback, forward and bridge converters, in which a high-frequency transformer isolates the load and sets the voltage ratio."
prerequisites: [electrical-engineering/electrical-machines/power-transformers, electrical-engineering/power-electronics/boost-and-buck-boost-converters]
tags: [flyback-converter, forward-converter, galvanic-isolation, power-electronics]
aliases: ["convertitori DC-DC isolati", "convertitore flyback", "convertitore forward"]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Flyback converter"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Flyback_converter
    license: CC-BY-SA-4.0
    note: "Checked: flyback as a buck-boost with a split inductor, energy stored while the switch is closed, isolation, and the right-half-plane zero in continuous mode."
---

A phone charger takes energy from the mains and delivers a few volts to a connector that people touch. Two things are needed at once. The voltage must fall by a large factor, and no conducting path may join the mains to the output. A transformer does both, but it does not work with a constant voltage, and one designed for the mains frequency is heavy. The solution is to chop the direct voltage at a high frequency, pass the resulting pulses through a small transformer, and rectify them on the other side. The input and the output are then linked by a magnetic field and not by a wire. This separation is called **galvanic isolation**.

There are two ways to use the magnetic core. In a **flyback converter** it stores energy while the switch is closed and releases it to the output afterwards. In a **forward converter**, and in the **bridge converters** derived from it, energy crosses the core while a switch is closed, as in an ordinary [transformer](../electrical-machines/power-transformers.md).

## The flyback converter

Start from the [buck-boost converter](boost-and-buck-boost-converters.md) and split its inductor into two windings on one core, with $N_1$ and $N_2$ turns. Let $V_\text{in}$ be the input voltage, $V_o$ the output voltage (both in $\mathrm{V}$), $D$ the duty cycle of the switch S, $f$ the switching frequency in $\mathrm{Hz}$ and $T = 1/f$ the period. Take ideal parts, a small output ripple and continuous conduction, which here means that the core flux never falls to zero.

- **S closed, for a time $DT$.** The primary has $V_\text{in}$ across it and its current rises. The winding directions, marked by dots, make the diode reverse biased, so the secondary carries no current. The energy stays in the core.
- **S open, for a time $(1-D)T$.** The primary current is interrupted. The flux cannot jump, so the ampere-turns pass to the secondary: its current starts at $N_1/N_2$ times the last primary current. The diode conducts, and the secondary voltage is fixed at $V_o$.

![Top: flyback and forward converters; the dots mark winding ends with the same polarity, and the reset winding of the forward converter is omitted. Bottom: ideal waveforms of the flyback converter in the example: voltage across the switch, primary current and secondary current. The two windings conduct in turn, never together.](../../../figures/electrical-engineering/power-electronics/flyback-and-forward-converters.svg)

By [Faraday's law](../../electromagnetism/induction/faradays-law.md) the flux changes at the rate of the voltage per turn. In a periodic steady state the rise must equal the fall:

$$
\frac{V_\text{in}\,DT}{N_1} = \frac{V_o\,(1-D)T}{N_2}
\quad\Longrightarrow\quad
\frac{V_o}{V_\text{in}} = \frac{N_2}{N_1}\,\frac{D}{1-D} .
$$

This is the buck-boost gain multiplied by the turns ratio. The sign of the output is now free, because the isolated secondary can be connected either way round.

While S is open, the output voltage appears on the primary multiplied by $N_1/N_2$, in series with the source. The open switch must therefore block

$$
V_S = V_\text{in} + \frac{N_1}{N_2}V_o .
$$

The core is called a transformer, but it is really a coupled inductor. It has an air gap, where most of the energy is stored, for the reason explained in [magnetic circuits](../electrical-machines/magnetic-circuits.md).

## The forward converter and the bridges

In the forward converter the dots are on the same side. When S closes, the secondary voltage is $V_\text{in}N_2/N_1$ at once, D1 conducts, and power goes straight to the output filter. When S opens, the current of the output inductor continues through D2. The filter sees pulses of this height with duty cycle $D$, exactly as in a [buck converter](buck-converter.md), so in continuous conduction

$$
\frac{V_o}{V_\text{in}} = \frac{N_2}{N_1}\,D .
$$

The transformer still needs some magnetising current, and its flux rises during every pulse. It must return to its starting value before the next one, or it would climb cycle after cycle until the iron saturates. A common remedy is a third winding of $N_r$ turns, which returns the magnetising energy to the source through a diode. The flux rises by $V_\text{in}DT/N_1$ and falls at the rate $V_\text{in}/N_r$, so the reset takes a time $DT\,N_r/N_1$. This must fit into $(1-D)T$:

$$
D \le \frac{1}{1 + N_r/N_1} .
$$

With $N_r = N_1$ the duty cycle cannot exceed $1/2$, and the switch must block $2V_\text{in}$ during the reset.

In a **full bridge**, four switches apply $+V_\text{in}$ and then $-V_\text{in}$ to the primary, each for a time $DT$ with $D < 1/2$. The secondary is rectified, so the output filter receives two pulses per period:

$$
\frac{V_o}{V_\text{in}} = 2D\,\frac{N_2}{N_1} .
$$

The flux swings in both directions, so the core is better used, and each switch blocks only $V_\text{in}$. A **half bridge** replaces two switches with capacitors that provide the midpoint of the supply. The primary then sees $V_\text{in}/2$, and the gain is halved.

| Converter | Ideal gain | Open switch blocks |
|---|---|---|
| Flyback | $\dfrac{N_2}{N_1}\dfrac{D}{1-D}$ | $V_\text{in} + V_oN_1/N_2$ |
| Forward, $N_r = N_1$ | $\dfrac{N_2}{N_1}D$ | $2V_\text{in}$ |
| Full bridge | $2\dfrac{N_2}{N_1}D$ | $V_\text{in}$ |

## Why a high frequency makes the transformer small

If a winding of $N_1$ turns on a core of cross-section $A$ (in $\mathrm{m^2}$) receives $V_\text{in}$ for a time $DT$, the flux density changes by

$$
\Delta B = \frac{V_\text{in}D}{N_1Af} .
$$

The material limits $\Delta B$, through saturation and core losses. For a given voltage, raising $f$ lets the product $N_1A$ fall in proportion. The gain is not unlimited: core losses, winding losses and the losses of the [switches](power-semiconductor-switches.md) grow with frequency.

## Worked example: a 36 W flyback supply

The rectified mains gives $V_\text{in} = 325\unit{V}$. The output is $V_o = 12\unit{V}$ at $I_o = 3\unit{A}$. Choose $f = 100\unit{kHz}$, $N_1 = 108$, $N_2 = 9$, a primary inductance $L = 1.5\unit{mH}$ and a core of $A = 50\unit{mm^2}$. Treat the parts as ideal.

1. **Duty cycle.** $D/(1-D) = 12\times12/325 = 0.443$, so $D = 0.307$. A plain buck-boost converter would need $D = 12/337 = 0.036$, a very short pulse.
2. **Mean current.** The input current is $36/325 = 0.111\unit{A}$ on average. It flows only while S is closed, so its mean during that time is $0.111/0.307 = 0.361\unit{A}$.
3. **Ripple.** $\Delta I = V_\text{in}D/(Lf) = 325\times0.307/(1.5\times10^{-3}\times10^5) = 0.665\unit{A}$. The primary current runs from $0.028\unit{A}$ to $0.693\unit{A}$. Conduction is only just continuous.
4. **Secondary.** Its current starts at $12\times0.693 = 8.3\unit{A}$, although the load takes $3\unit{A}$.
5. **Switch voltage.** $325 + 12\times12 = 469\unit{V}$.
6. **Core.** The peak flux density is $LI/(N_1A) = 1.5\times10^{-3}\times0.693/(108\times5\times10^{-5}) = 0.19\unit{T}$.

**Energy check.** Each cycle passes on $\tfrac12L(0.693^2 - 0.028^2) = 0.36\unit{mJ}$. At $10^5$ cycles per second this is $36\unit{W}$, the output power.

**Leakage.** Not all the flux of the primary links the secondary. Suppose that 2% of $L$, or $30\unit{\mu H}$, is leakage inductance. Its energy $\tfrac12L_\ell I^2$ cannot reach the output. It amounts to $0.72\unit{W}$ in total, and it drives the switch voltage above $469\unit{V}$ at every opening. A **snubber** or clamp circuit must absorb it.

**Limiting cases.** For $D \to 0$ every gain in the table goes to zero. With $N_1 = N_2$ the flyback formula returns the magnitude of the buck-boost gain, and the forward formula returns the buck gain.

## Common mistakes and limits

- **Treating the flyback core as an ordinary transformer.** Its windings do not conduct together, and its voltage ratio is not $N_2/N_1$ alone. Without a gap, a core of the same size would saturate at a much smaller current.
- **Getting the dots wrong.** Reversing one winding turns the flyback into a circuit that connects the output capacitor to the source through the transformer while S is closed, with no inductor to limit the current.
- **Forgetting the reset.** A forward converter run beyond its limit for $D$ saturates its core after some cycles, and the switch current then rises steeply.
- **Breaking the isolation with the feedback wire.** The controller often sits on the input side and must know the output voltage. The signal crosses the barrier through an optocoupler, a small transformer or an auxiliary winding.
- **Equating isolation with safety.** Isolation protects only if the insulation and the distances between the two sides are adequate. The subject continues in [electrical safety and earthing](../power-systems/electrical-safety-and-earthing.md).

The flyback uses few parts and suits low powers, but its pulsed currents have high peaks. At higher power the forward and bridge circuits share the work better between the parts. In continuous conduction the flyback keeps the right half-plane zero of the buck-boost converter, so its [feedback loop](../../control-engineering/classical-control/feedback-control-systems.md) must be slow. The bridge used here is the same as in an [inverter](inverters-and-pulse-width-modulation.md), and the input voltage usually comes from a [rectifier with a smoothing capacitor](../analog-electronics/rectifiers-and-smoothing.md).
