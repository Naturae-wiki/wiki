---
id: electrical-engineering/analog-electronics/rectifiers-and-smoothing
title: "Rectifiers and smoothing"
summary: "Half-wave and bridge rectifiers, the reservoir capacitor, ripple voltage, and the peak currents that diodes must carry."
prerequisites: [electromagnetism/electronics/diodes, electromagnetism/circuits/rc-and-rl-circuits]
tags: [rectifier, power-supply, diodes, ripple]
aliases: [raddrizzatore, ponte di Graetz, condensatore di livellamento]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: Rectifier
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Rectifier
    license: CC-BY-SA-4.0
    note: "Checked: two diode drops in a bridge, ripple at the source frequency (half-wave) or twice it (full-wave), capacitor size proportional to load current and inverse to frequency."
---

The mains supplies a voltage that changes sign many times a second, while most electronic circuits need one that keeps its sign and is nearly constant. The conversion takes two steps. A **rectifier** uses [diodes](../../electromagnetism/electronics/diodes.md) as one-way valves, so that current reaches the load in one direction. The result still falls to zero in every cycle. A **reservoir capacitor** (or smoothing capacitor) then fills the gaps: it is charged near each peak of the source and feeds the load until the next one.

Picture a water tank filled by short bursts from a pump and drained by a steady tap. The level rises quickly, then falls slowly. The small fall is the **ripple**. The bursts must bring in all the water that the tap takes out, so the shorter they are, the stronger they must be. This is why the diodes carry current pulses far larger than the load current.

## Half-wave and bridge rectifiers

Let the source, usually a transformer secondary, be $v_s = V_s\sin\omega t$. Here $V_s$ is the peak voltage in $\mathrm{V}$, $\omega = 2\pi f$ is the angular frequency in $\mathrm{rad/s}$ and $f$ is the frequency in $\mathrm{Hz}$. A source quoted as $12\unit{V}$ is given by its rms value, and its peak is $\sqrt2$ times larger. A conducting diode is modelled by a constant forward drop $V_D$, typically $0.7$ to $1\unit{V}$ for silicon, and a blocking diode by an open circuit.

A **half-wave rectifier** is one diode in series with the load. It passes the positive half cycles and blocks the negative ones. With an ideal diode and no capacitor, the mean output is

$$
V_\text{avg} = \frac{1}{2\pi}\int_0^{\pi} V_s\sin\theta\,\dd\theta = \frac{V_s}{\pi} \approx 0.318\,V_s .
$$

A **bridge rectifier** uses four diodes, as in the figure. When $v_s$ is positive the current goes through D1, the load and D4. When $v_s$ is negative it goes through D2, the load and D3. In both cases it crosses the load from top to bottom, so both half cycles are used and the mean doubles to $2V_s/\pi \approx 0.637\,V_s$. The current now crosses two diodes in series, so the peak output is

$$
V_p = V_s - 2V_D \quad\text{(bridge)}, \qquad V_p = V_s - V_D \quad\text{(half-wave)} .
$$

![Top: bridge rectifier with reservoir capacitor $C$. Middle: its output voltage for a 12 V rms, 50 Hz source, 0.9 V per diode, 2200 microfarads and a constant 0.5 A load. Bottom: the total current delivered by the conducting diode pair, in short pulses that peak at 5.9 A.](../../../figures/electrical-engineering/analog-electronics/bridge-rectifier-waveforms.svg)

## The ripple voltage

Connect a capacitor $C$ (in $\mathrm{F}$) across the load. Near the peak of the source the diodes conduct and the output follows the source. Just after the peak the source falls faster than the load can drain the capacitor, so the diodes become reverse biased. The load current $I$ (in $\mathrm{A}$) then comes from the capacitor alone:

$$
C\frac{\dd v}{\dd t} = -I .
$$

If $I$ is constant, the voltage falls along a straight line. A resistive load $R$ would give the exponential decay of an [RC circuit](../../electromagnetism/circuits/rc-and-rl-circuits.md), which is almost straight when the discharge lasts much less than $RC$.

The discharge ends when the rising source meets the falling output. If the ripple is small, this happens shortly before the next peak, and the discharge time is close to the full interval between peaks. That interval is $1/(nf)$, with $n = 1$ for a half-wave rectifier and $n = 2$ for a bridge. The peak-to-peak ripple is therefore

$$
\Delta V \approx \frac{I}{n f C} .
$$

The output runs between $V_p$ and $V_p - \Delta V$, so its mean is about $V_p - \Delta V/2$. The approximation overestimates $\Delta V$ slightly, because the real discharge is shorter than $1/(nf)$. This errs on the safe side when choosing $C$.

## The current pulses in the diodes

The diodes conduct only while the source is climbing from $V_p - \Delta V$ back to $V_p$. Let $\theta_c$ be the angle, in radians, by which conduction starts before the peak. At that moment the source is below its peak by $V_s(1-\cos\theta_c)$, and this must equal $\Delta V$. For a small angle $\cos\theta_c \approx 1 - \theta_c^2/2$, so

$$
\theta_c \approx \sqrt{\frac{2\,\Delta V}{V_s}} .
$$

During conduction the capacitor voltage follows the source, so its current is $C\,\dd v/\dd t$. Measuring the angle from the peak, $v = V_s\cos\omega t$ minus constant drops, and at $\omega t = -\theta_c$ the current is

$$
i_C = \omega C V_s\sin\theta_c \approx \omega C V_s\theta_c .
$$

This is the largest value, since the slope of the source decreases towards the peak. From the definition of $\theta_c$, $V_s\theta_c = 2\Delta V/\theta_c$. Substituting this, then $C\Delta V = I/(nf)$ and $\omega = 2\pi f$, and adding the load current, gives

$$
i_\text{peak} \approx I\left(1 + \frac{4\pi}{n\,\theta_c}\right) .
$$

The formula shows the cost of a smooth output. A larger $C$ reduces $\Delta V$, hence $\theta_c$, and the pulses become narrower and taller. The mean current does not change: over one cycle the capacitor gains no net charge, so the mean of the pulses equals $I$. In a bridge each diode carries every second pulse and has a mean current of $I/2$.

The diodes must also withstand a reverse voltage. In the half-wave circuit the capacitor holds about $+V_s$ while the source reaches $-V_s$, so the diode sees almost $2V_s$. In the bridge a blocking diode sees about $V_s$, minus the drop of one conducting diode.

## Worked example: a 12 V transformer

A bridge is fed with $12\unit{V}$ rms at $50\unit{Hz}$. Take $V_D = 0.9\unit{V}$, $C = 2200\unit{\mu F}$ and $I = 0.5\unit{A}$.

- **Peak output:** $V_s = 12\sqrt2 = 16.97\unit{V}$, so $V_p = 16.97 - 1.80 = 15.17\unit{V}$.
- **Ripple:** $\Delta V \approx 0.5/(2\times 50\times 2.2\times10^{-3}) = 2.27\unit{V}$, and the mean output is about $14.0\unit{V}$.
- **Conduction angle:** $\theta_c \approx \sqrt{2\times 2.27/16.97} = 0.518\unit{rad}$, or $29.7^\circ$, which lasts $1.65\unit{ms}$ in each $10\unit{ms}$ interval.
- **Peak current:** $0.5\,(1 + 2\pi/0.518) = 6.6\unit{A}$, about thirteen times the load current.
- **Diode loss:** two drops at a mean current of $0.5\unit{A}$ dissipate $2\times 0.9\times 0.5 = 0.9\unit{W}$.

The exact intersection of source and discharge line, used for the figure, gives a ripple of $1.91\unit{V}$ and a peak of $5.9\unit{A}$. The simple formulas are too high by 19% and 11%, which is acceptable because electrolytic capacitors often have wide tolerances. A half-wave rectifier with the same $C$ would have twice the estimated ripple, $4.5\unit{V}$.

**Checks.** The unit of $I/(fC)$ is $\mathrm{A\,s/F} = \mathrm{C/F} = \mathrm{V}$, as it should be. When $I \to 0$ the ripple vanishes and the output stays at the peak, not at the mean of the rectified wave. When $C$ is very small, $\Delta V$ from the formula exceeds $V_p$, which is impossible: the assumption of small ripple has failed.

## Common mistakes and limits

- **Using the rms value as the output voltage.** A lightly loaded capacitor charges to nearly the peak. The output here is above $12\unit{V}$ in spite of two diode drops. Transformer voltages also rise at light load, so the capacitor rating needs a margin.
- **Rating the diodes by the load current alone.** The repetitive peak matters too, and so does the inrush at switch-on, when the empty capacitor behaves almost like a short circuit.
- **Making $C$ as large as possible.** Doubling $C$ here cuts the exact ripple to $1.01\unit{V}$ but raises the peak current to $8.5\unit{A}$. The rms current rises from $1.41$ to $1.68\unit{A}$, with more heating in the transformer and the capacitor.
- **Forgetting what the model leaves out.** Winding resistance and leakage inductance of the transformer lower and widen the real pulses, and the diode drop itself grows with current. The ideal peak is usually an overestimate.

The pulses also concern the mains: a current drawn in short bursts contains strong harmonics, as its [Fourier series](../../analysis/fourier-analysis-and-transforms/fourier-series.md) shows, and lowers the power factor. Simple [power-factor correction](../circuit-analysis/power-factor-correction.md) with a capacitor does not remove them.

The smoothed voltage still has ripple and still follows the mains, so a regulator normally comes next. A common choice is a switching stage such as the [buck converter](../power-electronics/buck-converter.md), whose output filter meets the same question of ripple at a much higher frequency. The steady supply that results is what [transistor biasing](transistor-biasing.md) takes for granted.
