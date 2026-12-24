---
id: mechanics/oscillations/harmonic-oscillator
title: Simple harmonic oscillator
summary: A system with a linear restoring force, oscillating sinusoidally at a fixed frequency.
prerequisites: [mechanics/newtonian-dynamics/spring-force]
tags: [oscillations, harmonic, springs]
aliases: [oscillatore armonico semplice, oscillatore armonico, moto armonico semplice]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

Pull a block on a spring to one side and let go. The spring pulls it back, the block arrives at the middle with speed, overshoots, is slowed on the other side, stops, and comes back. Two ingredients are enough: a force that always points back to the equilibrium position, and inertia that carries the body through it. When the force is exactly **proportional to the displacement**, the motion is a pure sine wave whose frequency does not depend on how far you pulled. That system is the **simple harmonic oscillator**. It matters far beyond springs, because a system slightly displaced from stable equilibrium nearly always feels a force of this form.

## The equation of motion

Let a body of mass $m$ (in $\mathrm{kg}$) move along a line, with displacement $x$ (in $\mathrm{m}$) measured from equilibrium. It is attached to a spring of stiffness $k$ (in $\mathrm{N/m}$), which exerts the [spring force](../newtonian-dynamics/spring-force.md) $F = -kx$. The minus sign says that the force opposes the displacement. Newton's second law, $m\ddot x = F$, gives

$$
m\ddot x = -kx \quad\Longrightarrow\quad \ddot x + \omega_0^2\,x = 0, \qquad \omega_0 = \sqrt{\frac{k}{m}} .
$$

The constant $\omega_0$ is the **natural angular frequency**, in $\mathrm{rad/s}$. Any quantity $q$ that obeys $\ddot q + \omega_0^2 q = 0$, whether a length, an angle or an electric charge, is a harmonic oscillator.

## Solving it

We need a function whose second derivative is itself times $-\omega_0^2$. Cosine and sine both qualify:

$$
\frac{\dd^2}{\dd t^2}\cos\omega_0 t = -\omega_0^2\cos\omega_0 t, \qquad \frac{\dd^2}{\dd t^2}\sin\omega_0 t = -\omega_0^2\sin\omega_0 t .
$$

The equation is linear, so any combination $x(t) = C\cos\omega_0 t + S\sin\omega_0 t$ is a solution too. At $t = 0$ it gives $x(0) = C$ and $\dot x(0) = \omega_0 S$. Calling the initial position $x_0$ and the initial velocity $v_0$,

$$
x(t) = x_0\cos\omega_0 t + \frac{v_0}{\omega_0}\sin\omega_0 t .
$$

**There is no other solution.** Suppose two solutions had the same $x_0$ and $v_0$. Their difference $d(t)$ also obeys $\ddot d = -\omega_0^2 d$, with $d(0) = \dot d(0) = 0$. The quantity $\dot d^2 + \omega_0^2 d^2$ has derivative $2\dot d\,(\ddot d + \omega_0^2 d) = 0$, so it keeps its initial value, zero. A sum of two squares vanishes only if both do, so $d = 0$ at all times. The general theory is on the page about [second-order linear equations](../../differential-equations/ordinary-differential-equations/second-order-linear-odes.md).

The same motion can be written as a single cosine. Expanding $A\cos(\omega_0 t + \varphi) = A\cos\varphi\cos\omega_0 t - A\sin\varphi\sin\omega_0 t$ and comparing terms gives $A\cos\varphi = x_0$ and $A\sin\varphi = -v_0/\omega_0$, hence

$$
x(t) = A\cos(\omega_0 t + \varphi), \qquad A = \sqrt{x_0^2 + \frac{v_0^2}{\omega_0^2}}, \qquad \tan\varphi = -\frac{v_0}{\omega_0 x_0} .
$$

$A$ is the **amplitude**, the largest displacement, and $\varphi$ the **phase**, which says where in the cycle the motion starts. The tangent alone leaves two choices for $\varphi$; the signs of $x_0$ and $-v_0$ pick the right quadrant.

## Period, velocity and acceleration

The cosine repeats when its argument grows by $2\pi$, so the **period** $T$ and the **frequency** $f$ are

$$
T = \frac{2\pi}{\omega_0} = 2\pi\sqrt{\frac mk}, \qquad f = \frac1T = \frac{\omega_0}{2\pi} .
$$

The amplitude does not appear. A wide swing covers more distance but is driven by a proportionally larger force, and the two effects cancel exactly. This property is called **isochronism**, and it is what makes oscillators good clocks.

Differentiating the solution once and twice,

$$
v(t) = -\omega_0 A\sin(\omega_0 t + \varphi), \qquad a(t) = -\omega_0^2 A\cos(\omega_0 t + \varphi) = -\omega_0^2\,x(t) .
$$

The largest speed is $\omega_0 A$, reached at equilibrium, where the force is zero. The largest acceleration is $\omega_0^2 A$, reached at the turning points, where the speed is zero. The velocity runs a quarter of a period ahead of the position, and the acceleration is always opposite to the position. The figure shows this for the numbers of the next section.

![Position, velocity and acceleration of the block in the worked example. At a turning point (first dotted line) the velocity is zero and the acceleration is largest, directed back to the centre. At equilibrium (second dotted line) the speed is largest and the acceleration is zero.](../../../figures/mechanics/oscillations/harmonic-motion-graphs.svg)

## Worked example

A block of $m = 0.50\unit{kg}$ on a frictionless table is attached to a spring with $k = 200\unit{N/m}$. At $t = 0$ it is at $x_0 = 3.0\unit{cm}$, moving towards the centre with $v_0 = -0.80\unit{m/s}$.

- **Frequency.** $\omega_0 = \sqrt{200/0.50} = 20\unit{rad/s}$, so $f = 3.18\unit{Hz}$ and $T = 0.314\unit{s}$.
- **Amplitude.** $v_0/\omega_0 = -0.040\unit{m}$, so $A = \sqrt{0.030^2 + 0.040^2} = 0.050\unit{m}$. The initial push makes the block travel further than its starting point.
- **Phase.** $\cos\varphi = 0.030/0.050 = 0.60$ and $\sin\varphi = 0.040/0.050 = 0.80$, so $\varphi = 0.927\unit{rad}$, or $53.1^\circ$.
- **Extremes.** The top speed is $20\cdot0.050 = 1.0\unit{m/s}$ and the largest acceleration $20^2\cdot0.050 = 20\unit{m/s^2}$, about twice that of free fall.
- **First turning point.** The block stops at $x = -A$, when $\omega_0 t + \varphi = \pi$, that is at $t = (\pi - 0.927)/20 = 0.111\unit{s}$.

**Check.** The energy at the start is $\tfrac12 mv_0^2 + \tfrac12 kx_0^2 = 0.16 + 0.09 = 0.25\unit{J}$. At the turning point it is $\tfrac12 kA^2 = \tfrac12\cdot200\cdot0.050^2 = 0.25\unit{J}$, the same, as it must be without friction. The bookkeeping of kinetic and potential energy has its own page, [energy of the harmonic oscillator](energy-of-the-harmonic-oscillator.md).

## The same equation elsewhere

In each case a stiffness is divided by an inertia.

| System | Variable | $\omega_0$ |
|---|---|---|
| mass on a spring | displacement $x$ | $\sqrt{k/m}$ |
| [simple pendulum](simple-pendulum.md) of length $L$, small swings | angle $\theta$ | $\sqrt{g/L}$ |
| [torsion pendulum](torsion-pendulum.md), torsion constant $\kappa$, moment of inertia $I$ | angle $\theta$ | $\sqrt{\kappa/I}$ |
| circuit with inductance $\mathcal L$ and capacitance $\mathcal C$ | charge $q$ | $1/\sqrt{\mathcal L\mathcal C}$ |

A mass **hanging** from a spring also belongs here. At rest the spring is stretched by $s$, with $ks = mg$. At a distance $x$ below that point the downward force is $mg - k(s + x) = -kx$. Gravity has disappeared from the equation: it shifts the equilibrium but leaves the frequency alone. For the block above, $s = 0.50\cdot9.81/200 = 2.5\unit{cm}$.

The reason the list is so long is that near a stable equilibrium a smooth potential energy looks like a parabola, as shown in [small oscillations](small-oscillations.md).

## Checks, limits and common mistakes

- **Dimensions.** $[k/m] = [M][T]^{-2}/[M] = [T]^{-2}$, so $\omega_0$ has dimension $[T]^{-1}$.
- **Weak spring.** As $k \to 0$, $\sin(\omega_0 t)/\omega_0 \to t$ and the solution becomes $x = x_0 + v_0 t$: uniform motion, right for a free body.
- **Not every oscillation is harmonic.** A ball bouncing on the floor repeats its motion, but its force is not proportional to a displacement, and its period does depend on the height.
- **Zero velocity is not zero acceleration.** At the turning points the body is momentarily at rest, yet the force on it is at its largest.
- **Do not mix $\omega_0$ and $f$.** They differ by a factor $2\pi$, and phases inside the sine must be in radians.
- **Amplitude is not the full width.** The body travels from $-A$ to $A$, a width $2A$, and covers $4A$ in one period.

The model leaves out three things. Friction makes the amplitude die away ([damped oscillator](damped-oscillator.md)). A spring stretched too far, or a pendulum swung too wide, no longer has a linear force, and the period then depends on the amplitude ([anharmonic oscillations](anharmonic-oscillations.md)). Finally, a real spring has mass, which adds a little inertia and lowers the frequency slightly.

## Connections

This page builds on the [spring force](../newtonian-dynamics/spring-force.md). Adding a periodic push leads to the [driven oscillator](driven-oscillator.md) and [resonance](resonance.md). Several oscillators linked together are [coupled oscillators](coupled-oscillators.md), and a continuous chain of them carries [harmonic waves](../mechanical-waves/harmonic-waves.md). In quantum physics the same system has discrete energies, described with [Hermite polynomials](../../differential-equations/special-functions/hermite-polynomials.md).
