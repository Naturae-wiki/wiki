---
id: mechanics/kinematics/acceleration
title: "Acceleration"
summary: "The rate of change of velocity, as a vector, and its link to the curvature of the velocity-time graph."
prerequisites: [mechanics/kinematics/velocity]
tags: [kinematics, vectors, derivatives]
references:
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Sections \"Acceleration\", \"Positive and Negative Acceleration\" and \"Varying Acceleration\": definition and graphs."
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 3.1 \"Acceleration\": average and instantaneous acceleration, units."
  - title: "Acceleration"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Acceleration"
    license: "CC-BY-SA-4.0"
    note: "Definitions, SI unit m/s^2, tangential and centripetal components, deceleration as the component against the velocity, link to Newton's second law."
aliases: [accelerazione]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Acceleration measures how quickly the [velocity](velocity.md) of a particle changes. Since velocity is a vector, it can change in two ways: its size (the speed) can grow or shrink, and its direction can turn. Both are accelerations. A car pulling away from a traffic light accelerates, a car braking accelerates, and a car going round a bend at a steady speed accelerates too. The picture to keep in mind is a second arrow on the moving particle, telling not where it goes but how its velocity arrow is being pushed. Acceleration matters because it is what forces produce: [Newton's second law](../newtonian-dynamics/newtons-laws.md) fixes the acceleration, not the velocity.

## Average acceleration

Between times $t_1$ and $t_2 = t_1 + \Delta t$ the average acceleration is the change of velocity divided by the elapsed time:

$$
\vec a_\text{avg} = \frac{\Delta\vec v}{\Delta t} = \frac{\vec v(t_2) - \vec v(t_1)}{t_2 - t_1}
$$

Here $\vec v(t_1)$ and $\vec v(t_2)$ are the instantaneous velocities in $\mathrm{m/s}$ and $\Delta t$ is in seconds. The average acceleration points along the change of velocity $\Delta\vec v$, a vector difference found head to tail, which in general is not the direction of motion.

## Instantaneous acceleration

Letting $\Delta t \to 0$ gives the instantaneous acceleration, the first derivative of velocity and the second derivative of position:

$$
\vec a(t) = \lim_{\Delta t\to 0}\frac{\vec v(t+\Delta t)-\vec v(t)}{\Delta t} = \frac{\dd\vec v}{\dd t} = \frac{\dd^2\vec r}{\dd t^2} = \ddot x\,\uI + \ddot y\,\uJ + \ddot z\,\uK
$$

The component form holds because the Cartesian unit vectors are fixed. In polar or other moving bases the unit vectors themselves change and extra terms appear (see [kinematics in polar coordinates](kinematics-in-polar-coordinates.md)). The SI unit is the metre per second squared, $\mathrm{m/s^2}$, and the dimensions are $[\vec a] = [L][T]^{-2}$: a velocity change per unit time. An acceleration of $3\unit{m/s^2}$ means the velocity changes by $3\unit{m/s}$ every second.

## Reading acceleration from graphs

For motion along a line, $a = \dd v/\dd t$ is the slope of the graph of $v(t)$ and the curvature of the graph of $x(t)$:

- $a > 0$: $v(t)$ rises, $x(t)$ is concave up;
- $a < 0$: $v(t)$ falls, $x(t)$ is concave down;
- $a = 0$: $v(t)$ is flat, $x(t)$ is a straight line.

![For one-dimensional motion the acceleration is the slope of the velocity graph. Where $v(t)$ rises the acceleration is positive, where it falls it is negative.](../../../figures/mechanics/kinematics/acceleration-slope.svg)

The figure shows a velocity graph with tangent lines at two points, one rising and one falling: the acceleration is read off as a slope, not as the height of the curve. A point where $v = 0$ can have a large acceleration, and a point of large $v$ can have none.

## Speeding up and slowing down

A negative acceleration does not by itself mean "slowing down". To see what does, differentiate the square of the speed, $v^2 = \vec v\cdot\vec v$, with the product rule for the dot product:

$$
\frac{\dd}{\dd t}\left(\tfrac12 v^2\right) = \tfrac12\left(\frac{\dd\vec v}{\dd t}\cdot\vec v + \vec v\cdot\frac{\dd\vec v}{\dd t}\right) = \vec v\cdot\vec a
$$

The speed grows when $\vec a$ has a component along $\vec v$ ($\vec v\cdot\vec a > 0$) and shrinks when it has a component against $\vec v$ ($\vec v\cdot\vec a < 0$). Only the relative direction of the two arrows matters, not the sign of either along an axis, which depends on how the axis was chosen.

A ball thrown upwards, with the $y$ axis pointing up, has $a_y = -g$ throughout its flight (see [free fall](free-fall.md)): it slows down on the way up ($v_y > 0$) and speeds up on the way down ($v_y < 0$). At the top $v_y = 0$ but the acceleration is still $-g$; if it were zero there, the ball would stay at the top.

## Acceleration without change of speed

If the speed is constant, $\vec v\cdot\vec a = 0$, so the acceleration is perpendicular to the velocity. It only turns the velocity, as in [uniform circular motion](uniform-circular-motion.md), where it points to the centre with magnitude $v^2/r$. In general, $\vec a$ splits into a part along the path, which changes the speed, and a part towards the centre of curvature, which changes the direction; this is described in [tangential and normal acceleration](tangential-and-normal-acceleration.md).

## Worked examples

**A car on a straight road.** A car goes from $0$ to $100\unit{km/h} = 27.8\unit{m/s}$ in $8.0\unit{s}$. Its average acceleration is $27.8/8.0 \approx 3.5\unit{m/s^2}$, about $0.35\,g$ with $g = 9.81\unit{m/s^2}$.

**A bend at constant speed.** A car drives through a quarter circle of radius $r = 50\unit{m}$ at a steady $20\unit{m/s}$. The arc is $\tfrac{\pi}{2}\cdot 50 \approx 78.5\unit{m}$ long, so it takes $\Delta t \approx 3.93\unit{s}$. The velocity turns from east to north: $\Delta\vec v$ goes from the tip of the east arrow to the tip of the north arrow and has magnitude $20\sqrt2 \approx 28.3\unit{m/s}$. The average acceleration is therefore $28.3/3.93 \approx 7.2\unit{m/s^2}$, pointing north-west, towards the inside of the bend, even though the speed never changed. The instantaneous acceleration has magnitude $v^2/r = 400/50 = 8.0\unit{m/s^2}$ throughout. The average is smaller ($2\sqrt2/\pi \approx 0.90$ of it) because the instantaneous arrows point in different directions along the bend and partly cancel when averaged.

**Splitting an acceleration.** A particle has $\vec r(t) = (2\unit{m/s})\,t\,\uI + (1\unit{m/s^2})\,t^2\,\uJ$, the parabola of the [velocity](velocity.md) page. Then $\vec v = (2, 2t)$ in $\mathrm{m/s}$ and $\vec a = (0, 2)\unit{m/s^2}$, constant. At $t = 1\unit{s}$, $\vec v = (2, 2)\unit{m/s}$ with $v = 2\sqrt2\unit{m/s}$. The part of $\vec a$ along the velocity is $\vec v\cdot\vec a/v = 4/2.83 \approx 1.41\unit{m/s^2}$, so the particle is speeding up; the part perpendicular to it is $\sqrt{2^2 - 1.41^2} \approx 1.41\unit{m/s^2}$, so it is also turning. That perpendicular part equals $v^2/\rho$, which gives a radius of curvature $\rho = 8/1.41 \approx 5.7\unit{m}$ at that point.

## From acceleration to motion

Given $\vec a(t)$ and the initial conditions $\vec v(t_0)$, $\vec r(t_0)$, the motion follows by integrating twice:

$$
\vec v(t) = \vec v(t_0) + \int_{t_0}^{t}\vec a(t')\,\dd t', \qquad \vec r(t) = \vec r(t_0) + \int_{t_0}^{t}\vec v(t')\,\dd t'
$$

This is why Newton's second law, which gives the acceleration, determines the motion once the initial position and velocity are known. For constant $\vec a$ the integrals give $\vec v = \vec v_0 + \vec a\,t$ and $\vec r = \vec r_0 + \vec v_0 t + \tfrac12\vec a\,t^2$, the equations of [uniformly accelerated motion](uniformly-accelerated-motion.md).

## Checks

- **Dimensions.** $v^2/r$ has dimensions $[L]^2[T]^{-2}/[L] = [L][T]^{-2}$, as an acceleration must.
- **Limits.** In the bend example, as the arc shrinks to an angle $\theta \to 0$ the average acceleration $2v\sin(\theta/2)/(r\theta/v)$ tends to $v^2/r$, the instantaneous value. Setting $\vec a = \vec 0$ in the integrals gives constant velocity, uniform motion.

## Common mistakes

- **"Negative acceleration means slowing down."** Only if $\vec a$ points against $\vec v$. The sign of $a_x$ depends on the axis.
- **"Zero velocity means zero acceleration."** At the top of a throw $v = 0$ but $a = g$.
- **"Constant speed means no acceleration."** Turning is accelerating; this is why a force is needed to keep a body on a curve.
- **Confusing $\vec a$ with the direction of motion.** The motion follows $\vec v$; $\vec a$ only says how $\vec v$ is changing.

## Where it fits

Acceleration builds on [velocity](velocity.md) and [position](position-and-displacement.md), and is used immediately in [rectilinear motion](rectilinear-motion.md), [projectile motion](projectile-motion.md) and circular motion. Its rate of change, the third derivative of position, is called the *jerk*, but it plays no role in Newton's laws, which are second order. In rotating or accelerating frames the measured acceleration differs from the inertial one, which leads to [fictitious forces](fictitious-forces.md).
