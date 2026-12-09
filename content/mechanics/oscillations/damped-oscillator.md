---
id: mechanics/oscillations/damped-oscillator
title: Damped oscillator
summary: A harmonic oscillator with friction, showing underdamped, critically damped and overdamped behaviour.
prerequisites: [mechanics/oscillations/harmonic-oscillator]
tags: [oscillations, damping, friction]
aliases: [oscillatore smorzato, oscillazioni smorzate]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
references:
  - title: Light and Matter
    author: Benjamin Crowell
    url: https://www.lightandmatter.com/
    license: CC-BY-SA-3.0
    note: "Damped oscillator chapter: amplitude decay constant b/2m for the force -bv checked."
---

Real oscillators lose energy to friction or other dissipative effects. The simplest model adds a drag force proportional to velocity to the [harmonic oscillator](harmonic-oscillator.md), and the motion then falls into three distinct regimes.

## Equation of motion

For a mass $m$ on a spring of stiffness $k$, with a drag force $-b\dot x$ ($b$ the damping coefficient, in $\mathrm{kg/s}$), Newton's law reads $m\ddot x = -kx - b\dot x$. Dividing by $m$,

$$
\ddot x + 2\beta\,\dot x + \omega_0^2\,x = 0, \qquad \beta = \frac{b}{2m},\quad \omega_0 = \sqrt{\frac{k}{m}} .
$$

Here $\beta$ is the damping rate (units $\mathrm{s^{-1}}$) and $\omega_0$ is the natural frequency without damping. Trying $x = e^{st}$ gives the characteristic equation $s^2 + 2\beta s + \omega_0^2 = 0$, so $s = -\beta\pm\sqrt{\beta^2 - \omega_0^2}$. The sign of $\beta^2-\omega_0^2$ decides the behaviour.

## The three regimes

**Underdamped, $\beta<\omega_0$.** The roots are complex and

$$
x(t) = A\,e^{-\beta t}\cos(\omega_d t + \varphi), \qquad \omega_d = \sqrt{\omega_0^2 - \beta^2}.
$$

The system oscillates at a slightly lower frequency $\omega_d$ inside a decaying envelope $e^{-\beta t}$, so the amplitude falls by a factor $e$ in time $1/\beta$.

**Critically damped, $\beta = \omega_0$.** The roots coincide at $s=-\beta$ and $x(t) = (C + Dt)\,e^{-\beta t}$. The system returns to equilibrium in the shortest time without oscillating; this is the aim in door closers and analogue meters.

**Overdamped, $\beta>\omega_0$.** Both roots are real and negative, $s_\pm = -\beta\pm\sqrt{\beta^2-\omega_0^2}$, and $x = C_+e^{s_+t}+C_-e^{s_-t}$. The return is slow, controlled by the slower root $s_+$, which tends to $-\omega_0^2/2\beta$ for very strong damping. The critical value of the coefficient is $b_c = 2\sqrt{mk}$.

Limiting check: for $\beta\to0$ the underdamped formula reduces to $\omega_d\to\omega_0$ and $x = A\cos(\omega_0t+\varphi)$.

## Energy loss and quality factor

The energy $E\approx\tfrac12 kA^2e^{-2\beta t}$ decays at twice the amplitude rate. The dimensionless quality factor

$$
Q = \frac{\omega_0}{2\beta} = \frac{\sqrt{km}}{b}
$$

counts how many oscillations the system makes before the energy has fallen noticeably: for $Q\gg1$ the fraction of energy lost per cycle is approximately $2\pi/Q$.

**Example.** Take $m = 0.5\unit{kg}$, $k = 200\unit{N/m}$, $b = 0.1\unit{kg/s}$. Then $\omega_0 = 20\unit{rad/s}$, $\beta = 0.1/(2\cdot0.5) = 0.1\unit{s^{-1}}$ and $\omega_d = \sqrt{400-0.01} \approx 19.9997\unit{rad/s}$, essentially $\omega_0$. The quality factor is $Q = 20/(0.2) = 100$, and the amplitude falls by $1/e$ in $1/\beta = 10\unit{s}$. In one period $T = 0.314\unit{s}$ the energy is multiplied by $e^{-2\beta T} = e^{-0.0628} \approx 0.939$, so $6.1\%$ is lost, close to $2\pi/Q = 6.3\%$. The critical damping coefficient is $b_c = 2\sqrt{0.5\cdot200} = 20\unit{kg/s}$, two hundred times larger.

Dimensional check: $[b/m] = [M][T]^{-1}/[M] = [T]^{-1}$, as required for $\beta$.
