---
id: mechanics/oscillations/parametric-resonance
title: "Parametric resonance"
summary: "Growth of oscillations when a parameter is modulated at twice the natural frequency."
prerequisites: [mechanics/oscillations/driven-oscillator]
tags: [oscillations, resonance, nonlinear]
aliases: [risonanza parametrica]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
references:
  - title: "Kapitza's pendulum"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Kapitza%27s_pendulum
    license: CC-BY-SA-4.0
    note: "History: stability of the shaken inverted pendulum, explained by Kapitza in 1951."
---
A child on a swing needs nobody to push. By standing up and squatting at the right moments the child makes the swing go higher, changing not a force but a property of the oscillator itself. **Parametric resonance is the growth of an oscillation when one of its parameters, such as a length or a stiffness, is varied periodically**, and it is strongest when the variation has **twice** the natural frequency. The reason for the factor two is simple: an oscillator passes its turning points twice in each cycle, and each passage is an opportunity to feed in energy.

## Where the energy comes from

Take a mass on a spring whose stiffness $k$ can be changed at will. Changing $k$ while the spring is stretched by $x$ costs work: the stored energy $\tfrac12kx^2$ changes at the rate $\tfrac12\dot kx^2$. While the mass passes through $x = 0$, a change of $k$ costs nothing.

So stiffen the spring each time the mass is far out, and soften it each time it passes the centre. Every stiffening puts energy in, and every softening takes none out. The cycle of $k$ is completed twice per oscillation. With the opposite timing energy is taken out and the motion dies away.

For a swing, standing up raises the centre of mass. At the lowest point this means working against gravity and the centripetal acceleration together, so more energy is put in there than is given back by squatting at the turning points, where the swing is at rest. The effective pumping is therefore: **up at the bottom, down at the extremes**.

## The Mathieu equation

Let the square of the natural angular frequency $\omega_0$ (in $\mathrm{rad/s}$) be modulated with a small relative depth $h$, a pure number, at the angular frequency $\Omega$:

$$
\ddot x + \omega_0^2\left[1 + h\cos(\Omega t)\right]x = 0 .
$$

This is the **Mathieu equation**. It differs from the [driven oscillator](../oscillations/driven-oscillator.md) in a basic way: there is no force on the right-hand side. If $x$ and $\dot x$ are exactly zero they remain so. The rest state is still a solution, but it may be unstable, so that the slightest disturbance grows.

## Growth near twice the natural frequency

Put $\Omega = 2\omega_0 + \epsilon$ with $|\epsilon|\ll\omega_0$, and let $\nu = \Omega/2 = \omega_0 + \epsilon/2$. Try an oscillation at half the modulation frequency with slowly changing amplitudes,

$$
x = a(t)\cos\nu t + b(t)\sin\nu t .
$$

**Acceleration.** Neglecting $\ddot a$ and $\ddot b$, $\ddot x = -\nu^2x - 2\nu\dot a\sin\nu t + 2\nu\dot b\cos\nu t$.

**Modulation term.** The product formulas give

$$
\cos2\nu t\cos\nu t = \tfrac12(\cos\nu t + \cos3\nu t), \qquad \cos2\nu t\sin\nu t = \tfrac12(\sin3\nu t - \sin\nu t) .
$$

The terms at $3\nu$ are far from resonance and may be dropped. What remains is $\tfrac12h\omega_0^2(a\cos\nu t - b\sin\nu t)$, a self-made push at the frequency of the oscillation.

**Collecting terms.** To first order $\omega_0^2 - \nu^2\approx-\omega_0\epsilon$ and $2\nu\approx2\omega_0$. The coefficients of $\sin\nu t$ and $\cos\nu t$ must vanish separately:

$$
\dot a = -\left(\frac\epsilon2 + \frac{h\omega_0}{4}\right)b, \qquad \dot b = \left(\frac\epsilon2 - \frac{h\omega_0}{4}\right)a .
$$

Solutions proportional to $e^{st}$ require

$$
s^2 = \left(\frac{h\omega_0}{4}\right)^2 - \left(\frac\epsilon2\right)^2 .
$$

If $s^2 > 0$ there is a growing solution, so the instability band is $|\epsilon| < \tfrac12h\omega_0$. At its centre the amplitude grows as $e^{h\omega_0t/4}$. Outside the band $s$ is imaginary and the amplitude only wavers.

![Instability region of the Mathieu equation near $\Omega = 2\omega_0$, to first order in $h$: inside the tongue small oscillations grow exponentially, outside they stay bounded.](../../../figures/mechanics/oscillations/mathieu-tongue.svg)

Weaker resonances exist near $\Omega = 2\omega_0/n$ for $n = 2, 3, \dots$. The width of the $n$-th band is proportional to $h^n$, so for small $h$ only the first few matter.

## Damping sets a threshold

Add a drag term $\gamma\dot x$, with $\gamma$ in $\mathrm{s^{-1}}$. For weak damping it multiplies every free motion by $e^{-\gamma t/2}$. Growth now requires $s > \gamma/2$, that is

$$
h > \frac{2}{\omega_0}\sqrt{\epsilon^2 + \gamma^2} , \qquad\text{and at the centre}\qquad h > \frac{2\gamma}{\omega_0} = \frac2Q ,
$$

where $Q = \omega_0/\gamma$ is the [quality factor](../oscillations/quality-factor.md). Here lies a second difference from ordinary resonance. A force of any strength produces some response, while a parametric drive below threshold starts no oscillation, and any initial one dies away.

![Left: a stiffness modulated by 20 per cent at twice the natural frequency, the growing oscillation it causes with its predicted envelope (dashed), and the bounded motion when the modulation is at 1.8 times the natural frequency. No damping. Right: modulation depth needed for growth, without damping (dashed) and with a quality factor of 10 (solid). The circle and the square mark the two motions on the left.](../../../figures/mechanics/oscillations/parametric-growth.svg)

The circle in the figure lies exactly on the threshold for $Q = 10$: with that damping the growing motion on the left would just hold its amplitude.

## Worked example: shaking a pendulum's pivot

A pendulum of length $L = 1.00\unit{m}$ hangs from a pivot moved vertically as $d\cos\Omega t$, with $d = 2.0\unit{cm}$. In the frame of the pivot gravity is effectively $g - d\Omega^2\cos\Omega t$, so the small-angle equation is of Mathieu type with $\omega_0^2 = g/L$ and depth $h = d\Omega^2/g$ (the sign only shifts the origin of time).

- **Frequencies.** $\omega_0 = \sqrt{9.81}\unit{s^{-1}} = 3.13\unit{rad/s}$, or $0.498\unit{Hz}$. The pivot must be shaken at $0.997\unit{Hz}$.
- **Depth.** At $\Omega = 2\omega_0$, $h = 4d/L = 0.080$.
- **Growth.** $s = h\omega_0/4 = 0.0626\unit{s^{-1}}$, so without damping the swing grows by a factor $e$ in $16\unit{s}$ and tenfold in $37\unit{s}$.
- **Threshold.** Growth needs $Q > 2/h = 25$. With $Q = 100$ the net rate is $0.0626 - \omega_0/(2Q) = 0.0470\unit{s^{-1}}$, and tenfold growth takes $49\unit{s}$.
- **Tuning.** The undamped band has half-width $h\omega_0/2 = 0.125\unit{rad/s}$, or $0.020\unit{Hz}$: the frequency must be right to within two per cent.

**Energy check.** At resonance the growing solution is $x = A\cos(\omega_0t + \pi/4)$, and $\dot k/m = -2h\omega_0^3\sin2\omega_0t$. The average of $\tfrac12(\dot k/m)x^2$ over a cycle is $\tfrac14h\omega_0^3A^2$. Divided by the energy per unit mass, $\tfrac12\omega_0^2A^2$, this is $\tfrac12h\omega_0 = 2s$, just right for an energy proportional to $e^{2st}$.

**Test.** Integrating the Mathieu equation with $h = 0.2$ gives $s = 0.0499\,\omega_0$ at the centre of the band; the formula says $0.0500\,\omega_0$.

## Where it appears

- **Faraday waves.** Liquid in a tray shaken vertically at frequency $\Omega$ develops standing surface waves at $\Omega/2$.
- **Botafumeiro.** The great censer of the cathedral of Santiago de Compostela is swung by a team pulling on its rope twice per cycle.
- **Ships and cables.** A ship can roll dangerously when waves change its stability at twice its rolling frequency, and bridge cables can vibrate when their tension is modulated.
- **Amplifiers.** Below threshold a parametric drive amplifies a weak signal, adding very little noise.

## Common mistakes and connections

- **Driving at $\omega_0$.** This hits only the weak second band. The main one is at $2\omega_0$, and the response is at half the modulation frequency.
- **Expecting unlimited growth.** The exponential law holds for small amplitudes. As the amplitude rises the natural frequency shifts, as for the [Duffing oscillator](../nonlinear-dynamics-and-chaos/duffing-oscillator.md), and the motion slides out of the band.
- **Thinking that modulation only destabilises.** Rapid vertical shaking of the pivot can hold a pendulum upright, as Kapitza explained in 1951.
- **Confusing it with slow changes.** If a parameter varies slowly over many periods there is no resonance, and the action is very nearly conserved: see [adiabatic invariants](../hamiltonian-mechanics/adiabatic-invariants.md).

The page builds on the [driven oscillator](driven-oscillator.md) and on the idea of [resonance](resonance.md).
