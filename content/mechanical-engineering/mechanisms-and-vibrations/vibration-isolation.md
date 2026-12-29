---
id: mechanical-engineering/mechanisms-and-vibrations/vibration-isolation
title: "Vibration isolation"
summary: "Transmissibility of a mass on a spring and damper, and why soft mounts protect only above a certain frequency."
prerequisites: [mechanics/oscillations/driven-oscillator, mechanics/oscillations/damped-oscillator]
tags: [vibration, isolation, transmissibility, damping]
aliases: [isolamento delle vibrazioni, trasmissibilità]
references:
  - title: "Vibration isolation"
    author: "Wikipedia contributors"
    url: https://en.wikipedia.org/wiki/Vibration_isolation
    license: CC-BY-SA-4.0
    note: "Checked: transmissibility near 1 below resonance, damping limits the peak but weakens the roll-off above it, a lower natural frequency isolates more. Formulas are derived here."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Carry a full cup by its handle over a shaking floor and it shakes; hang it from a long rubber band and it hardly moves while the hand trembles. A soft support cannot push hard, so the mass stays almost where it is and the spring takes up the motion. This is **vibration isolation**: put something compliant between the source of vibration and what must be protected. It serves in two directions. Mounts under a microscope keep the motion of the floor out of the instrument; mounts under a compressor keep the forces of the machine out of the floor. But softness has a price. Move the hand slowly and the cup follows it; move it at the rhythm at which the cup bounces and the cup swings wildly. A soft mount protects only **above a certain frequency**, and near its own natural frequency it makes things worse.

## Transmissibility for a moving base

A mass $m$ (in $\mathrm{kg}$) stands on a spring of stiffness $k$ (in $\mathrm{N/m}$) and a damper of coefficient $b$ (in $\mathrm{N\,s/m}$). The base moves vertically by $y(t)$ and the mass by $x(t)$, both measured from the rest position, where the spring already carries the weight. The spring responds to the *relative* displacement $x - y$ and the damper to the relative velocity. Newton's second law is

$$
m\ddot x = -k(x - y) - b(\dot x - \dot y)
\quad\Longrightarrow\quad
m\ddot x + b\dot x + kx = b\dot y + ky .
$$

This is a [driven oscillator](../../mechanics/oscillations/driven-oscillator.md), with a force that arrives through the spring and the damper together. Let the base move at angular frequency $\omega$ (in $\mathrm{rad/s}$). After the transient has died away, write $y = \mathrm{Re}\,[Y e^{\mathrm{j}\omega t}]$ and $x = \mathrm{Re}\,[X e^{\mathrm{j}\omega t}]$, where $\mathrm{j}$ is the imaginary unit and $X$, $Y$ are complex amplitudes. Each derivative becomes a factor $\mathrm{j}\omega$:

$$
(k - m\omega^2 + \mathrm{j}\omega b)\,X = (k + \mathrm{j}\omega b)\,Y .
$$

Divide by $k$ and introduce the natural frequency, the damping ratio and the frequency ratio,

$$
\omega_0 = \sqrt{\frac km}, \qquad \zeta = \frac{b}{2\sqrt{km}}, \qquad r = \frac{\omega}{\omega_0} .
$$

Then $m\omega^2/k = r^2$ and $\omega b/k = 2\zeta r$. The last one is checked by substitution: $2\zeta r = \frac{b}{\sqrt{km}}\,\omega\sqrt{\frac mk} = \frac{\omega b}{k}$. The **transmissibility** $T$ is the ratio of the amplitudes, a pure number:

$$
T = \left|\frac XY\right| = \sqrt{\frac{1 + (2\zeta r)^2}{(1 - r^2)^2 + (2\zeta r)^2}} .
$$

In the notation of the [damped oscillator](../../mechanics/oscillations/damped-oscillator.md), $\zeta = \beta/\omega_0$, and $\zeta = 1$ is critical damping.

## The same ratio for a vibrating machine

Now the base is fixed and a force $F = \mathrm{Re}\,[\hat F e^{\mathrm{j}\omega t}]$ acts on the mass, for instance from an unbalanced rotor. The motion obeys $(k - m\omega^2 + \mathrm{j}\omega b)X = \hat F$. The floor feels only the oscillating force that passes through the spring and the damper, $\hat F_\text{floor} = (k + \mathrm{j}\omega b)X$. Therefore

$$
\left|\frac{\hat F_\text{floor}}{\hat F}\right| = \left|\frac{k + \mathrm{j}\omega b}{k - m\omega^2 + \mathrm{j}\omega b}\right| = T .
$$

The two problems share one curve: a mount that keeps the floor's motion out of the mass is equally good at keeping the mass's forces out of a rigid floor.

![Left: a mass on a spring and a damper; $y$ is the motion of the base and $x$ that of the mass. Right: transmissibility against frequency ratio on logarithmic axes, for three damping ratios. All curves cross $T = 1$ at $r = \sqrt 2$. Damping lowers the peak near $r = 1$ but raises the curve to the right of the crossing.](../../../figures/mechanical-engineering/mechanisms-and-vibrations/transmissibility-curves.svg)

## The threshold and the two roles of damping

**Where isolation begins.** $T < 1$ requires the numerator under the root to be smaller than the denominator. The term $(2\zeta r)^2$ appears in both and cancels, leaving

$$
1 < (1 - r^2)^2 \quad\Longleftrightarrow\quad r^2 > 2 ,
$$

because for $0 < r^2 \le 2$ the quantity $1 - r^2$ lies between $-1$ and $1$. So **isolation begins at $\omega = \sqrt2\,\omega_0$, whatever the damping**. Below that frequency the mount transmits more than a rigid connection would.

**What damping does.** Put $u = (2\zeta r)^2$ and $q = (1 - r^2)^2$, so that $T^2 = (1 + u)/(q + u)$. At fixed $r$,

$$
\frac{\dd (T^2)}{\dd u} = \frac{(q + u) - (1 + u)}{(q + u)^2} = \frac{q - 1}{(q + u)^2} .
$$

The sign is that of $q - 1$. Below $\sqrt2\,\omega_0$ damping lowers $T$; above it damping *raises* $T$, because the damper is a second path for the force, stronger the faster it is moved. For light damping the height at $r = 1$ is about $1/(2\zeta)$.

**Far above resonance.** If $r \gg 1$ and $2\zeta r \ll 1$, then $T \approx 1/r^2$: doubling the frequency divides $T$ by four ($-40\unit{dB}$ per decade). When instead $r \gg 1$ and $2\zeta r \gg 1$, $T \approx 2\zeta/r$, which falls only as $1/r$ ($-20\unit{dB}$ per decade). At $r = 10$ the formula gives $T = 0.014$ for $\zeta = 0.05$ but $0.14$ for $\zeta = 0.7$.

## Softness means sag

A linear spring under the weight $mg$ shortens by $\delta = mg/k$. Since $k/m = \omega_0^2$, this **static deflection** fixes the natural frequency without knowing the mass:

$$
f_0 = \frac{1}{2\pi}\sqrt{\frac{g}{\delta}} \approx \frac{15.8\unit{Hz}}{\sqrt{\delta/(1\unit{mm})}} .
$$

A sag of $1\unit{mm}$ gives $15.8\unit{Hz}$. To reach $1.58\unit{Hz}$ the sag must be a hundred times larger, $100\unit{mm}$. This is why isolating low frequencies is difficult.

## Worked example

A machine of mass $200\unit{kg}$ runs at $1500\unit{rpm}$, so $f = 25\unit{Hz}$ and $\omega = 157.1\unit{rad/s}$. Its rotor has an unbalance (mass times eccentricity) of $0.010\unit{kg\,m}$, which produces a rotating force of amplitude $0.010\cdot157.1^2 = 247\unit{N}$. We want about a tenth of its vertical component to reach the floor.

**Stiffness.** Neglect damping at first. Above resonance $T = 1/(r^2 - 1) = 0.10$ gives $r^2 = 11$ and $r = 3.32$. Then $f_0 = 25/3.32 = 7.54\unit{Hz}$, and $k = m(2\pi f_0)^2 = 4.49\times10^5\unit{N/m}$, or $1.12\times10^5\unit{N/m}$ for each of four mounts. The static deflection is $4.4\unit{mm}$.

**Damping.** With $\zeta = 0.05$ the full formula gives $T = 0.105$, so $26\unit{N}$ reach the floor. With $\zeta = 0.2$ it gives $0.165$ and $41\unit{N}$.

**A mount that is too stiff.** With $f_0 = 30\unit{Hz}$ the sag is only $0.28\unit{mm}$ and the installation feels solid. But $r = 0.83$ and, for $\zeta = 0.05$, $T = 3.2$: the floor receives $782\unit{N}$, over three times the force of the bare unbalance.

**Starting up.** On the soft mounts the machine passes through $f_0$ at $452\unit{rpm}$. There $T = 10.0$ if $\zeta = 0.05$, against $2.7$ if $\zeta = 0.2$. The unbalance force is only $22\unit{N}$ at that speed, and a quick run-up leaves little time for the oscillation to grow, but some damping is still needed. The choice of $\zeta$ is a compromise between crossing the resonance and running above it.

## Checks, mistakes and limits

- **Slow motion.** For $r \to 0$, $T \to 1$: the mass follows the base, as if the mount were rigid.
- **Dimensions.** $k$, $m\omega^2$ and $\omega b$ are all in $\mathrm{N/m}$, so $T$ has no unit.
- **"Softer is always better."** At a fixed frequency a soft mount beats a rigid support only if $\omega_0$ is below $\omega/\sqrt2$. Making a very stiff mount somewhat softer can move the resonance onto the operating frequency.
- **"More damping isolates more."** True below $\sqrt2\,\omega_0$, false above it.
- **Confusing transmitted force with motion of the machine.** Soft mounts reduce the force on the floor, not the shaking of the machine, which here has an amplitude of $0.055\unit{mm}$. Bolting it to a heavy block that brings the total to $600\unit{kg}$, with $k$ and $b$ also tripled, leaves $T$ unchanged and cuts the motion to a third.

The model has one direction of motion, a massless linear spring and a rigid floor. A real machine on mounts also rocks and moves sideways, with [normal modes](../../mechanics/oscillations/normal-modes.md) of their own. At high frequency the springs carry waves and the curve stops falling as predicted. A flexible floor has its own resonances.

Isolation blocks the path of the vibration. The alternatives act elsewhere: [balancing](balancing-of-machines.md) reduces the source, and a [tuned mass damper](tuned-mass-damper.md) absorbs the motion where it appears. Read as a filter, the mount is a second-order low-pass one, and $T$ in decibels against $\log\omega$ is the magnitude part of its [Bode plot](../../signals-and-systems/linear-systems/bode-plots.md).
