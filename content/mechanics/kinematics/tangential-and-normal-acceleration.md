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
A driver has two ways to accelerate: press a pedal, which changes how fast the car goes, or turn the wheel, which changes where it is heading. The same distinction applies to any particle on any path. At each instant its acceleration can be split into a part **along** the velocity, which does the work of the pedals, and a part **perpendicular** to it, which does the work of the steering wheel. The split uses no external axes. It is built on the path itself, so its components have a direct meaning wherever the path goes. This page derives the two components, shows how to compute them and the radius of curvature from a known motion, and follows them along the path of a projectile.

## Speed and arc length

Let $s(t)$ be the distance travelled along the trajectory, in metres, measured from some starting point, and let $\vers t$ be the unit vector tangent to the path in the direction of motion. In a time $\dd t$ the particle moves by $\dd s$ along $\vers t$, so its velocity is

$$
\vec v = \frac{\dd s}{\dd t}\,\vers t = v\,\vers t ,
$$

where $v = \dd s/\dd t \ge 0$ is the speed, in $\mathrm{m/s}$. All the information about how fast is in $v$, and all the information about which way is in $\vers t$. Differentiating the product,

$$
\vec a = \frac{\dd v}{\dd t}\,\vers t + v\,\frac{\dd\vers t}{\dd t} .
$$

The first term is already along the path. The second needs the rate at which the tangent turns.

## Curvature and the osculating circle

Because $\vers t$ has constant length, $\vers t\cdot\vers t = 1$, and differentiating gives $2\,\vers t\cdot\dd\vers t/\dd t = 0$: the derivative is [perpendicular](../../geometry/vector-algebra/vector-functions-of-a-scalar.md) to $\vers t$. Its size follows from geometry. If the tangent turns by a small angle $\dd\varphi$, in radians, the tips of the old and new unit vectors are a distance $\dd\varphi$ apart, so $|\dd\vers t| = \dd\varphi$.

How much does it turn per metre of path? Near a given point the curve is best matched by a circle that touches it with the same tangent and the same rate of turning. This is the **osculating circle**; its radius $\rho$, in metres, is the **radius of curvature** and its centre is the **centre of curvature**. On a circle of radius $\rho$ an arc of length $\dd s$ spans the angle $\dd\varphi = \dd s/\rho$, and the tangent turns by that same angle. Calling $\vers n$ the unit vector from the particle towards the centre of curvature,

$$
\frac{\dd\vers t}{\dd t} = \frac{\dd\varphi}{\dd t}\,\vers n = \frac{1}{\rho}\frac{\dd s}{\dd t}\,\vers n = \frac{v}{\rho}\,\vers n .
$$

The quantity $\kappa = 1/\rho$ is the *curvature*. A sharp bend has a small $\rho$ and a large $\kappa$; a straight stretch has $\kappa = 0$.

## The decomposition

Substituting in the expression for $\vec a$,

$$
\vec a = \underbrace{\frac{\dd v}{\dd t}}_{a_t}\,\vers t + \underbrace{\frac{v^2}{\rho}}_{a_n}\,\vers n, \qquad |\vec a| = \sqrt{a_t^2 + a_n^2} .
$$

- The **tangential acceleration** $a_t = \dd v/\dd t$ is the rate of change of the speed. It is the rate at which the reading of a speedometer changes: positive when the particle speeds up, negative when it slows down.
- The **normal acceleration** $a_n = v^2/\rho$, also called centripetal, is never negative. It points to the inside of the bend and changes only the direction of the motion.

The figure shows the two parts with the osculating circle at one point of a curve. There is no third component: even for a path in space, the acceleration lies in the plane of $\vers t$ and $\vers n$.

![On a curved path the acceleration splits into a tangential part $a_t$, along the velocity, and a normal part $a_n = v^2/\rho$, towards the centre of the osculating circle.](../../../figures/mechanics/kinematics/tangential-normal-acceleration.svg)

The familiar motions are the cases where one part or both vanish:

| Motion | $a_t$ | $a_n$ |
|---|---|---|
| uniform, straight | $0$ | $0$ |
| accelerated, straight | $\dd v/\dd t$ | $0$ |
| [uniform circular](uniform-circular-motion.md), radius $r$ | $0$ | $v^2/r$, constant |
| [non-uniform circular](non-uniform-circular-motion.md), radius $r$ | $\dd v/\dd t$ | $v^2/r$, varying |

## Computing the components from v and a

Often $\vec v$ and $\vec a$ are known in Cartesian components and $\rho$ is not. Taking the scalar product of $\vec a$ with $\vec v = v\,\vers t$ keeps only the tangential part, and the [cross product](../../geometry/vector-algebra/cross-product.md) keeps only the normal one, because $\vers t\times\vers t = 0$ and $|\vers t\times\vers n| = 1$:

$$
\vec v\cdot\vec a = v\,a_t, \qquad |\vec v\times\vec a| = v\,a_n = \frac{v^3}{\rho} .
$$

Hence

$$
a_t = \frac{\vec v\cdot\vec a}{v}, \qquad a_n = \frac{|\vec v\times\vec a|}{v}, \qquad \rho = \frac{v^3}{|\vec v\times\vec a|} .
$$

For motion in the $xy$ plane, $|\vec v\times\vec a| = |\dot x\ddot y - \dot y\ddot x|$. The radius $\rho$ is a property of the path alone. If the same path is run twice as fast, $v$ doubles and the normal acceleration becomes four times as large, so numerator and denominator both grow by a factor of eight and $\rho$ does not change.

## Worked example: gravity along a projectile's path

A ball is launched at $20\unit{m/s}$, $60^\circ$ above the horizontal, without air resistance. Its acceleration is the same vector $\vec g$ all along the path, but the path turns under it, so the components change. The horizontal velocity stays $v_x = 20\cos 60^\circ = 10.0\unit{m/s}$ and the vertical one is $v_y = 17.32 - 9.81\,t$, in $\mathrm{m/s}$ with $t$ in seconds.

At $t = 0.5\unit{s}$, $v_y = 12.42\unit{m/s}$ and $v = \sqrt{10.0^2 + 12.42^2} = 15.94\unit{m/s}$. With $\vec a = (0, -g)$,

$$
a_t = \frac{-g\,v_y}{v} = -7.64\unit{m/s^2}, \qquad a_n = \frac{g\,v_x}{v} = 6.15\unit{m/s^2}, \qquad \rho = \frac{v^2}{a_n} = 41.3\unit{m} .
$$

As a check, $\sqrt{7.64^2 + 6.15^2} = 9.81\unit{m/s^2}$. At the top $v_y = 0$: the whole of $g$ is normal, $a_t = 0$, and $\rho = v_x^2/g = 10.2\unit{m}$, the tightest point of the parabola. At launch, where the speed is twice as large, $a_n = g\cos 60^\circ = 4.91\unit{m/s^2}$ and $\rho = 81.5\unit{m}$, eight times as much. On the way down the values repeat in reverse order, with $a_t$ now positive.

![The path of a ball launched at $20\unit{m/s}$ and $60^\circ$. The acceleration $g$ is the same at the three points, but its tangential part (dashed) is against the motion at 1, zero at the top 2 and along the motion at 3, while the normal part always points to the inside of the curve. The dotted arc belongs to the osculating circle at the top, of radius $10.2\unit{m}$.](../../../figures/mechanics/kinematics/projectile-acceleration-split.svg)

## Checks and limits

**Dimensions.** $[v^2/\rho] = [L]^2[T]^{-2}/[L] = [L][T]^{-2}$ and $[v^3]/[va] = [L]^3[T]^{-3}/([L]^2[T]^{-3}) = [L]$, as required.

**Straight-line limit.** When $\vec a$ is parallel to $\vec v$ the cross product vanishes, $\rho \to \infty$ and $a_n \to 0$.

**Where the description fails.** At an instant of rest $\vers t$ is undefined and the formula for $\rho$ gives $0/0$. At a point where $\rho$ is infinite, such as an inflection, $\vers n$ is undefined, but this does no harm because $a_n = 0$ there. The split also needs a known path: when the path is what one is looking for, Cartesian or [polar](kinematics-in-polar-coordinates.md) components are easier to integrate.

## Common mistakes

- **Reading $a_t$ as the magnitude of the acceleration.** $\dd v/\dd t$ is only the tangential part; $|\dd\vec v/\dd t|$ is the whole.
- **Using the distance from the origin for $\rho$.** The radius of curvature is measured from the centre of curvature, which in general moves as the particle moves. On an ellipse it is not the distance from the centre.
- **Identifying normal with radial.** The two coincide on a circle about the origin; on a spiral or an elliptical orbit they do not.
- **Adding a centripetal acceleration to the others.** $a_n$ is a component of the acceleration that the forces already produce, not an extra one.

## Connections

This page completes the split introduced in [curvilinear motion](curvilinear-motion.md). With $\rho$ fixed it gives [uniform](uniform-circular-motion.md) and [non-uniform circular motion](non-uniform-circular-motion.md). Multiplied by the mass, the normal part becomes the force needed to hold a car on a bend, as in [dynamics of circular motion](../newtonian-dynamics/dynamics-of-circular-motion.md). The tangential part of the force is the only one that does [work](../work-and-energy/work.md), which is why a purely normal force cannot change the speed.
