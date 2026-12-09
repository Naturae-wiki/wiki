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
aliases: [accelerazione]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Acceleration measures how quickly the [velocity](velocity.md) of a particle changes. Since velocity is a vector, a change of direction at constant speed is also an acceleration.

## Average acceleration

Between times $t_1$ and $t_2 = t_1 + \Delta t$ the average acceleration is

$$
\vec a_\text{avg} = \frac{\Delta\vec v}{\Delta t} = \frac{\vec v(t_2) - \vec v(t_1)}{t_2 - t_1}
$$

It points along the change of velocity $\Delta\vec v$, which in general is not the direction of motion.

## Instantaneous acceleration

Letting $\Delta t \to 0$ gives the instantaneous acceleration, the first derivative of velocity and the second derivative of position:

$$
\vec a(t) = \frac{\dd\vec v}{\dd t} = \frac{\dd^2\vec r}{\dd t^2} = \ddot x\,\uI + \ddot y\,\uJ + \ddot z\,\uK
$$

Its SI unit is the metre per second squared: $[\vec a] = [L][T]^{-2}$.

## Reading acceleration from graphs

For motion along a line, $a = \dd v/\dd t$ is the slope of the graph of $v(t)$ and the curvature of the graph of $x(t)$:

- $a > 0$: $v(t)$ rises, $x(t)$ is concave up;
- $a < 0$: $v(t)$ falls, $x(t)$ is concave down;
- $a = 0$: $v(t)$ is flat, $x(t)$ is a straight line.

![For one-dimensional motion the acceleration is the slope of the velocity graph. Where $v(t)$ rises the acceleration is positive, where it falls it is negative.](../../../figures/mechanics/kinematics/acceleration-slope.svg)

## Sign of acceleration and slowing down

A negative acceleration does not mean "slowing down". The speed increases when $\vec a$ has a component along $\vec v$ and decreases when it has a component against $\vec v$:

$$
\frac{\dd}{\dd t}\left(\tfrac12 v^2\right) = \vec v\cdot\vec a
$$

A ball thrown upwards, with the $y$ axis pointing up, has $a_y = -g$ throughout: it slows down on the way up ($v_y > 0$) and speeds up on the way down ($v_y < 0$). At the top $v_y = 0$ but the acceleration is still $-g$.

## Acceleration without change of speed

If the speed is constant, $\vec v\cdot\vec a = 0$, so the acceleration is perpendicular to the velocity. It only turns the velocity, as in [uniform circular motion](uniform-circular-motion.md). The general split of $\vec a$ into a part along the path and a part towards the centre of curvature is described in [tangential and normal acceleration](tangential-and-normal-acceleration.md).

**Example.** A car goes from $0$ to $100\unit{km/h} = 27.8\unit{m/s}$ in $8.0\unit{s}$ along a straight road. Its average acceleration is $27.8/8.0 \approx 3.5\unit{m/s^2}$, about $0.35\,g$ with $g = 9.81\unit{m/s^2}$.

## From acceleration to motion

Given $\vec a(t)$ and the initial conditions $\vec v(t_0)$, $\vec r(t_0)$, the motion follows by integrating twice:

$$
\vec v(t) = \vec v(t_0) + \int_{t_0}^{t}\vec a(t')\,\dd t', \qquad \vec r(t) = \vec r(t_0) + \int_{t_0}^{t}\vec v(t')\,\dd t'
$$

This is why Newton's second law, which gives the acceleration, determines the motion once the initial position and velocity are known.
