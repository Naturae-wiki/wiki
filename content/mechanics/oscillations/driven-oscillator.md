---
id: mechanics/oscillations/driven-oscillator
title: Driven oscillator
summary: An oscillator under a periodic external force, settling to steady motion at the driving frequency.
prerequisites: [mechanics/oscillations/damped-oscillator]
tags: [oscillations, driven, steady-state]
aliases: [oscillatore forzato, oscillazioni forzate]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
references:
  - title: Light and Matter
    author: Benjamin Crowell
    url: https://www.lightandmatter.com/
    license: CC-BY-SA-3.0
    note: "Resonance section: steady-state amplitude A = F_m/(m sqrt((w^2-w0^2)^2 + w0^2 w^2/Q^2)) checked against the form given here."
---

Hold the top of a spring with a weight on it and move your hand slowly up and down: the weight follows. Move it quickly and the weight hardly stirs, going down as your hand goes up. In both cases, once an irregular start has passed, the weight moves at the rhythm of **your hand**, not at its own. This is the central fact about the **driven oscillator**: a [damped oscillator](damped-oscillator.md) under a periodic external force forgets how it started and settles into a steady motion at the driving frequency, with an amplitude and a delay fixed by the system and the drive.

## Equation of motion

A mass $m$ is held by a spring of stiffness $k$ and slowed by a drag $-b\dot x$. A force $F_0\cos\omega t$ is applied to it, with amplitude $F_0$ (in $\mathrm{N}$) and angular frequency $\omega$ (in $\mathrm{rad/s}$), both chosen from outside. Shaking the far end of the spring by $Y\cos\omega t$, as the hand does, is the same problem with $F_0 = kY$. Newton's second law, $m\ddot x = -kx - b\dot x + F_0\cos\omega t$, divided by $m$, is

$$
\ddot x + 2\beta\,\dot x + \omega_0^2\,x = \frac{F_0}{m}\cos\omega t, \qquad \omega_0 = \sqrt{\frac km}, \quad \beta = \frac{b}{2m} .
$$

Two frequencies now appear, and they must not be confused: $\omega_0$ belongs to the system, $\omega$ to the drive. The damping rate $\beta$ is in $\mathrm{s^{-1}}$.

## Transient and steady state

Let $x_1(t)$ and $x_2(t)$ be two solutions with the same drive but different starts. Subtract their equations: the right-hand sides cancel, so $x_1 - x_2$ obeys the equation *without* a force. That is the free damped oscillator, whose solutions all die away when $\beta > 0$, as $e^{-\beta t}$ for light damping. So all solutions approach one another.

The general solution is therefore

$$
x(t) = \underbrace{A\cos(\omega t - \delta)}_{\text{steady state}} + \underbrace{x_\text{free}(t)}_{\text{transient}} ,
$$

where the constants of the initial conditions sit only in the transient. The top panel of the figure shows two different starts merging. This superposition is a property of the [linear equation](../../differential-equations/ordinary-differential-equations/second-order-linear-odes.md) and fails for nonlinear oscillators.

![Top: an oscillator with $\omega_0 = 20$ rad/s and $\beta = 2$ per second, driven at 15 rad/s and released from rest at two different positions. After a few times $1/\beta = 0.5$ s both follow the same steady motion. Bottom: the phase lag of the steady motion behind the force, for three values of the quality factor $Q = \omega_0/2\beta$. All curves pass through 90 degrees at $\omega = \omega_0$.](../../../figures/mechanics/oscillations/driven-transient-and-phase.svg)

## Amplitude and phase lag

To find the steady state, write the force as the real part of $F_0e^{i\omega t}$ and look for $x = \mathrm{Re}\,[\tilde A\,e^{i\omega t}]$, with $\tilde A$ a complex constant. Since the coefficients are real, the real part of a complex solution solves the real equation. Each time derivative multiplies by $i\omega$, so after cancelling $e^{i\omega t}$

$$
\left(\omega_0^2 - \omega^2 + 2i\beta\omega\right)\tilde A = \frac{F_0}{m} .
$$

A differential equation has become an algebraic one. Write $\tilde A = Ae^{-i\delta}$, so that $x = A\cos(\omega t - \delta)$. The bracket is a complex number with modulus $\sqrt{(\omega_0^2 - \omega^2)^2 + 4\beta^2\omega^2}$ and argument $\delta$. Hence

$$
A(\omega) = \frac{F_0/m}{\sqrt{(\omega_0^2 - \omega^2)^2 + 4\beta^2\omega^2}}, \qquad
\tan\delta = \frac{2\beta\omega}{\omega_0^2 - \omega^2} .
$$

The imaginary part $2\beta\omega$ is positive, so $\delta$ lies between $0$ and $\pi$: the response always lags *behind* the force. Above $\omega_0$ the tangent is negative and $\delta$ is in the second quadrant, between $90^\circ$ and $180^\circ$.

## Three regimes

What limits the motion depends on the frequency. The spring force has amplitude $kA$, the drag $b\omega A$ and the inertial term $m\omega^2A$, so each takes its turn as $\omega$ grows.

- **Slow drive, $\omega \ll \omega_0$: the spring decides.** $A \to F_0/(m\omega_0^2) = F_0/k$, the displacement under a constant force, and $\delta \to 0$. The mass moves in step with the force.
- **Drive at $\omega = \omega_0$: friction decides.** The spring force and the inertial term cancel, and the drive has only drag to work against. Then $A = F_0/(2m\beta\omega_0) = F_0/(b\omega_0)$ and $\delta = 90^\circ$. The *velocity* is in step with the force, which therefore pushes along the motion at every instant.
- **Fast drive, $\omega \gg \omega_0$: inertia decides.** $A \to F_0/(m\omega^2)$, as for a free mass, and $\delta \to 180^\circ$. The mass is on the left when the force points right.

The lower panel of the figure shows the passage from $0^\circ$ to $180^\circ$. It is gradual for strong damping and almost a jump for weak damping, but it always goes through $90^\circ$ at $\omega_0$. How tall and how narrow the amplitude peak near $\omega_0$ is forms the subject of [resonance](resonance.md).

## Energy balance

In the steady state the velocity is $\dot x = -\omega A\sin(\omega t - \delta)$, and the drag removes power $b\dot x^2$. Averaged over a cycle, with $\langle\sin^2\rangle = \tfrac12$, that is $\tfrac12 b\,\omega^2A^2$. The drive supplies

$$
\langle F\dot x\rangle = -F_0\omega A\,\langle\cos\omega t\,\sin(\omega t - \delta)\rangle = \tfrac12F_0\,\omega A\sin\delta ,
$$

because $\sin(\omega t - \delta) = \sin\omega t\cos\delta - \cos\omega t\sin\delta$, and only the product $\cos\omega t\cos\omega t$ has a nonzero average, $\tfrac12$. The two are equal: taking the argument of the bracket above, $\sin\delta = 2\beta\omega\,(mA/F_0) = b\omega A/F_0$, so $\tfrac12F_0\omega A\sin\delta = \tfrac12 b\omega^2A^2$. Per cycle, the drive replaces exactly what friction removes.

Within a cycle the balance is not exact. The stored energy $\tfrac12 m\dot x^2 + \tfrac12kx^2$ rises and falls, because kinetic and potential energy have different maxima, $\tfrac12m\omega^2A^2$ and $\tfrac12m\omega_0^2A^2$. It is constant only when $\omega = \omega_0$.

## Worked example

Take $m = 0.50\unit{kg}$, $k = 200\unit{N/m}$, $b = 0.10\unit{kg/s}$ and $F_0 = 0.10\unit{N}$. Then $\omega_0 = 20\unit{rad/s}$, $\beta = 0.10\unit{s^{-1}}$ and $F_0/m = 0.20\unit{m/s^2}$. A constant force of this size would shift the mass by $F_0/k = 0.50\unit{mm}$. At $\omega = 10\unit{rad/s}$, for instance,

$$
A = \frac{0.20}{\sqrt{(400 - 100)^2 + 4\cdot0.10^2\cdot10^2}} = \frac{0.20}{\sqrt{90\,000 + 4}} = 6.67\times10^{-4}\unit{m} .
$$

| $\omega$ | $A$ | $A/(F_0/k)$ | $\delta$ | mean power |
|---|---|---|---|---|
| $10\unit{rad/s}$ | $0.667\unit{mm}$ | $1.33$ | $0.38^\circ$ | $2.2\unit{\mu W}$ |
| $20\unit{rad/s}$ | $50\unit{mm}$ | $100$ | $90^\circ$ | $50\unit{mW}$ |
| $30\unit{rad/s}$ | $0.400\unit{mm}$ | $0.80$ | $179.3^\circ$ | $7.2\unit{\mu W}$ |

The same small force gives a hundred times more displacement at $\omega_0$ and thousands of times more power. Compare the forces there: the spring pulls with up to $kA = 200\cdot0.050 = 10\unit{N}$, a hundred times the drive, and the inertial term $m\omega_0^2A$ is also $10\unit{N}$ and opposite. The drag is $b\omega_0A = 0.10\unit{N}$, exactly the size of the drive. A tiny force steers a large one only because the large ones cancel. But it takes patience: the transient fades with time constant $1/\beta = 10\unit{s}$, about $32$ cycles.

## Checks, mistakes and connections

- **Dimensions.** $F_0/m$ has dimension $[L][T]^{-2}$ and the square root $[T]^{-2}$, so $A$ is a length.
- **No drive.** For $F_0 \to 0$ the steady state vanishes and only the free damped motion is left.
- **"It oscillates at its natural frequency."** Only the transient does, at $\sqrt{\omega_0^2 - \beta^2}$. The steady state has the frequency of the drive, however far that is from $\omega_0$.
- **The wrong branch of the arctangent.** For $\omega > \omega_0$ a calculator returns a negative angle; add $180^\circ$.
- **Applying the steady state too early.** Before a few times $1/\beta$, transient and steady state overlap, and the displacement can exceed $A$, as in the figure.

The model assumes a linear spring and a force that does not depend on $x$. A stiffening spring bends the response curve ([Duffing oscillator](../nonlinear-dynamics-and-chaos/duffing-oscillator.md)), and modulating the stiffness instead of pushing gives [parametric resonance](parametric-resonance.md). A drive that is periodic but not sinusoidal is no harder: split it into a [Fourier series](../../analysis/fourier-analysis-and-transforms/fourier-series.md), solve for each term, and add.
