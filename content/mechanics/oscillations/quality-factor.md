---
id: mechanics/oscillations/quality-factor
title: "Quality factor"
summary: "Q as energy stored over energy lost per radian, linked to the width of the resonance curve."
prerequisites: [mechanics/oscillations/resonance]
tags: [oscillations, damping, resonance]
references:
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Sections \"Energy Lost From Vibrations\" and \"Statement 4: FWHM related to $Q$\"."
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 3, section \"The quality factor\"."
  - title: "Q factor"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Q_factor"
    license: "CC-BY-SA-4.0"
    note: "Energy and bandwidth definitions, critical damping at Q = 1/2, and orders of magnitude for tuning forks and superconducting cavities."
aliases: [fattore di qualità, fattore Q]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Strike a tuning fork and it sings for many seconds. Hit a cushion and nothing rings at all. Between these extremes lies every real oscillator, and one number says where: the **quality factor** $Q$. Roughly, $Q$ counts how many oscillations a system makes before friction has used up its energy. It has no units, so it compares a car suspension, a quartz crystal and a microwave cavity on one scale. The same number also says how selective the oscillator is when driven from outside. That one quantity controls both the ringing and the tuning is the main point of this page.

## Definition

$$
Q = 2\pi\,\frac{\text{energy stored}}{\text{energy lost per cycle}} .
$$

The factor $2\pi$ means that $1/Q$ is the fraction of the energy lost per **radian** of oscillation. Take the [damped oscillator](damped-oscillator.md)

$$
m\ddot x + b\dot x + kx = 0, \qquad \omega_0 = \sqrt{\frac km}, \qquad \beta = \frac{b}{2m},
$$

where $m$ is the mass in $\mathrm{kg}$, $k$ the stiffness in $\mathrm{N/m}$, $b$ the drag coefficient in $\mathrm{kg/s}$, $\omega_0$ the natural angular frequency and $\beta$ the decay rate of the amplitude, in $\mathrm{s^{-1}}$. For weak damping the amplitude falls as $e^{-\beta t}$ and the energy as its square,

$$
E(t) = E_0\,e^{-2\beta t} .
$$

In one radian of oscillation, a time $1/\omega_0$, the fraction of energy lost is $1 - e^{-2\beta/\omega_0} \approx 2\beta/\omega_0$. Its inverse is

$$
Q = \frac{\omega_0}{2\beta} = \frac{m\omega_0}{b} = \frac{\sqrt{mk}}{b} .
$$

This formula is taken as the definition for a linear oscillator at *any* damping. The energy definition agrees with it when $Q \gg 1$, but not when a large part of the energy goes in each cycle: at $Q = 10$ the true loss per cycle is $47\,\%$, not $2\pi/10 = 63\,\%$. Many books write $\gamma = b/m = 2\beta$, and then $Q = \omega_0/\gamma$.

## Ringing: Q counts cycles

After $N$ cycles the time is $t = 2\pi N/\omega_0$, and since $2\beta = \omega_0/Q$ the decay laws become

$$
\frac{E}{E_0} = e^{-2\pi N/Q}, \qquad \frac{A}{A_0} = e^{-\pi N/Q} .
$$

Only the ratio $N/Q$ appears. Three landmarks follow.

- After $Q/2\pi$ cycles the energy has fallen by a factor $e$.
- After $Q/\pi$ cycles the *amplitude* has fallen by a factor $e$.
- After $Q$ cycles the energy has fallen by $e^{2\pi} = 535$, and the amplitude by $e^\pi = 23$. By then the oscillation is practically over, which makes this a good way to remember $Q$.

![Left: free oscillations with $Q = 5$ and $Q = 25$, released from rest; dots mark where the dashed envelope has fallen by a factor $e$, after $Q/\pi$ cycles. Right: energy on a logarithmic scale against the number of cycles. The decay is a straight line, and reaches 1/535 after $Q$ cycles.](../../../figures/mechanics/oscillations/quality-factor-ring-down.svg)

At the other end of the scale, critical damping is $\beta = \omega_0$, or $Q = \tfrac12$. For $Q \le \tfrac12$ the system does not oscillate at all.

## Tuning: Q sets height and width

Now drive the oscillator with a force $F_0\cos\omega t$ of variable frequency. The page on [resonance](resonance.md) derives two results.

- **Height.** At $\omega = \omega_0$ the amplitude is $Q$ times the displacement $F_0/k$ that the same force would produce if applied slowly.
- **Width.** The absorbed power, plotted against $\omega$, is a peak whose full width at half maximum is

$$
\Delta\omega = 2\beta = \frac{\omega_0}{Q} .
$$

The energy definition can be checked here directly, because in a steady oscillation at $\omega_0$ the stored energy is constant, $\tfrac12kA^2$. The drag force $-b\dot x$ removes, per period $2\pi/\omega_0$ and with mean square velocity $\tfrac12\omega_0^2A^2$, the energy $b\cdot\tfrac12\omega_0^2A^2\cdot2\pi/\omega_0 = \pi b\,\omega_0A^2$. So

$$
2\pi\,\frac{\tfrac12kA^2}{\pi b\,\omega_0A^2} = \frac{k}{b\,\omega_0} = \frac{m\omega_0}{b} = Q ,
$$

this time without any assumption of weak damping.

![Resonance curves for $Q = 2, 5, 20$: higher quality factors give taller and narrower peaks. At high $Q$ the width $\omega_0/Q$ is measured where the amplitude is $1/\sqrt2$ of its maximum, that is at half the maximum energy.](../../../figures/mechanics/oscillations/quality-factor.svg)

Ringing and tuning are linked. The energy decays with time constant $\tau_E = 1/2\beta = Q/\omega_0$, so

$$
\Delta\omega\cdot\tau_E = 1 .
$$

A narrow response *requires* a long ring. A system that settled at once could not tell nearby frequencies apart.

## Worked example: a tuning fork

A fork sounds the note A, $f_0 = 440\unit{Hz}$. A microphone shows that its amplitude halves every $2.8\unit{s}$.

- **Decay rate.** $e^{-\beta\cdot2.8\,\mathrm s} = \tfrac12$, so $\beta = \ln2/2.8\unit{s} = 0.248\unit{s^{-1}}$.
- **Quality factor.** $Q = \omega_0/2\beta = 2\pi\cdot440/(2\cdot0.2476) = 5.6\times10^3$.
- **Loss per cycle.** $2\pi/Q = 0.11\,\%$ of the energy.
- **Duration.** The amplitude falls by $e$ in $1/\beta = 4.0\unit{s}$, or $Q/\pi \approx 1780$ cycles.
- **Bandwidth.** $\Delta f = f_0/Q = 0.079\unit{Hz}$. A loudspeaker would have to be within about $0.04\unit{Hz}$ of the note to excite the fork strongly.

## Measuring Q

**From the decay.** Count the cycles $N_e$ in which the amplitude falls by a factor $e$; then $Q = \pi N_e$. Better, plot the logarithm of the amplitude against time and take the slope, which also shows whether the decay really is exponential.

**From the response.** Sweep the driving frequency and measure the width of the power peak; then $Q = \omega_0/\Delta\omega$. After each change of frequency one must wait several times $1/\beta$ for the steady state. For the fork that is over ten seconds a point, with a source stable to a few millihertz. High $Q$ is therefore usually measured from the decay, low $Q$ from the response.

## Typical values and adding losses

| Oscillator | $Q$ |
|---|---|
| car suspension with good shock absorbers | about $1$ |
| guitar string | $10^3$ |
| tuning fork | $10^3$ – $10^4$ |
| quartz crystal in a watch | $10^4$ – $10^6$ |
| superconducting microwave cavity | up to $10^{11}$ |

These are orders of magnitude; the value depends on the mounting, the surrounding gas and the temperature. When several mechanisms remove energy, the losses per cycle add, so the *inverses* of the partial quality factors add:

$$
\frac1Q = \frac1{Q_1} + \frac1{Q_2} + \cdots
$$

The total is always below the smallest of them. If a fork had $Q = 10\,000$ in vacuum and $5600$ in air, the air alone would account for $1/Q_\text{air} = 1/5600 - 1/10\,000$, or $Q_\text{air} \approx 12\,700$.

The formula also carries over to circuits. In a series circuit with inductance $L$, resistance $R$ and capacitance $C$ the charge obeys $L\ddot q + R\dot q + q/C = 0$. Replacing $m \to L$, $b \to R$, $k \to 1/C$ gives $Q = \frac1R\sqrt{L/C}$. For $1.0\unit{mH}$, $1.0\unit{nF}$ and $10\unit{\Omega}$, $Q = 100$ at $f_0 = 159\unit{kHz}$, a bandwidth of $1.6\unit{kHz}$.

## Checks and common mistakes

- **Dimensions.** $\sqrt{mk}/b$ is $\sqrt{\mathrm{kg}\cdot\mathrm{kg/s^2}}\,/\,(\mathrm{kg/s}) = 1$.
- **No friction.** For $b \to 0$, $Q \to \infty$: endless ringing and an infinitely narrow peak.
- **Mixing amplitude and energy.** A factor $e$ takes $Q/\pi$ cycles for the amplitude and $Q/2\pi$ for the energy.
- **Mixing widths.** $\omega_0/Q$ is the full width of the *power* curve. The amplitude curve, at half its own height, is wider, by about $\sqrt3$ for high $Q$.
- **"High quality is always better."** A clock wants high $Q$. A car suspension, a loudspeaker or a measuring needle wants $Q$ near or below $1$.
- **Assuming one Q for every amplitude.** The definition rests on drag proportional to velocity. With dry friction or turbulent drag the loss fraction changes as the motion dies away, and $Q$ is only a value at a given amplitude.

A system with several [normal modes](normal-modes.md) has a separate $Q$ for each.
