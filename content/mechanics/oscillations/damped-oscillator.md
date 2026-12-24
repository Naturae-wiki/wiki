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

A plucked string falls silent, a swing left alone comes to rest, a car stops bouncing after a bump. Real oscillators lose energy, and the question is how. With little friction the system still oscillates, inside a shrinking envelope. With a lot, it creeps back to equilibrium without ever oscillating. Between the two lies one special amount of damping where the return is as quick as it can be without overshoot. The simplest model that shows all three adds a drag force proportional to velocity to the [harmonic oscillator](harmonic-oscillator.md).

## Equation of motion

A mass $m$ (in $\mathrm{kg}$) on a spring of stiffness $k$ (in $\mathrm{N/m}$) also feels a drag $-b\dot x$, opposite to its velocity, where $b$ is the **damping coefficient**, in $\mathrm{kg/s}$. This is the form of viscous [drag](../newtonian-dynamics/drag-forces.md) at low speed, and of an oil-filled shock absorber to a first approximation. Newton's law reads $m\ddot x = -kx - b\dot x$. Dividing by $m$,

$$
\ddot x + 2\beta\,\dot x + \omega_0^2\,x = 0, \qquad \beta = \frac{b}{2m},\quad \omega_0 = \sqrt{\frac{k}{m}} .
$$

Here $\beta$ is the **damping rate**, in $\mathrm{s^{-1}}$, and $\omega_0$ is the natural angular frequency without damping. Both are inverse times: $\beta$ says how fast friction acts, $\omega_0$ how fast the spring does. Everything depends on which is larger.

To solve the equation, try $x = e^{st}$. Each derivative multiplies by $s$, so

$$
s^2 + 2\beta s + \omega_0^2 = 0 \quad\Longrightarrow\quad s = -\beta\pm\sqrt{\beta^2 - \omega_0^2} .
$$

The sign of $\beta^2 - \omega_0^2$ gives three cases. Each general solution below has two constants, fixed by the initial position and velocity.

## Underdamped: β < ω₀

The square root is imaginary, $s = -\beta \pm i\omega_d$, with

$$
\omega_d = \sqrt{\omega_0^2 - \beta^2} .
$$

By Euler's formula, $e^{(-\beta\pm i\omega_d)t} = e^{-\beta t}(\cos\omega_d t \pm i\sin\omega_d t)$. The real combinations of these two solutions are $e^{-\beta t}\cos\omega_d t$ and $e^{-\beta t}\sin\omega_d t$, and together they can be written as

$$
x(t) = A\,e^{-\beta t}\cos(\omega_d t + \varphi) .
$$

The system oscillates at the slightly lower frequency $\omega_d$ inside the envelope $\pm A e^{-\beta t}$, which falls by a factor $e$ in each time $1/\beta$. The period $T_d = 2\pi/\omega_d$ stays the same as the swings shrink, and each maximum is smaller than the one before by the constant factor $e^{-\beta T_d}$. The logarithm of the ratio of one maximum to the next, $\beta T_d$, is the *logarithmic decrement*: measuring two successive maxima is a direct way to find $\beta$.

![Release from rest with $\omega_0 = 20$ rad/s. Left: light damping, $\beta = 1$ per second; the motion stays inside a dashed envelope that falls to 0.37 of its initial value after 1 s. Right: the three regimes. The underdamped system overshoots, the critically damped one returns without overshoot, the overdamped one creeps back.](../../../figures/mechanics/oscillations/damping-regimes.svg)

## Critically damped and overdamped

**Critical damping, $\beta = \omega_0$.** The two roots coincide, $s = -\beta$, and the method yields only $e^{-\beta t}$. The second solution is $te^{-\beta t}$. To check it, compute $\dot x = (1 - \beta t)e^{-\beta t}$ and $\ddot x = (\beta^2 t - 2\beta)e^{-\beta t}$; then

$$
\ddot x + 2\beta\dot x + \beta^2x = \left[(\beta^2t - 2\beta) + (2\beta - 2\beta^2t) + \beta^2t\right]e^{-\beta t} = 0 .
$$

So $x(t) = (C + Dt)\,e^{-\beta t}$. In terms of the coefficient $b$ this happens at the critical value $b_c = 2m\omega_0 = 2\sqrt{mk}$.

**Overdamped, $\beta > \omega_0$.** Both roots are real and negative, and

$$
x(t) = C_+e^{s_+t} + C_-e^{s_-t}, \qquad s_\pm = -\beta\pm\sqrt{\beta^2 - \omega_0^2} .
$$

At late times the slower root $s_+$ dominates. Since $s_+s_- = \omega_0^2$, it can be written as $s_+ = -\omega_0^2/(\beta + \sqrt{\beta^2 - \omega_0^2})$, which tends to $-\omega_0^2/2\beta = -k/b$ for strong damping. The *more* friction, the *slower* the return: the mass is pushed through treacle by the spring, with inertia playing no part.

**Which is quickest?** The late decay rate is $\beta$ below critical damping and $|s_+|$ above it, and both are less than $\omega_0$. Only at $\beta = \omega_0$ does the rate reach $\omega_0$. That is why door closers and the needles of measuring instruments are damped near the critical value. If a small overshoot is acceptable, slightly less damping settles sooner: for the system in the figure, released from rest, the displacement stays within $5\,\%$ of its initial value after $0.24\unit{s}$ at critical damping, but already after $0.15\unit{s}$ at $\beta = 0.7\,\omega_0$. It takes $0.73\unit{s}$ at $\beta = 50\unit{s^{-1}}$.

## Where the energy goes

The mechanical energy $E = \tfrac12 m\dot x^2 + \tfrac12 kx^2$ changes at the rate

$$
\frac{\dd E}{\dd t} = \dot x\,(m\ddot x + kx) = \dot x\,(-b\dot x) = -b\dot x^2 ,
$$

the power of the drag force. It is never positive, and it vanishes at the turning points, where the body is at rest: the energy falls in steps, fastest when the body passes near the centre. For light damping the steps are small and the average trend is

$$
E(t) \approx E(0)\,e^{-2\beta t},
$$

twice the rate of the amplitude, because energy goes as amplitude squared. How weakly a system is damped is expressed by the dimensionless [quality factor](quality-factor.md)

$$
Q = \frac{\omega_0}{2\beta} = \frac{\sqrt{km}}{b} .
$$

For $Q \gg 1$ the fraction of energy lost per cycle is $1 - e^{-2\beta T_d} \approx 2\beta\cdot2\pi/\omega_0 = 2\pi/Q$. Critical damping corresponds to $Q = \tfrac12$.

## Worked example

Take $m = 0.50\unit{kg}$ and $k = 200\unit{N/m}$, so $\omega_0 = 20\unit{rad/s}$ and $b_c = 2\sqrt{0.50\cdot200} = 20\unit{kg/s}$. Compare two dampers.

| | $b = 0.10\unit{kg/s}$ | $b = 1.0\unit{kg/s}$ |
|---|---|---|
| $\beta = b/2m$ | $0.10\unit{s^{-1}}$ | $1.0\unit{s^{-1}}$ |
| $Q = \omega_0/2\beta$ | $100$ | $10$ |
| $\omega_d$ | $19.9997\unit{rad/s}$ | $19.975\unit{rad/s}$ |
| amplitude ratio per cycle, $e^{-\beta T_d}$ | $0.969$ | $0.730$ |
| energy lost per cycle | $6.1\,\%$ | $46.7\,\%$ |
| estimate $2\pi/Q$ | $6.3\,\%$ | $62.8\,\%$ |

The frequency barely moves, even when nearly half the energy goes in each cycle: friction shows up in the amplitude long before it shows up in the timing. The estimate $2\pi/Q$ is good at $Q = 100$ and poor at $Q = 10$. With the stronger damper, a block released from rest at $5.0\unit{cm}$ returns after five periods, $1.57\unit{s}$, to a maximum of $5.0\,e^{-1.573} = 1.04\unit{cm}$.

The reasoning can be run backwards to measure a damper. Suppose successive maxima on one side are $5.00$ and $3.65\unit{cm}$, and are $0.3146\unit{s}$ apart. Then $\beta = \ln(5.00/3.65)/0.3146 = 1.0\unit{s^{-1}}$, and $b = 2m\beta = 1.0\unit{kg/s}$, with no need to know the drag force directly.

## Checks and common mistakes

- **Dimensions.** $[b/m] = [M][T]^{-1}/[M] = [T]^{-1}$, as required for $\beta$.
- **No damping.** For $\beta \to 0$, $\omega_d \to \omega_0$ and $x = A\cos(\omega_0 t + \varphi)$, the free oscillator.
- **No spring.** For $k \to 0$ the roots become $s_+ = 0$ and $s_- = -b/m$: the body coasts to a halt at some point and stays there, as it should with drag alone.
- **More damping is not always faster.** Beyond the critical value the return slows down again.
- **Factors of two.** Some books write the equation with $\gamma = b/m = 2\beta$. Then the amplitude decays as $e^{-\gamma t/2}$ and the energy as $e^{-\gamma t}$. Check which convention is in use.
- **"Critical damping never crosses zero."** Released from rest it does not, but if thrown hard enough towards the centre, it crosses once: $C + Dt$ has one root.

## Limits and connections

Drag proportional to velocity is a model. Dry [kinetic friction](../newtonian-dynamics/kinetic-friction.md) has constant size, and makes the amplitude shrink by equal *amounts* per cycle, a straight line instead of an exponential, until the body sticks. Drag in air at everyday speeds grows as the square of the velocity, so large swings are damped more strongly than small ones.

The next step is the [driven oscillator](driven-oscillator.md), where an external force replaces the energy that damping removes; the free motion found here survives there as the transient. In Lagrangian mechanics this friction enters through the [Rayleigh dissipation function](../lagrangian-mechanics/rayleigh-dissipation-function.md).
