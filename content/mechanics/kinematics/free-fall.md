---
id: mechanics/kinematics/free-fall
title: "Free fall"
summary: "Vertical motion near the Earth's surface under gravity alone, with constant acceleration g."
prerequisites: [mechanics/kinematics/uniformly-accelerated-motion]
tags: [kinematics, gravity]
references:
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Sections \"The Motion of Falling Objects\", \"How the speed of a falling object increases with time\" and \"The acceleration of gravity is different in different locations\"."
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 3.2: falling objects and g."
aliases: [caduta libera, caduta dei gravi]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Near the Earth's surface, and when air resistance can be neglected, every body falls with the same constant acceleration $g \approx 9.81\unit{m/s^2}$, directed vertically downward. This is **free fall**.

## Galileo's result

Galileo showed with balls rolling on inclined planes that the speed of a falling body grows in proportion to the time, and that the acceleration does not depend on its mass. Heavy and light bodies dropped together reach the ground together, once air resistance is negligible. The reason, in Newton's mechanics, is that the gravitational force is proportional to the mass, $W = mg$, so $a = W/m = g$: the [inertial and gravitational masses](../newtonian-dynamics/inertial-and-gravitational-mass.md) are proportional.

## Equations of motion

Take the $y$ axis pointing **up**, so $a_y = -g$. From [uniformly accelerated motion](uniformly-accelerated-motion.md), with initial height $y_0$ and initial vertical velocity $v_0$:

$$
v_y(t) = v_0 - g t, \qquad y(t) = y_0 + v_0 t - \tfrac12 g t^2, \qquad v_y^2 = v_0^2 - 2g\,(y - y_0)
$$

## Dropped body

With $v_0 = 0$, a body dropped from height $h$ reaches the ground after

$$
t = \sqrt{\frac{2h}{g}}, \qquad \text{with speed } v = \sqrt{2gh}
$$

**Example.** From $h = 20\unit{m}$: $t = \sqrt{40/9.81} \approx 2.0\unit{s}$, $v \approx 19.8\unit{m/s}$.

## Vertical throw

A body thrown upward with speed $v_0$ rises until $v_y = 0$:

$$
t_\text{top} = \frac{v_0}{g}, \qquad h_\text{max} = \frac{v_0^2}{2g}
$$

It returns to the launch height after $2t_\text{top}$, with the same speed $v_0$ pointing down. The motion is symmetric in time about the top.

![Vertical throw with $v_0 = 15\unit{m/s}$: the height is a parabola in time and the vertical velocity decreases linearly, passing through zero at the top.](../../../figures/mechanics/kinematics/vertical-throw.svg)

## Value of g

$g$ is not exactly constant. It decreases with altitude (by about $0.3\,\%$ at $10\unit{km}$), varies with latitude from about $9.78\unit{m/s^2}$ at the equator to $9.83\unit{m/s^2}$ at the poles because of the Earth's rotation and flattening, and is different on other bodies: about $1.6\unit{m/s^2}$ on the Moon. The latitude dependence is partly the [centrifugal](centrifugal-force.md) effect of the Earth's rotation. The standard value used for units is $g_n = 9.80665\unit{m/s^2}$.

## Limits of the model

Air resistance grows with speed, so a real falling body approaches a [terminal velocity](../newtonian-dynamics/terminal-velocity.md) instead of accelerating forever. Free fall is a good approximation for dense, compact bodies at low speeds and short distances.
