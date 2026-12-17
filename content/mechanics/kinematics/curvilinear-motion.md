---
id: mechanics/kinematics/curvilinear-motion
title: Curvilinear motion
summary: Motion along a curved path, with acceleration split into a tangential part that changes the speed and a normal part v^2/rho that turns the velocity.
prerequisites: [mechanics/kinematics/acceleration]
tags: [kinematics, acceleration, curvature]
aliases: [moto curvilineo]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

When the path is curved, the velocity changes direction even if its magnitude is constant, so the acceleration $\vec a = \dd\vec v/\dd t$ is nonzero. A natural way to understand it is to split it along the path.

## Tangential and normal components

Let $\vers t$ be the unit vector tangent to the trajectory, in the direction of motion, and $\vers n$ the unit vector perpendicular to it pointing towards the centre of curvature. The [velocity](velocity.md) is $\vec v = v\,\vers t$, where $v$ is the speed. Differentiating with the product rule,

$$
\vec a = \frac{\dd v}{\dd t}\,\vers t + v\,\frac{\dd \vers t}{\dd t}
$$

Since $\vers t$ has fixed length, it can only rotate, and its rate of rotation is $\dd\vers t/\dd t = (v/\rho)\,\vers n$, where $\rho$ is the **radius of curvature** of the path at that point (the radius of the circle that best fits the curve locally). Hence

$$
\vec a = a_t\,\vers t + a_n\,\vers n, \qquad a_t = \frac{\dd v}{\dd t}, \quad a_n = \frac{v^2}{\rho}
$$

The tangential component $a_t$ changes the speed; the normal (centripetal) component $a_n \ge 0$ changes the direction and always points towards the inside of the curve. The magnitude is $|\vec a| = \sqrt{a_t^2 + a_n^2}$.

## Special cases

- **Straight line**: $\rho \to \infty$, so $a_n \to 0$ and only $a_t$ remains; this recovers [rectilinear motion](rectilinear-motion.md).
- **Uniform circular motion**: $\rho = R$ constant and $v$ constant, so $a_t = 0$ and $a = v^2/R = \omega^2 R$, where $\omega = v/R$ is the angular speed. The period is $T = 2\pi R/v$.
- **Non-uniform circular motion**: both components are present, with $a_t = R\,\dd\omega/\dd t$.

Dimensional check: $v^2/\rho$ has dimensions $[L]^2[T]^{-2}/[L] = [L][T]^{-2}$, an acceleration.

**Example.** A car travels on a circular bend of radius $50\unit{m}$ at $v = 20\unit{m/s}$ while speeding up at $a_t = 2\unit{m/s^2}$. The normal acceleration is $a_n = 20^2/50 = 8\unit{m/s^2}$, so $|\vec a| = \sqrt{8^2 + 2^2} = \sqrt{68} \approx 8.25\unit{m/s^2}$. The vector makes an angle $\arctan(a_t/a_n) \approx 14^\circ$ forward of the inward normal.

## Projectile motion

A projectile with constant acceleration $\vec a = -g\,\uJ$ follows a parabola. With launch speed $v_0$ at angle $\theta$ above the horizontal, $x = v_0\cos\theta\,t$ and $y = v_0\sin\theta\,t - \tfrac12 g t^2$. At the top, $v_y = 0$ and $\vec v$ is horizontal, so the whole acceleration $g$ is normal: the radius of curvature there is $\rho = (v_0\cos\theta)^2/g$. For $v_0 = 20\unit{m/s}$ and $\theta = 45^\circ$ this gives $\rho = 200/9.81 \approx 20.4\unit{m}$.
