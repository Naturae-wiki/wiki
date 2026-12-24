---
id: geometry/vector-algebra/vector-functions-of-a-scalar
title: "Derivatives of vector functions"
summary: "Differentiating and integrating vectors that depend on a parameter such as time."
prerequisites: [geometry/vector-algebra/vector-components]
tags: [vectors, derivatives, calculus]
references:
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 3, sections \"Calculus with vectors\", \"Differentiation\" and \"Integration\"."
aliases: [derivata di una funzione vettoriale]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
In mechanics, vectors usually depend on time: position $\vec r(t)$, velocity $\vec v(t)$, force $\vec F(t)$. Calculus extends to such **vector functions** of a scalar variable with almost no change.

## Derivative

The derivative of $\vec A(t)$ is defined as for ordinary functions,

$$
\frac{\dd\vec A}{\dd t} = \lim_{\Delta t\to 0}\frac{\vec A(t + \Delta t) - \vec A(t)}{\Delta t}
$$

and is again a vector. Because the Cartesian unit vectors $\uI$, $\uJ$, $\uK$ are constant, it is computed component by component:

$$
\frac{\dd\vec A}{\dd t} = \frac{\dd A_x}{\dd t}\,\uI + \frac{\dd A_y}{\dd t}\,\uJ + \frac{\dd A_z}{\dd t}\,\uK
$$

This is how [velocity](../../mechanics/kinematics/velocity.md) and [acceleration](../../mechanics/kinematics/acceleration.md) are obtained from position.

The left panel of the figure follows the limit for $\vec A(t) = (2t,\ 3t - t^2)$ at $t = 0.5$. For $\Delta t = 1$ and $\Delta t = 0.5$ the difference quotients are $(2, 1)$ and $(2, 1.5)$; as $\Delta t$ shrinks they approach the derivative $(2,\ 3 - 2t) = (2, 2)$, which is tangent to the curve traced by the tip of $\vec A$. The right panel anticipates the result on vectors of constant length below.

![Left: the curve traced by A(t) = (2t, 3t − t²); at t = 0.5 the difference quotients for Δt = 1 and Δt = 0.5, (2, 1) and (2, 1.5), approach the tangent derivative (2, 2). Right: a vector of constant length 1.5 rotating at unit angular velocity; the chord ΔA and the derivative, of length 1.5, perpendicular to A](../../../figures/geometry/vector-algebra/vector-derivative.svg)

## Product rules

For a scalar function $f(t)$ and vector functions $\vec A(t)$, $\vec B(t)$:

$$
\frac{\dd}{\dd t}(f\vec A) = \dot f\,\vec A + f\,\dot{\vec A}, \qquad \frac{\dd}{\dd t}(\vec A\cdot\vec B) = \dot{\vec A}\cdot\vec B + \vec A\cdot\dot{\vec B}, \qquad \frac{\dd}{\dd t}(\vec A\times\vec B) = \dot{\vec A}\times\vec B + \vec A\times\dot{\vec B}
$$

In the last one the order of the factors must be kept.

## Vectors of constant length

If $|\vec A|$ is constant, then $\vec A\cdot\vec A = A^2$ is constant and its derivative vanishes:

$$
2\,\vec A\cdot\dot{\vec A} = 0
$$

so **the derivative of a vector of constant length is perpendicular to it**. This is why the velocity in [uniform circular motion](../../mechanics/kinematics/uniform-circular-motion.md) is tangent to the circle, and why the acceleration there points to the centre. For a unit vector rotating with angular velocity $\vec\omega$ the derivative is $\dot{\vers{u}} = \vec\omega\times\vers{u}$.

## Integrals

Integration is also done component by component:

$$
\int_{t_1}^{t_2}\vec A(t)\,\dd t = \left(\int_{t_1}^{t_2} A_x\,\dd t\right)\uI + \left(\int_{t_1}^{t_2} A_y\,\dd t\right)\uJ + \left(\int_{t_1}^{t_2} A_z\,\dd t\right)\uK
$$

For example the change in velocity is the time integral of acceleration, $\vec v(t_2) - \vec v(t_1) = \int_{t_1}^{t_2}\vec a\,\dd t$, and the [impulse](../../mechanics/newtonian-dynamics/impulse.md) is the time integral of force.

## Varying unit vectors

In curvilinear coordinates the unit vectors change from point to point, so for a moving particle they depend on time and must be differentiated too. In polar coordinates, $\dot{\vers{r}} = \dot\theta\,\vers{\theta}$ and $\dot{\vers{\theta}} = -\dot\theta\,\vers{r}$. These relations give the radial and transverse components of acceleration in [kinematics in polar coordinates](../../mechanics/kinematics/kinematics-in-polar-coordinates.md).
