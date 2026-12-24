---
id: mechanics/mechanical-waves/waves-on-a-string
title: "Waves on a string"
summary: "Derivation of the wave equation for a stretched string and the speed sqrt(T/mu)."
prerequisites: [mechanics/mechanical-waves/harmonic-waves, mechanics/newtonian-dynamics/tension, differential-equations/partial-differential-equations/wave-equation]
tags: [waves, strings, wave-equation]
references:
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Section \"Waves on a String\" (including \"Rigorous derivation using calculus\")."
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 6, section \"Waves on a string\"."
aliases: [onde su una corda, corda vibrante]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Pluck a stretched string and the disturbance races along it. Nothing pushes it forward: each piece of string is simply pulled by its two neighbours. Where the string is straight, the two pulls balance. Where it is bent, they do not quite line up, and the piece is pulled towards the inside of the bend. This is enough to make waves, and because the forces are so simple, the stretched string is the standard case in which the wave equation is derived from Newton's laws. The result is that waves travel at $\sqrt{T/\mu}$, fixed by the tension and by the mass per unit length.

## The model

At rest the string lies along the $x$-axis. Let

- $T$ be the [tension](../newtonian-dynamics/tension.md), in newtons (not a period, on this page);
- $\mu$ be the **linear mass density**, the mass per unit length, in $\mathrm{kg/m}$;
- $y(x, t)$ be the transverse displacement, in metres.

The assumptions are these. The string is perfectly flexible, so it pulls only along its own direction and does not resist bending. It is uniform. Each point moves only sideways. The slope is small, $|\partial y/\partial x| \ll 1$. Gravity and air resistance are neglected.

## Newton's law for a small piece

Consider the piece between $x$ and $x + \Delta x$. Its neighbours pull on it along the tangents, at angles $\theta_1$ and $\theta_2$ to the horizontal, with forces of magnitude $T_1$ and $T_2$.

![Forces on a short piece of a curved string, with the slopes exaggerated. The horizontal parts of the two pulls (dashed) are equal and opposite. The string is steeper at $x + \Delta x$ than at $x$, so the upward pull at the right end is larger than the downward pull at the left end, and the net force is upwards.](../../../figures/mechanics/mechanical-waves/string-element-forces.svg)

**Horizontal direction.** The piece has no horizontal acceleration, so the horizontal parts balance:

$$
T_1\cos\theta_1 = T_2\cos\theta_2 = T .
$$

This common value is the tension of the straight string, up to corrections of second order in the slope.

**Vertical direction.** The slope of the string is $\partial y/\partial x = \tan\theta$. The vertical pull at the right end is $T_2\sin\theta_2 = (T_2\cos\theta_2)\tan\theta_2 = T\,\partial y/\partial x$, evaluated at $x + \Delta x$. At the left end it is the same expression at $x$, directed downwards. The net force is therefore

$$
F_y = T\left[\left.\frac{\partial y}{\partial x}\right|_{x + \Delta x} - \left.\frac{\partial y}{\partial x}\right|_{x}\right].
$$

**Newton's second law.** The piece has mass $\mu\,\Delta x$ and acceleration $\partial^2y/\partial t^2$, so, after dividing by $\Delta x$,

$$
\mu\,\frac{\partial^2 y}{\partial t^2} = T\;\frac{\left.\partial y/\partial x\right|_{x + \Delta x} - \left.\partial y/\partial x\right|_{x}}{\Delta x}.
$$

As $\Delta x \to 0$ the fraction becomes the derivative of $\partial y/\partial x$ with respect to $x$:

$$
\mu\,\frac{\partial^2 y}{\partial t^2} = T\,\frac{\partial^2 y}{\partial x^2}.
$$

## The wave speed

Dividing by $\mu$ gives the [wave equation](../../differential-equations/partial-differential-equations/wave-equation.md), $\partial^2y/\partial t^2 = v^2\,\partial^2y/\partial x^2$, with

$$
v = \sqrt{\frac T\mu}.
$$

A tighter string carries faster waves and a heavier one slower waves. The shape, size and frequency of the disturbance do not appear.

**Check of units.** $[T/\mu] = (\mathrm{kg\,m/s^2})/(\mathrm{kg/m}) = \mathrm{m^2/s^2}$.

**Check by a second route.** Run alongside a pulse at its own speed $v$. In this frame the pulse stands still and the string streams through it at speed $v$. Near the top the string follows an arc of radius $R$. A short length $\Delta s$ turns through an angle $\Delta s/R$, so the tensions at its ends add up to an inward force $T\,\Delta s/R$. This must supply the centripetal force:

$$
\frac{T\,\Delta s}{R} = \frac{(\mu\,\Delta s)\,v^2}{R} .
$$

The radius and the length cancel, leaving $v^2 = T/\mu$. Because $R$ cancels, every part of the pulse agrees on the speed, which is why its shape is preserved.

## What the equation says

The force on each piece is proportional to the **curvature** of the string, not to its displacement or its slope. A straight piece feels no net force, even if it is tilted and far from the axis. Where the string bends like a hilltop the net force is downward, and where it bends like a valley it is upward.

![A piece of string near a hilltop: the pulls of its two neighbours do not line up, and their sum points down, towards the inside of the bend.](../../../figures/mechanics/mechanical-waves/string-element.svg)

## Worked example: the thinnest guitar string

The highest string of an electric guitar can be a plain steel wire $0.254\unit{mm}$ in diameter with a vibrating length $L = 0.648\unit{m}$. It is tuned to $f_1 = 329.6\unit{Hz}$.

**Mass per unit length.** With steel of density $7850\unit{kg/m^3}$, $\mu = 7850\times\pi\times(0.127\times10^{-3})^2 = 3.98\times10^{-4}\unit{kg/m}$.

**Wave speed.** The lowest note of a string has a wavelength $2L$ ([normal modes of a string](normal-modes-of-a-string.md)), so $v = 2Lf_1 = 2\times0.648\times329.6 = 427\unit{m/s}$. This is faster than sound in air.

**Tension.** $T = \mu v^2 = 3.98\times10^{-4}\times427^2 = 73\unit{N}$, about the weight of $7.4\unit{kg}$.

**Is the string light enough to ignore gravity?** Its weight is $\mu Lg = 2.5\unit{mN}$, some $30\,000$ times less than the tension. Yes.

**Is the slope small?** If the middle swings by $2\unit{mm}$ in the shape $\sin(\pi x/L)$, the largest slope is $\pi\times0.002/0.648 = 0.0097$. The string then stretches by a fraction equal to the average of $\frac12(\partial y/\partial x)^2$, which is $\frac14\times0.0097^2 = 2.4\times10^{-5}$. With a Young's modulus of $2.0\times10^{11}\unit{Pa}$, this raises the tension by about $0.24\unit{N}$, or $0.3\,\%$. The constant-tension model is good, though not perfect.

## Limits of the model

- **Tension that varies along the string.** In a rope hanging from a ceiling, the tension at a height $z$ above the free end supports the rope below it: $T = \mu gz$. A short pulse moves at the local speed $\sqrt{T/\mu} = \sqrt{gz}$, whatever the mass of the rope. For a rope $10\unit{m}$ long this is $9.9\unit{m/s}$ at the top and falls to zero at the bottom.
- **Large slopes.** Then the stretching matters, the tension changes with the motion, and the equation becomes nonlinear. The effect on the guitar string is a slightly higher pitch just after a strong pluck.
- **Stiffness.** Real wires resist bending, and short wavelengths travel a little faster. The overtones of a piano are for this reason slightly sharp, and tuners stretch the octaves to match.
- **Damping.** Air and internal friction make the amplitude decay.

## Common mistakes

- **Using the total mass** in place of the mass per unit length $\mu = m/L$.
- **Expecting a harder pluck to send a faster wave.** The amplitude does not enter $v$, as long as slopes stay small.
- **Doubling the tension to double the speed.** The speed grows as $\sqrt T$: doubling it takes four times the tension.
- **Confusing $v$ with the velocity of the string**, $\partial y/\partial t$, which depends on the shape and size of the wave.

## Connections

This page applies [Newton's laws](../newtonian-dynamics/newtons-laws.md) to the travelling shapes of [wave motion](wave-motion.md) and [harmonic waves](harmonic-waves.md). The same method gives the speed of [longitudinal waves](longitudinal-waves-in-solids-and-fluids.md) in rods and fluids. The combination $\sqrt{\mu T}$, the impedance of the string, governs [energy transport](energy-transport-by-waves.md) and [reflection at a junction](reflection-and-transmission-of-waves.md).
