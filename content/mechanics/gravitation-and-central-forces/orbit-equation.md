---
id: mechanics/gravitation-and-central-forces/orbit-equation
title: "Orbit equation"
summary: "The Binet equation for the shape of an orbit under a central force."
prerequisites: [mechanics/gravitation-and-central-forces/effective-potential, mechanics/kinematics/kinematics-in-polar-coordinates]
tags: [dynamics, central-forces, orbits]
aliases: ["equazione dell'orbita", equazione di Binet]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
The **orbit equation** (or Binet equation) gives the shape $r(\theta)$ of the path of a body under a [central force](central-forces.md), eliminating time.

## Derivation

Use $u = 1/r$ and the conservation of angular momentum $L = mr^2\dot\theta$, so $\dot\theta = Lu^2/m$. Then

$$
\dot r = \frac{\dd r}{\dd\theta}\dot\theta = -\frac{1}{u^2}\frac{\dd u}{\dd\theta}\cdot\frac{Lu^2}{m} = -\frac{L}{m}\frac{\dd u}{\dd\theta}, \qquad \ddot r = -\frac{L^2u^2}{m^2}\frac{\dd^2u}{\dd\theta^2}
$$

Substituting in the radial equation of motion from [kinematics in polar coordinates](../kinematics/kinematics-in-polar-coordinates.md), $m(\ddot r - r\dot\theta^2) = f(r)$:

$$
\frac{\dd^2u}{\dd\theta^2} + u = -\frac{m}{L^2u^2}\,f\!\left(\frac1u\right)
$$

## Inverse-square force

For gravity, $f = -GMm/r^2 = -GMm\,u^2$ (with $m$ now the orbiting mass, or the [reduced mass](reduced-mass.md) for two bodies). The equation becomes linear:

$$
\frac{\dd^2u}{\dd\theta^2} + u = \frac{GMm^2}{L^2}
$$

Its general solution is the constant particular solution plus a harmonic term:

$$
u(\theta) = \frac{GMm^2}{L^2}\left(1 + e\cos(\theta - \theta_0)\right)
$$

or, with $p = L^2/(GMm^2)$,

$$
r(\theta) = \frac{p}{1 + e\cos(\theta - \theta_0)}
$$

This is the polar equation of a **conic section** with a focus at the origin, eccentricity $e$ and semi-latus rectum $p$. The classification into ellipses, parabolas and hyperbolas is in [orbits](orbits.md), and the link between $e$ and the energy in [orbital energy](orbital-energy.md).

## Inverse problem

Given an orbit, the equation gives the force law. **Example.** A circular orbit through the centre of force, $r = 2a\cos\theta$, gives $u = 1/(2a\cos\theta)$ and, after differentiating, a force proportional to $1/r^5$.

## Inverse-cube force

For $f = -k/r^3 = -ku^3$ the equation becomes $u'' + (1 - mk/L^2)u = 0$. Depending on the sign of $1 - mk/L^2$ the solutions are trigonometric, linear or hyperbolic in $\theta$: the body can spiral into the centre. Such "Cotes spirals" illustrate that most force laws do not give closed orbits.
