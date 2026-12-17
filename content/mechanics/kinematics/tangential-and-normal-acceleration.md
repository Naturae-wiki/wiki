---
id: mechanics/kinematics/tangential-and-normal-acceleration
title: "Tangential and normal acceleration"
summary: "Splitting acceleration along the path and towards the centre of curvature, with the radius of curvature."
prerequisites: [mechanics/kinematics/curvilinear-motion]
tags: [kinematics, curvature]
references:
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Section \"Nonuniform Circular Motion\": radial component v^2/r and tangential component dv/dt."
aliases: [accelerazione tangenziale e normale, accelerazione centripeta]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
For motion along a curved path it is natural to split the acceleration into a part **along** the velocity, which changes the speed, and a part **perpendicular** to it, which changes the direction.

## Intrinsic description of the motion

Let $s(t)$ be the arc length travelled along the trajectory and $\vers{t}$ the unit vector tangent to the path in the direction of motion. Then the velocity is

$$
\vec v = \dot s\,\vers{t} = v\,\vers{t}
$$

with $v = \dot s$ the speed. Differentiating with the product rule,

$$
\vec a = \dot v\,\vers{t} + v\,\frac{\dd\vers{t}}{\dd t}
$$

## Curvature and the normal unit vector

Because $\vers{t}$ has constant length, its derivative is [perpendicular to it](../../geometry/vector-algebra/vector-functions-of-a-scalar.md). Locally the path looks like an arc of a circle, the **osculating circle**, of radius $\rho$ (the **radius of curvature**). As the particle moves a distance $\dd s$, the tangent turns by an angle $\dd\varphi = \dd s/\rho$ towards the centre of that circle. Calling $\vers{n}$ the unit vector pointing to the centre of curvature,

$$
\frac{\dd\vers{t}}{\dd t} = \frac{\dd\varphi}{\dd t}\,\vers{n} = \frac{v}{\rho}\,\vers{n}
$$

## The decomposition

Substituting,

$$
\vec a = \underbrace{\frac{\dd v}{\dd t}}_{a_t}\,\vers{t} + \underbrace{\frac{v^2}{\rho}}_{a_n}\,\vers{n}, \qquad a = \sqrt{a_t^2 + a_n^2}
$$

- The **tangential acceleration** $a_t = \dd v/\dd t$ changes the speed. It is what a speedometer shows.
- The **normal** (or centripetal) **acceleration** $a_n = v^2/\rho$ is always $\ge 0$ and points to the inside of the curve. It changes only the direction of motion.

![On a curved path the acceleration splits into a tangential part $a_t$, along the velocity, and a normal part $a_n = v^2/\rho$, towards the centre of the osculating circle.](../../../figures/mechanics/kinematics/tangential-normal-acceleration.svg)

## Special cases

| Motion | $a_t$ | $a_n$ |
|---|---|---|
| uniform rectilinear | $0$ | $0$ ($\rho \to \infty$) |
| accelerated rectilinear | $\neq 0$ | $0$ |
| [uniform circular](uniform-circular-motion.md) | $0$ | $v^2/r$ |
| [non-uniform circular](non-uniform-circular-motion.md) | $\neq 0$ | $v^2/r$ |

## Radius of curvature from the motion

Since $|\vec v\times\vec a| = v\,a_n = v^3/\rho$,

$$
\rho = \frac{v^3}{|\vec v\times\vec a|}
$$

**Example.** At the top of a projectile's trajectory, $\vec v$ is horizontal with magnitude $v_0\cos\theta$ and $\vec a = -g\,\uJ$ is purely normal. The radius of curvature there is $\rho = v_0^2\cos^2\theta / g$.
