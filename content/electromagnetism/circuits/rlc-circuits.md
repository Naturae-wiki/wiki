---
id: electromagnetism/circuits/rlc-circuits
title: RLC circuits
summary: Second-order circuit with damped oscillations of charge and current.
prerequisites:
- electromagnetism/circuits/rc-and-rl-circuits
tags: [electromagnetism, circuits, oscillations, damping, transients, quality-factor]
aliases: [circuito RLC, circuito oscillante, oscillazioni smorzate in un circuito RLC]
references:
- title: RLC circuit
  author: Wikipedia contributors
  url: https://en.wikipedia.org/wiki/RLC_circuit
  license: CC-BY-SA-4.0
  note: Checked the three damping regimes, the meaning of the damping rate, natural and damped frequency and quality factor, and the history (Savary 1826, Kelvin 1853, Feddersen 1857).
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Let a charged capacitor discharge through a resistor and the charge simply dies away. Let it discharge through a coil and something new happens. The current, once started, does not want to stop: when the capacitor is empty the coil keeps the current flowing, and the capacitor charges again with the opposite sign. Then the whole process runs backwards. The charge swings to and fro, like a mass on a spring that overshoots its rest position because of its inertia.

The capacitor plays the spring, the coil the mass, the resistor the friction. With little resistance the charge oscillates many times before it settles; with a lot of resistance it creeps to zero without ever changing sign. This page finds which of the two happens, and how fast.

## The equation

A capacitor $C$ (in farads), a coil $L$ (in henries) and a resistor $R$ (in ohms) form a single loop. Let $Q$ be the charge on one plate and let the arrow of the current $I$ point into that plate, as in the figure, so $I = \dd Q/\dd t$. Going round the loop along the arrow, the potential falls by $Q/C$ in the capacitor, by $RI$ in the resistor and by $L\,\dd I/\dd t$ in the coil, exactly as in [RC and RL circuits](rc-and-rl-circuits.md). With no battery the falls add up to zero:

$$
L\,\frac{\dd^2Q}{\dd t^2} + R\,\frac{\dd Q}{\dd t} + \frac QC = 0
$$

Divide by $L$ and give names to the two combinations that appear:

$$
\ddot Q + 2\beta\,\dot Q + \omega_0^2\,Q = 0,\qquad \beta = \frac{R}{2L},\qquad \omega_0 = \frac{1}{\sqrt{LC}}
$$

Both are in $\mathrm{s^{-1}}$: $\beta$ is the **damping rate** and $\omega_0$ the **natural angular frequency**. This is the equation of the [damped oscillator](../../mechanics/oscillations/damped-oscillator.md) $m\ddot x + b\dot x + kx = 0$, with a complete dictionary between the two:

| Mechanics | Circuit |
|---|---|
| displacement $x$, velocity $v$ | charge $Q$, current $I$ |
| mass $m$ | inductance $L$ |
| friction coefficient $b$ | resistance $R$ |
| stiffness $k$ | $1/C$ |
| kinetic energy $\tfrac12mv^2$ | $\tfrac12LI^2$ |
| elastic energy $\tfrac12kx^2$ | $Q^2/2C$ |

## Solving it

Try $Q = e^{st}$. Substituting, $(s^2 + 2\beta s + \omega_0^2)\,e^{st} = 0$, so

$$
s_\pm = -\beta \pm \sqrt{\beta^2 - \omega_0^2}
$$

Everything depends on the sign under the root. The initial conditions are those of a capacitor charged to $Q_0$ and connected at $t = 0$: $Q(0) = Q_0$, and $I(0) = 0$ because the current in a coil cannot jump.

**Underdamped, $\beta < \omega_0$.** The roots are complex, $s_\pm = -\beta \pm i\omega_d$, with

$$
\omega_d = \sqrt{\omega_0^2 - \beta^2}
$$

The real solutions are $Q = e^{-\beta t}(A\cos\omega_dt + B\sin\omega_dt)$. From $Q(0) = Q_0$, $A = Q_0$. The derivative at $t = 0$ is $-\beta A + \omega_dB = 0$, so $B = \beta Q_0/\omega_d$ and

$$
Q(t) = Q_0\,e^{-\beta t}\left(\cos\omega_dt + \frac{\beta}{\omega_d}\sin\omega_dt\right)
$$

Differentiating, the cosine terms cancel and the sines combine through $\beta^2 + \omega_d^2 = \omega_0^2$:

$$
I(t) = -Q_0\,\frac{\omega_0^2}{\omega_d}\,e^{-\beta t}\sin\omega_dt
$$

**Overdamped, $\beta > \omega_0$.** Both roots are real and negative. Writing $Q = A_+e^{s_+t} + A_-e^{s_-t}$, the conditions $A_+ + A_- = Q_0$ and $s_+A_+ + s_-A_- = 0$ give

$$
Q(t) = Q_0\,\frac{s_-\,e^{s_+t} - s_+\,e^{s_-t}}{s_- - s_+}
$$

which never changes sign.

**Critically damped, $\beta = \omega_0$.** The two roots coincide, and the second solution is $t\,e^{-\beta t}$. The same conditions give

$$
Q(t) = Q_0\,(1 + \omega_0t)\,e^{-\omega_0t}
$$

Equality $\beta = \omega_0$ means $R/2L = 1/\sqrt{LC}$, so the border between the regimes is the **critical resistance**

$$
R_c = 2\sqrt{\frac LC}
$$

![Left: charge of a 1 microfarad capacitor discharging through a 10 mH coil for three resistances. With 20 ohm it oscillates within the dotted envelope, at the critical 200 ohm it settles fastest without changing sign, with 600 ohm it creeps. Top right: the circuit, with the arrow of the current that charges the plate +Q. Bottom right: for 20 ohm, the initial energy shared between capacitor and coil at each moment; what is missing from 1 has become heat](../../../figures/electromagnetism/circuits/rlc-discharge-and-energy.svg)

## Energy

At any moment the energy stored is

$$
W = \frac{Q^2}{2C} + \tfrac12LI^2
$$

Its rate of change follows from the circuit equation, with $\dot Q = I$:

$$
\frac{\dd W}{\dd t} = \frac{Q}{C}\,I + LI\,\frac{\dd I}{\dd t} = I\left(\frac QC + L\,\frac{\dd I}{\dd t}\right) = -RI^2
$$

What the pair loses is the heat produced in the resistor. If $R = 0$ the energy is constant and passes back and forth without end: all in the capacitor when $Q$ is at a maximum, all in the coil when $Q = 0$. In the figure the total falls in steps. It is nearly flat when the current is close to zero and steepest when the current is large.

In the underdamped case the amplitude falls as $e^{-\beta t}$ and the energy, being quadratic, as $e^{-2\beta t}$ from one cycle to the next. The usual measure of how good the oscillator is, the [quality factor](../../mechanics/oscillations/quality-factor.md), is written here $\mathcal Q$ to keep it apart from the charge:

$$
\mathcal Q = \frac{\omega_0}{2\beta} = \frac{\omega_0L}{R} = \frac1R\sqrt{\frac LC}
$$

Critical damping is $\mathcal Q = \tfrac12$. For $\mathcal Q \gg 1$ the fraction of energy lost in one period $2\pi/\omega_d \approx 2\pi/\omega_0$ is close to $2\beta\cdot2\pi/\omega_0 = 2\pi/\mathcal Q$.

## Worked example

Take $L = 10\unit{mH}$, $C = 1.0\unit{\mu F}$, $R = 20\unit\Omega$, with the capacitor charged to $10\unit V$.

**Regime.** $\omega_0 = 1/\sqrt{10^{-2}\times10^{-6}} = 1.0\times10^4\unit{s^{-1}}$ and $\beta = 20/(2\times10^{-2}) = 1.0\times10^3\unit{s^{-1}}$. Since $\beta < \omega_0$ the circuit oscillates. The critical resistance is $2\sqrt{10^{-2}/10^{-6}}\unit\Omega = 200\unit\Omega$, and $\mathcal Q = 5.0$.

**Frequency.** $\omega_d = \sqrt{10^8 - 10^6}\unit{s^{-1}} = 9.95\times10^3\unit{s^{-1}}$, so the frequency is $f_d = \omega_d/2\pi = 1.58\unit{kHz}$ and the period $0.631\unit{ms}$. The damping lowers the frequency by only $0.5\%$.

**Decay.** Over one period the amplitude is multiplied by $e^{-0.631} = 0.53$. The energy falls to $28\%$ of what it was, so $72\%$ is lost per cycle; the estimate $2\pi/\mathcal Q = 126\%$ is meaningless here because $\mathcal Q$ isn't large. After $4.6/\beta = 4.6\unit{ms}$, about seven cycles, the amplitude is down to $1\%$.

**Current.** The initial charge is $10\unit{\mu C}$ and the initial energy $50\unit{\mu J}$. Without resistance the peak current would be $Q_0\omega_0 = 0.10\unit A$. With $R = 20\unit\Omega$ the formula for $I(t)$ gives a first peak of $0.086\unit A$, at $0.15\unit{ms}$.

**More resistance.** At $R = 200\unit\Omega$ the charge falls to $1\%$ in $0.66\unit{ms}$. At $R = 600\unit\Omega$ the roots are $s_+ = -1.72\times10^3\unit{s^{-1}}$ and $s_- = -5.83\times10^4\unit{s^{-1}}$. The slow one dominates, with a time constant of $0.58\unit{ms}$, and it takes $2.7\unit{ms}$ to reach $1\%$. Past the critical value, more resistance makes the discharge slower.

## Connecting a battery

With a battery of electromotive force $\mathcal E$ in the loop, the right-hand side of the first equation becomes $\mathcal E$. Put $q = Q - C\mathcal E$. Since $C\mathcal E$ is constant, $q$ obeys the equation without the battery, and all the solutions above apply to it. An empty capacitor starts at $q(0) = -C\mathcal E$, so

$$
Q(t) = C\mathcal E\left[1 - e^{-\beta t}\left(\cos\omega_dt + \frac{\beta}{\omega_d}\sin\omega_dt\right)\right]
$$

At $t = \pi/\omega_d$ the bracket is $1 + e^{-\pi\beta/\omega_d}$. The voltage of the capacitor **overshoots** the battery. In the example it reaches $1.73\,\mathcal E$, and with no resistance it would reach $2\mathcal E$. In fast electronics this ringing can damage components.

## Checks

- **Dimensions.** $LC$ is in $(\mathrm{\Omega\,s})(\mathrm{s/\Omega}) = \mathrm{s^2}$, $R/L$ in $\mathrm{s^{-1}}$ and $\sqrt{L/C}$ in $\Omega$.
- **No resistance.** $\beta = 0$ gives $Q = Q_0\cos\omega_0t$, a [harmonic oscillator](../../mechanics/oscillations/harmonic-oscillator.md).
- **Large resistance.** For $\beta \gg \omega_0$, $\sqrt{\beta^2 - \omega_0^2} \approx \beta - \omega_0^2/2\beta$. Then $s_+ \approx -\omega_0^2/2\beta = -1/RC$ and $s_- \approx -2\beta = -R/L$. The slow root is the RC discharge; the fast one is the brief time in which the current sets in, the RL time constant.

## Common mistakes and limits

- **Using $f = 1/\sqrt{LC}$.** That is the angular frequency; divide by $2\pi$ to get hertz.
- **Starting with a current.** With a coil in the loop the current begins at zero and grows. The jump to $Q_0/RC$ belongs to the RC circuit.
- **Confusing the time constants.** The amplitude falls by a factor $e$ in $1/\beta = 2L/R$, twice the RL time constant; the energy envelope does so in $L/R$.
- **Applying these formulas to a parallel circuit.** With $R$ across $L$ and $C$ the equation has the same form, but $\beta = 1/(2RC)$, and there a *large* resistance means weak damping.
- **Leaving out hidden resistance.** The winding of the coil belongs in $R$. At high frequency radiated energy also counts.

The oscillation was first noticed in the discharge of a Leyden jar, an early form of capacitor. Félix Savary suspected in 1826 that it oscillates, Kelvin showed it mathematically in 1853, and Berend Feddersen photographed the oscillating spark in a rotating mirror in 1857.

## Connections

This page joins the two halves of [RC and RL circuits](rc-and-rl-circuits.md) into a [second-order linear equation](../../differential-equations/ordinary-differential-equations/second-order-linear-odes.md). *Alternating current* replaces the battery with a sinusoidal source, *impedance* turns the resulting equation into algebra, and *resonance in circuits* finds that the response is largest near $\omega_0$ and narrower the larger $\mathcal Q$ is.
