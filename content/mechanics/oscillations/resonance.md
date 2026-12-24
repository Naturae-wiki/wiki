---
id: mechanics/oscillations/resonance
title: Resonance
summary: The large amplitude response of an oscillator driven near its natural frequency.
prerequisites: [mechanics/oscillations/driven-oscillator]
tags: [oscillations, resonance, quality-factor]
aliases: [risonanza]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
references:
  - title: Light and Matter
    author: Benjamin Crowell
    url: https://www.lightandmatter.com/
    license: CC-BY-SA-3.0
    note: "Resonance section: amplitude at resonance proportional to Q, and width of the resonance proportional to f0/Q, checked."
---

Push a child on a swing once per cycle, always at the same point, and small pushes build up a large motion. Push at some other rhythm and half of your pushes work against the swing. **Resonance** is this strong response of an oscillator when the driving frequency is close to its natural frequency. The energy delivered in each cycle accumulates until friction removes as much as the drive supplies, so the less friction there is, the larger the response and the more exactly the frequency must be tuned. Height and sharpness of the peak are two sides of one number, the quality factor $Q$.

## The amplitude peak

A mass $m$ on a spring of stiffness $k$, with drag $-b\dot x$, is driven by a force $F_0\cos\omega t$. Its natural angular frequency is $\omega_0 = \sqrt{k/m}$, in $\mathrm{rad/s}$, and its damping rate is $\beta = b/2m$, in $\mathrm{s^{-1}}$. The page on the [driven oscillator](driven-oscillator.md) shows that it settles into an oscillation at the driving frequency $\omega$ with amplitude

$$
A(\omega) = \frac{F_0/m}{\sqrt{(\omega_0^2 - \omega^2)^2 + 4\beta^2\omega^2}} .
$$

The amplitude is largest where the expression under the root is smallest. Call $u = \omega^2$ and $D(u) = (\omega_0^2 - u)^2 + 4\beta^2u$. Then

$$
\frac{\dd D}{\dd u} = -2(\omega_0^2 - u) + 4\beta^2 = 0 \quad\Longrightarrow\quad u = \omega_0^2 - 2\beta^2 ,
$$

and since $D$ is a parabola opening upwards, this is a minimum. It corresponds to a real frequency only if $2\beta^2 < \omega_0^2$. Inserting it, $D = 4\beta^4 + 4\beta^2(\omega_0^2 - 2\beta^2) = 4\beta^2(\omega_0^2 - \beta^2)$. So for $\beta < \omega_0/\sqrt2$ there is a peak at

$$
\omega_r = \sqrt{\omega_0^2 - 2\beta^2}, \qquad A_\text{max} = \frac{F_0/m}{2\beta\sqrt{\omega_0^2-\beta^2}} .
$$

The peak lies slightly **below** $\omega_0$. As damping grows it moves to lower frequency and shrinks, and for $\beta \ge \omega_0/\sqrt2$ it is gone: $A$ then decreases steadily from its static value $F_0/k$. The left panel of the figure follows the maximum as it slides down.

![Left: amplitude relative to the static displacement $F_0/k$ against driving frequency, for four quality factors; the dot on each curve marks its maximum, which moves to lower frequency as damping grows. Right: mean absorbed power relative to its maximum. It always peaks at $\omega_0$, and its full width at half height is $\omega_0/Q$.](../../../figures/mechanics/oscillations/resonance-peak-and-width.svg)

## The quality factor as an amplifier

Define $Q = \omega_0/(2\beta)$, a pure number. A constant force $F_0$ would displace the mass by $F_0/k = F_0/(m\omega_0^2)$. At $\omega = \omega_0$ the amplitude is $F_0/(2m\beta\omega_0)$, so the ratio is

$$
\frac{A(\omega_0)}{F_0/k} = \frac{\omega_0^2}{2\beta\omega_0} = Q .
$$

$Q$ is the **amplification at resonance**. For weak damping $A_\text{max}$ is practically the same: at $Q = 10$ it is only $0.13\,\%$ larger. The meaning of $Q$ for the free, decaying motion, and typical values, are on the page about the [quality factor](quality-factor.md).

Why friction sets the height is clearest from the forces. At $\omega_0$ the spring force $-kx$ is exactly what is needed for the acceleration $-\omega_0^2x$. Nothing is left for the drive to balance except the drag, so $F_0 = b\omega_0A$.

## The width of the resonance

The mean power the drive delivers equals the power lost to drag, $\langle P\rangle = \tfrac12 b\,\omega^2A^2$. Inserting $A$ and using $b = 2m\beta$,

$$
\langle P\rangle = \frac{F_0^2}{2b}\;\frac{4\beta^2\omega^2}{(\omega_0^2 - \omega^2)^2 + 4\beta^2\omega^2} .
$$

The second fraction is at most $1$, and equals $1$ only when $\omega = \omega_0$. So the power peaks **exactly** at the natural frequency, whatever the damping, with $\langle P\rangle_\text{max} = F_0^2/2b$. It drops to half when the two terms of the denominator are equal,

$$
|\omega_0^2 - \omega^2| = 2\beta\omega .
$$

Below $\omega_0$ this reads $\omega^2 + 2\beta\omega - \omega_0^2 = 0$, and above it $\omega^2 - 2\beta\omega - \omega_0^2 = 0$. The positive roots are

$$
\omega_\mp = \sqrt{\omega_0^2 + \beta^2} \mp \beta ,
$$

and subtracting them gives the **full width at half maximum**

$$
\Delta\omega = \omega_+ - \omega_- = 2\beta = \frac{\omega_0}{Q} .
$$

For the absorbed power this is exact, not just an approximation for weak damping. For the curve of $A^2$ it holds when $Q \gg 1$. A high $Q$ means a peak that is both tall and narrow: the system responds strongly only within a fraction of about $1/Q$ of its natural frequency. This is why a resonant circuit can pick one radio station out of many.

## How long it takes

A sharp resonance is also slow. Starting from rest with a drive at exactly $\omega_0$, for weak damping the solution is very nearly

$$
x(t) \approx \frac{QF_0}{k}\left(1 - e^{-\beta t}\right)\sin\omega_0t .
$$

The amplitude approaches its final value with time constant $1/\beta = 2Q/\omega_0$, that is $Q/\pi$ cycles. An oscillator that distinguishes finely between frequencies needs many cycles to do it: the width in frequency times the build-up time is $2\beta\cdot(1/\beta) = 2$, always.

**Without damping** there is no final value. For $\beta \to 0$ the bracket becomes $\beta t$, and with $Q = \omega_0/2\beta$ and $k = m\omega_0^2$

$$
x(t) = \frac{F_0}{2m\omega_0}\,t\,\sin\omega_0t .
$$

The amplitude grows in proportion to time, not suddenly to infinity. A real system then leaves the linear regime, or breaks.

## Worked example

Take $m = 0.50\unit{kg}$, $k = 200\unit{N/m}$, $b = 0.10\unit{kg/s}$ and $F_0 = 0.10\unit{N}$. Then $\omega_0 = 20\unit{rad/s}$, $\beta = 0.10\unit{s^{-1}}$ and $Q = 20/0.20 = 100$.

- **At resonance.** Applied slowly, the force moves the mass by $F_0/k = 0.50\unit{mm}$. At $\omega_0$ it produces $A = 100\cdot0.50\unit{mm} = 5.0\unit{cm}$.
- **Just off resonance.** At $\omega = 21\unit{rad/s}$, only $5\,\%$ away, $A = 0.20/\sqrt{(400 - 441)^2 + 4\cdot0.10^2\cdot441} = 0.20/\sqrt{1681 + 17.6} = 4.9\times10^{-3}\unit{m}$, ten times less.
- **Width.** $\Delta\omega = 0.20\unit{rad/s}$, which is $1\,\%$ of $\omega_0$. The half-power points are $19.90$ and $20.10\unit{rad/s}$, where $A = 3.5\unit{cm}$, or $1/\sqrt2$ of the maximum.
- **Shift of the peak.** $\omega_r = \sqrt{400 - 0.02} = 19.9995\unit{rad/s}$, far smaller than the width.
- **Power.** $F_0^2/2b = 0.010/0.20 = 0.050\unit{W}$. The stored energy is $\tfrac12kA^2 = 0.25\unit{J}$, which the drive needs many cycles to deliver: the amplitude reaches $95\,\%$ of its final value after about $3/\beta = 30\unit{s}$.

## Checks and common mistakes

- **Dimensions.** $\omega_0/Q$ is a frequency because $Q$ is a pure number, and $F_0^2/b$ is $\mathrm{N^2\,s/kg} = \mathrm{W}$.
- **Three close frequencies.** The amplitude peaks at $\sqrt{\omega_0^2 - 2\beta^2}$, the free oscillation runs at $\sqrt{\omega_0^2 - \beta^2}$, and the power peaks at $\omega_0$. For $Q \gg 1$ the differences are far smaller than the width.
- **"At resonance the force and the displacement are in phase."** They are a quarter cycle apart at $\omega_0$. It is the *velocity* that is in phase with the force.
- **Mixing two widths.** The half-width of the power curve is about $\beta$, its full width $2\beta$. The amplitude at the half-power points is $0.71$ of its maximum, not one half.
- **Calling every large oscillation resonance.** The Tacoma Narrows bridge, which collapsed in 1940, is often given as an example, but the wind was steady. The motion of the deck itself drew energy from the flow, a self-excited oscillation called *flutter*.

## Where it appears

Buildings, engine mounts and turbines are designed so that their natural frequencies stay away from those of the forces on them, or with enough damping to lower the peak. Other devices seek resonance: tuned circuits, quartz clocks, musical instruments and [magnetic resonance imaging](../../medical-physics/medical-physics/magnetic-resonance-imaging.md). Systems with several natural frequencies, the [normal modes](normal-modes.md), have one resonance for each. If the restoring force is not linear the peak bends over and the response can jump ([Duffing oscillator](../nonlinear-dynamics-and-chaos/duffing-oscillator.md)); if it is the *stiffness* that varies in time, as when a child pumps a swing, the effect is [parametric resonance](parametric-resonance.md).
