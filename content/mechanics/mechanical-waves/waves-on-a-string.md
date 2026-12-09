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
A stretched string carries transverse waves at a speed fixed by its tension and its mass per unit length. Deriving this from Newton's laws gives the wave equation.

## Setting up

A string with tension $T$ and linear mass density $\mu$ lies along $x$. Let $y(x, t)$ be its small transverse displacement. Assume the slope $\partial y/\partial x$ is small everywhere, so that the tension stays approximately $T$ and the string moves only sideways.

## Newton's law for a small piece

Take the piece between $x$ and $x + \Delta x$, of mass $\mu\Delta x$. The tension pulls along the string at each end. Its vertical component is $T\sin\theta \approx T\tan\theta = T\,\partial y/\partial x$, so the net vertical force is

$$
T\left[\frac{\partial y}{\partial x}(x + \Delta x) - \frac{\partial y}{\partial x}(x)\right] \approx T\,\frac{\partial^2 y}{\partial x^2}\,\Delta x
$$

The vertical acceleration is $\partial^2 y/\partial t^2$. Newton's second law, divided by $\Delta x$:

$$
\mu\,\frac{\partial^2 y}{\partial t^2} = T\,\frac{\partial^2 y}{\partial x^2}
$$

![A small piece of string: the vertical components of the tension at its two ends differ when the string is curved, giving a net restoring force proportional to the curvature.](../../../figures/mechanics/mechanical-waves/string-element.svg)

## Wave speed

This is the [wave equation](../../differential-equations/partial-differential-equations/wave-equation.md) with

$$
v = \sqrt{\frac{T}{\mu}}
$$

Tighter strings carry faster waves; heavier strings slower ones. The speed does not depend on the shape or amplitude of the wave (as long as it is small).

**Check.** $[T/\mu] = \mathrm{N}/(\mathrm{kg/m}) = \mathrm{m^2/s^2}$.

**Example.** A guitar string of steel, $\mu = 3.0\times10^{-3}\unit{kg/m}$, under $T = 70\unit{N}$: $v = \sqrt{70/0.003} \approx 153\unit{m/s}$. With a vibrating length of $0.65\unit{m}$ the fundamental frequency is $v/(2L) \approx 118\unit{Hz}$, close to the low B string ([normal modes of a string](normal-modes-of-a-string.md)).

## Physical picture

The restoring force on each piece is proportional to the **curvature** of the string: a straight piece, however tilted, feels no net force. Where the string is concave up the piece is pulled up, and vice versa. Tension supplies the stiffness, mass the inertia.

## Limits

For large slopes the tension changes along the string and the equation becomes nonlinear. Real strings also have bending stiffness, which makes the speed depend slightly on frequency (dispersion): the overtones of a piano string are slightly sharp, which piano tuners compensate by "stretching" the tuning.
