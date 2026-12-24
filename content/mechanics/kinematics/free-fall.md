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
Let go of a stone and it drops, faster and faster, by the same rule whatever the stone is made of. **Free fall** is the motion of a body on which gravity is the only force that matters. Near the Earth's surface it is the simplest accelerated motion found in nature: the downward velocity grows by the same amount, about $9.8\unit{m/s}$, in every second. The name covers more than dropping. A ball thrown straight up is in free fall from the moment it leaves the hand, on the way up, at the top and on the way down, because its acceleration is the same throughout. This page treats the vertical case; adding a horizontal velocity gives [projectile motion](projectile-motion.md).

## One acceleration for every body

**Statement.** Near the Earth's surface, and where air resistance is negligible, every body falls with the same constant acceleration, directed vertically downward, of magnitude

$$
g \approx 9.81\unit{m/s^2}.
$$

The symbol $g$ stands for a positive number, the magnitude of the acceleration. The direction is supplied by the sign that goes with the chosen axis.

Galileo studied the law with balls rolling down inclined planes, which slow the motion enough to time it. He found that the distance covered from rest grows as the square of the time, and argued that the mass of a falling body does not matter. In Newton's mechanics the reason is a cancellation. The gravitational force on a body of mass $m$ is its weight $W = mg$, and the second law gives $a = W/m = g$. A body with twice the mass is pulled twice as hard but is also twice as hard to accelerate. The mass that measures the pull and the mass that measures the inertia are therefore proportional, a fact discussed in [inertial and gravitational mass](../newtonian-dynamics/inertial-and-gravitational-mass.md).

## Equations of motion

Take the $y$ axis pointing **up**, so that the acceleration is $a_y = -g$. Let $y_0$ be the height, in metres, and $v_0$ the vertical velocity, in metres per second, at $t = 0$; $v_0$ is positive for a throw upwards and negative for a throw downwards. Integrating $\dd v_y/\dd t = -g$ from $0$ to $t$ gives the velocity, and integrating $\dd y/\dd t = v_y$ gives the height:

$$
v_y(t) = v_0 - g t, \qquad y(t) = y_0 + \int_0^t (v_0 - g t')\,\dd t' = y_0 + v_0 t - \tfrac12 g t^2 .
$$

These are the equations of [uniformly accelerated motion](uniformly-accelerated-motion.md) with $a = -g$. To eliminate the time, square the first one:

$$
v_y^2 = v_0^2 - 2 g v_0 t + g^2 t^2 = v_0^2 - 2g\left(v_0 t - \tfrac12 g t^2\right) = v_0^2 - 2g\,(y - y_0).
$$

The last form shows that the speed at a given height depends only on the height, not on whether the body is rising or falling.

## A dropped body and the odd-number rule

For a body released from rest at height $h$ above the ground, $v_0 = 0$ and $y_0 = h$. Setting $y = 0$ gives the time of fall, and the time-free equation gives the speed on arrival:

$$
t = \sqrt{\frac{2h}{g}}, \qquad v = \sqrt{2gh}.
$$

From $h = 20\unit{m}$ the fall takes $\sqrt{40/9.81} = 2.02\unit{s}$ and ends at $19.8\unit{m/s}$. From four times the height it takes only twice as long.

There is a neat way to see the square law. Divide the fall into equal time steps $\tau$. The distance covered in step number $n$ is

$$
\tfrac12 g (n\tau)^2 - \tfrac12 g \big((n-1)\tau\big)^2 = \tfrac12 g\tau^2\,(2n - 1),
$$

so successive distances are in the ratio $1 : 3 : 5 : 7$, Galileo's *odd-number rule*. The figure shows it twice. On the left are the positions every half second; on the right the same distances appear as areas under the graph of the speed, cut into identical triangles.

![A body dropped from rest. Left: positions every $0.5\unit{s}$; the distances fallen in successive steps are 1, 3, 5 and 7 times the first one, $1.2\unit{m}$. Right: the speed grows in proportion to the time, and the area under the graph in each step, which is the distance fallen, contains 1, 3, 5 and 7 equal triangles.](../../../figures/mechanics/kinematics/free-fall-odd-numbers.svg)

## Throwing straight up

A body thrown upwards with speed $v_0$ rises until $v_y = 0$. From the velocity equation and the time-free equation, the time to the top and the height gained are

$$
t_\text{top} = \frac{v_0}{g}, \qquad h_\text{max} = \frac{v_0^2}{2g}.
$$

Measured from the instant of the top, the height is $y = y_\text{top} - \tfrac12 g (t - t_\text{top})^2$, which has the same value the same time before and after. The fall is therefore the rise played backwards: the body returns to the launch height after $2t_\text{top}$, moving down with the speed $v_0$ it started with. The next figure shows the parabola of the height above the straight line of the velocity.

![Vertical throw with $v_0 = 15\unit{m/s}$: the height is a parabola in time and the vertical velocity decreases linearly, passing through zero at the top.](../../../figures/mechanics/kinematics/vertical-throw.svg)

## Worked example: a stone from a cliff

A stone is thrown straight up at $12\unit{m/s}$ from the edge of a cliff $30\unit{m}$ above the sea, and misses the edge on its way down. Put the origin at sea level, so $y_0 = 30\unit{m}$ and $v_0 = 12\unit{m/s}$.

- **Highest point.** $t_\text{top} = 12/9.81 = 1.22\unit{s}$ and $h_\text{max} = 144/19.62 = 7.34\unit{m}$ above the cliff, that is $37.3\unit{m}$ above the sea.
- **Time to reach the sea.** Setting $y = 0$ gives $\tfrac12 g t^2 - v_0 t - y_0 = 0$, whose roots are

$$
t = \frac{v_0 \pm \sqrt{v_0^2 + 2 g y_0}}{g} = \frac{12 \pm 27.07}{9.81}\unit{s} = 3.98\unit{s} \ \text{ or } \ -1.54\unit{s}.
$$

- **Speed on arrival.** $\sqrt{v_0^2 + 2 g y_0} = 27.1\unit{m/s}$, downwards.

The negative root is not nonsense. It is the time at which a stone launched from the sea at $27.1\unit{m/s}$ would have had to start in order to pass the cliff edge at $t = 0$ with $12\unit{m/s}$. We discard it because our stone was in a hand before $t = 0$. There is no need to split the motion into a rise and a fall: one equation covers both.

## Checks and limits of the model

**Dimensions.** $[h/g] = [L]/([L][T]^{-2}) = [T]^2$, so its square root is a time; $[gh] = [L]^2[T]^{-2}$, so its square root is a speed.

**Limit.** With $g \to 0$ the equations reduce to $y = y_0 + v_0 t$, uniform motion, and the time of fall grows without bound.

**The value of $g$ varies.** It falls with altitude, by about $0.3\,\%$ at $10\unit{km}$. At sea level it goes from about $9.78\unit{m/s^2}$ at the equator to $9.83\unit{m/s^2}$ at the poles, because of the [centrifugal](centrifugal-force.md) effect of the Earth's rotation and the flattening that the rotation causes. On the Moon it is about $1.6\unit{m/s^2}$. The standard value $g_n = 9.80665\unit{m/s^2}$ is a convention.

**Air resistance.** [Drag](../newtonian-dynamics/drag-forces.md) grows with speed until it balances the weight, at the [terminal velocity](../newtonian-dynamics/terminal-velocity.md) $v_t$. When it is proportional to $v^2$, its ratio to the weight is $(v/v_t)^2$. For a compact ball with $v_t = 42\unit{m/s}$, dropped from $20\unit{m}$, that ratio reaches about $0.2$ just before landing, and the ball arrives at $18.8$ instead of $19.8\unit{m/s}$. For a feather the model fails almost at once.

## Common mistakes

- **"At the top the acceleration is zero."** Only the velocity is zero there. If the acceleration vanished too, the body would hang in the air.
- **"Heavier bodies fall faster."** In air, of two bodies with the same size and shape the heavier does fall faster, but because drag matters less for it, not because gravity accelerates it more.
- **Putting the minus sign inside $g$.** With $g = -9.81$ and the formula $-\tfrac12 g t^2$ the body falls upwards. Keep $g$ positive.
- **Using $v = gt$ for a thrown body.** That form holds only for a start from rest.

## Connections

Free fall is [uniformly accelerated motion](uniformly-accelerated-motion.md) with a value of the acceleration set by nature. It supplies the vertical half of [projectile motion](projectile-motion.md), and the relation $v^2 = 2gh$ returns as an exchange between kinetic and [gravitational potential energy](../work-and-energy/gravitational-potential-energy-near-the-earth.md). Far from the surface, where $g$ is no longer constant, it is replaced by [universal gravitation](../gravitation-and-central-forces/universal-gravitation.md).
