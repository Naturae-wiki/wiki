---
id: mechanics/mechanical-waves/wave-motion
title: "Wave motion"
summary: "Waves as travelling disturbances, f(x - vt), with transverse and longitudinal waves."
prerequisites: [mechanics/oscillations/harmonic-oscillator]
tags: [waves]
references:
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Section \"Wave Motion\": superposition, the medium is not transported."
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 13.1 \"Types of Waves\": transverse and longitudinal waves."
aliases: [moto ondulatorio, onde]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
In a stadium wave, people stand up and sit down in turn. Nobody leaves their seat, yet a hump runs round the whole stadium. That is the picture to keep in mind: a **wave** is a disturbance that travels, while each part of the medium only moves a little about its own place. Sound, ripples, the tremor of an earthquake and the motion of a plucked string all work this way, and all of them deliver energy and momentum without delivering matter. This page describes a travelling shape mathematically, separates the motion of the pattern from the motion of the medium, and asks what sets the speed.

## A shape that travels

Let $y(x, t)$ be the disturbance at position $x$ (in metres) and time $t$ (in seconds). It can be the sideways displacement of a string, in metres, or the excess pressure in a gas, in pascals. At $t = 0$ the disturbance has some shape, $y(x, 0) = f(x)$. Suppose the shape moves to the right at a constant speed $v$ without changing.

After a time $t$ the shape has moved by $vt$. The value now found at $x$ is therefore the one that started at $x - vt$, so

$$
y(x, t) = f(x - vt).
$$

The minus sign often looks wrong at first. To check it, follow the top of the pulse, which sits where the argument of $f$ has a fixed value $x_0$. From $x - vt = x_0$ we get $x = x_0 + vt$: the position grows with time, so the pulse moves towards $+x$. In the same way $g(x + vt)$ describes a shape $g$ moving towards $-x$.

![A pulse $f(x - vt)$ keeps its shape and moves to the right by $v\,\Delta t$ in a time $\Delta t$.](../../../figures/mechanics/mechanical-waves/travelling-pulse.svg)

## The medium stays, the pattern goes

The speed of the pattern and the velocity of the medium are different things. In a transverse wave the point of the medium at a fixed $x$ has velocity $\partial y/\partial t$. With $u = x - vt$, the chain rule gives

$$
\frac{\partial y}{\partial t} = f'(u)\,\frac{\partial u}{\partial t} = -v\,f'(x - vt), \qquad \frac{\partial y}{\partial x} = f'(x - vt),
$$

and therefore

$$
\frac{\partial y}{\partial t} = -v\,\frac{\partial y}{\partial x}.
$$

The velocity of the medium is the wave speed times the slope of the shape, with the sign reversed. On the front of an upward pulse moving right the slope is negative, so the medium is rising. At the top the slope is zero and the medium is momentarily at rest. Behind the top it is falling. When the pulse has gone, the medium is back where it began.

## Transverse and longitudinal waves

Waves are classified by the direction in which the medium moves, compared with the direction in which the wave travels.

- **Transverse**: the medium moves at right angles to the direction of travel. Examples are waves on a string and the S waves of earthquakes.
- **Longitudinal**: the medium moves along the direction of travel. Examples are sound in air and the P waves of earthquakes.

![A row of particles at three equally spaced times while a pulse passes to the right. Left, transverse: the marked particle (square) moves up and returns. Right, longitudinal, with the same displacements along the row: the marked particle moves forward and returns, and the particles crowd together ahead of the centre of the pulse and spread out behind it.](../../../figures/mechanics/mechanical-waves/pulse-particles.svg)

In the longitudinal case of the figure the displacement cannot be seen as a hump. What shows is the spacing: ahead of the pulse centre each particle has moved further than the one in front of it, which gives a *compression*, and behind the centre the opposite holds, which gives a *rarefaction*. In both columns the marked particle ends on its own dashed line while the pulse is gone.

Some waves mix the two motions. As a ripple passes over deep water, each bit of water near the surface follows a nearly circular path, moving forward under the crest and backward under the trough. Fluids at rest do not resist being sheared, so sound inside a liquid or gas is longitudinal, whereas a solid carries both kinds; this is how [seismic waves](../../geophysics/solid-earth/seismic-waves.md) reveal the liquid outer core of the Earth.

## Worked example: a pulse on a rope

A pulse on a long rope is described by

$$
y(x, t) = A\,e^{-(x - vt)^2/b^2}, \qquad A = 2.0\unit{cm}, \quad b = 0.10\unit{m}, \quad v = 8.0\unit{m/s}.
$$

**When does the top reach $x = 4.0\unit{m}$?** When $x - vt = 0$, so $t = 4.0/8.0 = 0.50\unit{s}$.

**What happens at that moment at $x = 4.05\unit{m}$?** Here $x - vt = 0.05\unit{m}$, so $y = 2.0\unit{cm}\times e^{-0.25} = 1.56\unit{cm}$. The velocity of the rope is

$$
\frac{\partial y}{\partial t} = \frac{2v\,(x - vt)}{b^2}\,y = \frac{2\times8.0\times0.05}{0.010}\times0.0156 = 1.25\unit{m/s},
$$

which is positive: the front of the pulse is still lifting this point.

**What is the greatest speed of the rope?** The slope of the Gaussian is steepest at $x - vt = \pm b/\sqrt2 = \pm7.1\unit{cm}$, where its size is $\sqrt{2/e}\,A/b = 0.17$. So the greatest speed is $0.17\times8.0 = 1.4\unit{m/s}$, well below the $8.0\unit{m/s}$ of the pulse. Doubling $A$ would double it and leave $v$ unchanged.

## What sets the wave speed

For a mechanical wave, two properties of the medium compete. A disturbed piece is pulled back by the stiffness of the medium, and its inertia makes it respond slowly. For a string, the stiffness comes from the tension $T$, in newtons, and the inertia from the mass per unit length $\mu$. Their ratio has units

$$
\left[\frac T\mu\right] = \frac{\mathrm{kg\,m/s^2}}{\mathrm{kg/m}} = \mathrm{m^2/s^2},
$$

a speed squared. If the speed depends only on $T$ and $\mu$, it must be a pure number times $\sqrt{T/\mu}$. The derivation in [waves on a string](waves-on-a-string.md) shows that the number is one. For [sound in a fluid](longitudinal-waves-in-solids-and-fluids.md) the same reasoning gives $v = \sqrt{B/\rho}$, where $B$ is the bulk modulus and $\rho$ the density. Water is about $830$ times denser than air, yet sound is over four times faster in it, because water is more than $10^4$ times stiffer.

The way the source moves decides the shape of the wave, not its speed.

## The wave equation

Differentiating once more, $\partial^2y/\partial x^2 = f''(x - vt)$ and $\partial^2y/\partial t^2 = (-v)^2f''(x - vt)$. Hence

$$
\frac{\partial^2 y}{\partial t^2} = v^2\,\frac{\partial^2 y}{\partial x^2}.
$$

For $g(x + vt)$ the factor is $(+v)^2$, so the same equation holds: it does not prefer a direction. This is the one-dimensional [wave equation](../../differential-equations/partial-differential-equations/wave-equation.md). The page linked here proves the converse, due to d'Alembert: every solution on a line is a sum $f(x - vt) + g(x + vt)$.

## Common mistakes and limits

- **Mixing up the two speeds.** $v$ belongs to the pattern, $\partial y/\partial t$ to the medium. In the example the rope, even at its fastest, moves about six times more slowly than the pulse.
- **"A harder flick travels faster."** For small disturbances it only makes a taller pulse.
- **"Every wave needs a medium."** Mechanical waves do. In light, electric and magnetic fields oscillate, and they need no material support.
- **Assuming the shape always survives.** A constant shape requires one speed for all wavelengths and no friction. In a dispersive medium pulses spread, as explained in [phase and group velocity](phase-and-group-velocity.md); on a real rope they also shrink.

## Connections

Each piece of the medium behaves much like a [harmonic oscillator](../oscillations/harmonic-oscillator.md) coupled to its neighbours. The most useful special shape, the sine curve, is the subject of [harmonic waves](harmonic-waves.md). What happens when two waves meet is described in [superposition of waves](superposition-of-waves.md), and the energy they carry in [energy transport by waves](energy-transport-by-waves.md).
