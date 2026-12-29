---
id: electrical-engineering/power-systems/grid-frequency-control
title: "Grid frequency control"
summary: "How the balance of generation and load sets the frequency, the inertia of rotating machines, and primary and secondary control."
prerequisites: [control-engineering/classical-control/feedback-control-systems, electrical-engineering/electrical-machines/synchronous-machines]
tags: [power-systems, frequency-control, inertia, droop]
aliases: ["regolazione della frequenza di rete", "regolazione primaria e secondaria", "regolazione frequenza-potenza"]
references:
  - title: "Utility frequency"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Utility_frequency
    license: CC-BY-SA-4.0
    note: "Checked: excess load takes rotational energy and lowers frequency; load-frequency control integrates an area error with tie-line flow; underfrequency relays trip 0.5 to 2 Hz low."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Switch on a kettle and some generator must deliver more power at once. No turbine valve has moved yet, so where does the energy come from? It comes from the motion of the rotors. All the synchronous machines of a grid turn in step, like the wheels of one long train, and together they store a large kinetic energy. If the load takes more than the turbines give, the rotors slow down and the frequency falls. If the turbines give too much, it rises. The frequency is therefore a gauge of the power balance that can be read at any socket. **Frequency control** watches this gauge and moves the turbine power until generation and load agree again.

## Inertia: how fast the frequency moves

A [synchronous machine](../electrical-machines/synchronous-machines.md) turns at a speed proportional to the grid frequency $f$. Treat the whole grid as one rotor, ignoring the small swings of machines against each other. Its [kinetic energy](../../mechanics/rigid-body/rotational-kinetic-energy.md) $W$, in $\mathrm J$, is proportional to the square of the speed:

$$
W = W_0\left(\frac{f}{f_0}\right)^2 ,
$$

where $W_0$ is its value at the nominal frequency $f_0$. The energy changes at the rate at which mechanical power $P_m$ from the turbines exceeds the electrical power $P_e$ taken by the load (losses are counted in $P_e$):

$$
\frac{\dd W}{\dd t} = \frac{2W_0f}{f_0^2}\,\frac{\dd f}{\dd t} = P_m - P_e .
$$

Frequency deviations are small, so set $f \approx f_0$ in the coefficient:

$$
M\,\frac{\dd f}{\dd t} = P_m - P_e, \qquad M = \frac{2W_0}{f_0} .
$$

The constant $M$ is in $\mathrm{W\,s/Hz}$. Dividing $W_0$ by the total rated power $S$ of the machines gives the **inertia constant** $H = W_0/S$, in seconds: the time for which the rotors could supply rated power from their stored energy alone.

Inertia does not correct anything. It sets the **rate of change of frequency**, and so the time available for control to act.

## Primary control: droop

Part of the load helps by itself. Motors driving fans and pumps take less power when they turn more slowly. Write this as $D\,\Delta f$, where $\Delta f = f - f_0$ and $D$ is the **load damping** in $\mathrm{W/Hz}$. It is usually too weak alone.

The main correction comes from the **governor** of each turbine, a [feedback](../../control-engineering/classical-control/feedback-control-systems.md) controller that measures speed and opens the valve when the speed falls. It is proportional: in steady state the added power is

$$
\Delta P_m = -K\,\Delta f, \qquad K = \frac{P_r}{R\,f_0} ,
$$

with $P_r$ the rated power of the unit. The number $R$ is the **droop**: the fractional fall in frequency that would call for the full rated power. With $R = 5\%$ at $50\unit{Hz}$, that is $2.5\unit{Hz}$. For many units the constants $K$ add.

Now lose a generation $\Delta P$. In the new steady state $\dd f/\dd t = 0$, so $-K\Delta f - \Delta P - D\Delta f = 0$ and

$$
\Delta f_\infty = -\frac{\Delta P}{K + D} .
$$

A deviation remains. It has to, because without a deviation a proportional governor would add no power. This is the usual [steady-state error](../../control-engineering/classical-control/steady-state-error.md) of proportional control. It has a useful side: all units see the same $\Delta f$, so units with equal droop share the extra power in proportion to their ratings, with no communication between them.

## The lowest point

A valve and turbine need time. Model the delay as a single lag of time constant $T$. For $t > 0$ after the loss, with $p$ the added power,

$$
M\,\Delta\dot f = p - \Delta P - D\,\Delta f, \qquad T\dot p = -K\,\Delta f - p .
$$

Differentiate the first equation, multiply it by $T$, and replace $T\dot p$ by the second and $p$ by the first:

$$
MT\,\Delta\ddot f + (M + DT)\,\Delta\dot f + (K + D)\,\Delta f = -\Delta P .
$$

This is a [damped oscillator](../../mechanics/oscillations/damped-oscillator.md) pushed by a step. When the damping is weak, $(M + DT)^2 < 4MT(K + D)$, as in the example below, the frequency overshoots its final value and passes through a minimum, the **nadir**. Less inertia or a slower turbine makes the nadir deeper, while the final value does not change.

## Secondary control: back to nominal

A slower, central controller removes the remaining deviation. It adds an integral term, which keeps raising the set-points of chosen units while the error lasts. When it has finished, $\Delta f = 0$, and the primary reserve is free again for the next event.

Large grids are divided into areas joined by lines. Each area should correct its own imbalance only. The integrator therefore acts on the **area control error**

$$
\mathrm{ACE} = \Delta P_\text{tie} + \beta\,\Delta f, \qquad \beta = K + D ,
$$

where $\Delta P_\text{tie}$ is the excess of the exported power over the agreed value, and $K$ and $D$ are those of the area. (Some texts give the frequency coefficient a negative sign.) An area with no imbalance of its own exports $-\beta\,\Delta f$ after primary control has settled, so its error is zero and it rightly does nothing.

## Worked example

A grid carries a load of $30\unit{GW}$ at $50\unit{Hz}$, and its rotors store $W_0 = 150\unit{GJ}$. Units rated $15\unit{GW}$ in total have a droop of $5\%$. The load falls by $1\%$ for each $1\%$ of frequency. A power station delivering $1\unit{GW}$ trips; the $150\unit{GJ}$ is what remains without it.

1. $M = 2\cdot150/50 = 6\unit{GW\,s/Hz}$. The initial slope is $-1/6 = -0.167\unit{Hz/s}$.
2. $K = 15/(0.05\cdot50) = 6\unit{GW/Hz}$ and $D = 0.30/0.50 = 0.6\unit{GW/Hz}$.
3. After primary control, $\Delta f_\infty = -1/6.6 = -0.152\unit{Hz}$, so $f = 49.85\unit{Hz}$. The turbines supply $0.91\unit{GW}$ and the load has dropped by $0.09\unit{GW}$.
4. With $T = 4\unit{s}$, solving the equations numerically gives a nadir of $49.68\unit{Hz}$ after $3.5\unit{s}$. By then the rotors have given up $M\cdot0.317 = 1.9\unit{GJ}$.
5. With half the stored energy, the slope doubles to $-0.333\unit{Hz/s}$ and the nadir falls to $49.59\unit{Hz}$, after $2.3\unit{s}$.

![Loss of 1 GW in the grid of the example. Top: with primary control only, both cases settle at 49.85 Hz, but the grid with less stored energy (dashed) falls faster and deeper. Bottom: with an integral secondary controller of time constant 120 s, secondary power (dashed) takes over from the primary set-point (dash-dotted) within minutes. The solid line is the total added turbine power.](../../../figures/electrical-engineering/power-systems/frequency-after-loss-of-generation.svg)

Now suppose the grid is two areas, A with $\beta_A = 2.2$ and B with $\beta_B = 4.4\unit{GW/Hz}$, and the loss is in A. Area B exports $4.4\cdot0.152 = 0.67\unit{GW}$ more. Its error is $0.67 - 0.67 = 0$. In A the error is $-0.67 - 2.2\cdot0.152 = -1.0\unit{GW}$, exactly the lost power.

## Checks, mistakes and limits

- **Dimensions.** $\Delta P/M$ is $\mathrm{GW/(GW\,s/Hz) = Hz/s}$.
- **No governors.** With $K = 0$, $\Delta f_\infty = -1/0.6 = -1.7\unit{Hz}$. Protective relays that disconnect load typically act $0.5$ to $2\unit{Hz}$ below nominal, so load damping alone could not be relied on.
- **"Inertia restores the frequency."** It only slows the change. The energy it lends must be paid back when the rotors speed up again.
- **"A steady frequency below nominal means a power deficit now."** A constant frequency means balance. The offset shows that primary control is still holding part of the load.
- **Reserve limits.** The formula fails if the units reach full power. Their spare capacity must exceed the loss.
- **One frequency.** For the first seconds, distant regions can differ slightly, and [faults](faults-and-protection.md) can make machines swing or lose step. The single-rotor model does not describe this.

[Wind turbines](../../energy-engineering/renewable-energy-and-storage/wind-turbines.md) and solar plants connected through [inverters](../power-electronics/inverters-and-pulse-width-modulation.md) do not add inertia automatically, because the converter separates them from the grid frequency. Their controls can be made to respond to frequency, and batteries can do so quickly. The voltage of the grid is a separate problem, tied mainly to reactive power on [transmission lines](power-transmission-lines.md).
