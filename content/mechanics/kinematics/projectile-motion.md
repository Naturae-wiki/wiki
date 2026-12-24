---
id: mechanics/kinematics/projectile-motion
title: "Projectile motion"
summary: "Motion under constant gravity in two dimensions: parabolic trajectory, range, maximum height and time of flight."
prerequisites: [mechanics/kinematics/free-fall, mechanics/kinematics/curvilinear-motion]
tags: [kinematics, gravity]
references:
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Section \"Projectiles move along parabolas.\": independence of horizontal and vertical motion."
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 5.3 \"Projectile Motion\": trajectory, maximum height, range and time of flight."
aliases: [moto del proiettile, moto parabolico]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Throw a ball across a field and it does two things at once. It keeps moving forward at a steady rate, and it falls, exactly as a dropped ball falls. The arc it draws is the combination of the two. A **projectile** is a body that has been launched and then moves under gravity alone. The idea to hold on to is that the forward motion and the fall do not interfere, so a problem in two dimensions splits into two problems in one dimension that share the same clock. From that follow the parabolic path, the range, and the rule that $45^\circ$ throws farthest on level ground.

## Two independent motions

Take $x$ horizontal and $y$ vertically upwards, with the launch point at the origin. Let $v_0$ be the launch speed, in $\mathrm{m/s}$, $\theta$ the launch angle above the horizontal, and $g \approx 9.81\unit{m/s^2}$ the magnitude of the acceleration of gravity. With no air resistance the acceleration is $\vec a = -g\,\uJ$, that is

$$
a_x = 0, \qquad a_y = -g .
$$

Neither equation contains the other coordinate or its velocity, and this is the independence of the two motions. Horizontally there is [uniform motion](uniform-rectilinear-motion.md) with velocity $v_0\cos\theta$; vertically there is [free fall](free-fall.md) with initial velocity $v_0\sin\theta$. Integrating once and then again,

$$
v_x = v_0\cos\theta, \qquad v_y = v_0\sin\theta - g t,
$$

$$
x = v_0\cos\theta\;t, \qquad y = v_0\sin\theta\;t - \tfrac12 g t^2 .
$$

The figure shows two consequences. A ball dropped and a ball thrown horizontally from the same height are level with each other at every instant and land together. And in any throw the ball is always a distance $\tfrac12 g t^2$ below the straight line it would follow without gravity, whatever the launch angle: $\vec r = \vec v_0 t - \tfrac12 g t^2\,\uJ$.

![Left: a dropped ball (squares) and a ball thrown sideways at $10\unit{m/s}$ (circles) are at the same height at equal times, while the horizontal velocity stays constant. Right: a ball launched at $20\unit{m/s}$ and $40^\circ$ is always $gt^2/2$ below the point (open circle) where it would be without gravity.](../../../figures/mechanics/kinematics/projectile-independence.svg)

## The parabola

To find the shape of the path, eliminate the time. From the horizontal equation $t = x/(v_0\cos\theta)$, valid for $\cos\theta \neq 0$, and substituting in $y$,

$$
y = x\tan\theta - \frac{g}{2 v_0^2\cos^2\theta}\,x^2 .
$$

The first term is the straight line of the launch direction, the second is the fall below it. This is a parabola with a vertical axis, opening downwards. For a throw straight up, $\cos\theta = 0$, the path collapses to a vertical segment and only the equations in $t$ can be used.

## Height, time of flight and range

At the highest point $v_y = 0$, so $t_\text{top} = v_0\sin\theta/g$. The height there is that of a vertical throw with speed $v_0\sin\theta$. If the ball lands at the height it started from, setting $y = 0$ gives $t = 0$, the launch, or

$$
t_\text{flight} = \frac{2v_0\sin\theta}{g}, \qquad h_\text{max} = \frac{v_0^2\sin^2\theta}{2g} .
$$

The **range** $R$ is the horizontal distance covered in the time of flight. Using $2\sin\theta\cos\theta = \sin 2\theta$,

$$
R = v_0\cos\theta\;\frac{2v_0\sin\theta}{g} = \frac{v_0^2\sin 2\theta}{g} .
$$

The sine is largest when $2\theta = 90^\circ$, so on level ground the best angle is $45^\circ$ and $R_\text{max} = v_0^2/g$. A low launch gives a large horizontal velocity but little time in the air, a steep one the opposite, and $45^\circ$ is the best compromise. Because $\sin 2\theta = \sin(180^\circ - 2\theta)$, the complementary angles $\theta$ and $90^\circ - \theta$ have the same range, as the next figure shows. The steeper of the two goes higher and takes longer.

![Trajectories with the same launch speed and different angles: $45^\circ$ gives the largest range, and complementary angles such as $30^\circ$ and $60^\circ$ land at the same point.](../../../figures/mechanics/kinematics/projectile-trajectories.svg)

## Landing below the launch point

If the ground at the landing point is a height $H$ below the launch point, the level-ground formulas no longer apply, but the equations of motion do. Setting $y = -H$ and taking the positive root,

$$
t = \frac{v_0\sin\theta + \sqrt{v_0^2\sin^2\theta + 2gH}}{g}, \qquad R = v_0\cos\theta\;t .
$$

The speed on impact follows from $v_x^2 + v_y^2$, with $v_y^2 = v_0^2\sin^2\theta + 2gH$ from free fall. The angle drops out:

$$
v = \sqrt{v_0^2 + 2gH} .
$$

The best angle is now below $45^\circ$. To find it, put $x = R$, $y = -H$ in the parabola and use $1/\cos^2\theta = 1 + \tan^2\theta$:

$$
-H = R\tan\theta - \frac{gR^2}{2v_0^2}\left(1 + \tan^2\theta\right) .
$$

Differentiate with respect to $\tan\theta$ and set $\dd R = 0$. This leaves $R = (gR^2/v_0^2)\tan\theta$, so $\tan\theta = v_0^2/(gR)$. Putting it back and solving for $R$,

$$
R_\text{max} = \frac{v_0\sqrt{v_0^2 + 2gH}}{g}, \qquad \tan\theta_\text{best} = \frac{v_0}{\sqrt{v_0^2 + 2gH}} .
$$

For $H = 0$ these give back $v_0^2/g$ and $45^\circ$.

## Worked example

A ball is kicked at $v_0 = 20\unit{m/s}$, $\theta = 30^\circ$, so $v_x = 17.32\unit{m/s}$ and the initial $v_y$ is $10.0\unit{m/s}$.

**On level ground.**

- $t_\text{flight} = 2\times10.0/9.81 = 2.04\unit{s}$
- $h_\text{max} = 10.0^2/19.62 = 5.10\unit{m}$
- $R = 400\times\sin 60^\circ/9.81 = 35.3\unit{m}$, which agrees with $17.32\times2.04\unit{m}$

At $60^\circ$ the range is the same, but the ball rises to $15.3\unit{m}$ and flies for $3.53\unit{s}$.

**From a terrace $10\unit{m}$ above the ground.**

- $t = \left(10.0 + \sqrt{100 + 196.2}\right)/9.81 = 2.77\unit{s}$
- $R = 17.32\times2.77 = 48.0\unit{m}$
- $v = \sqrt{400 + 196.2} = 24.4\unit{m/s}$ on impact

The best angle from the terrace has $\tan\theta = 20/24.4$, so $\theta = 39.3^\circ$, with a range of $49.8\unit{m}$. Launching at $45^\circ$ instead gives $49.1\unit{m}$, only a little less, because near a maximum the range changes slowly with the angle.

## Checks and limits of the model

**Dimensions.** $[v_0^2/g] = [L]^2[T]^{-2}/([L][T]^{-2}) = [L]$, so the range is a length.

**Limits.** For $\theta \to 0$ the range on level ground tends to zero, since the ball lands at once; for $\theta \to 90^\circ$ it also tends to zero, since the ball comes back to the thrower.

**Air resistance.** This is usually the first assumption to fail. [Drag](../newtonian-dynamics/drag-forces.md) shortens the range, lowers the top and makes the descent steeper than the ascent, so the path is no longer symmetric. A numerical estimate for a baseball hit at $45\unit{m/s}$ and $45^\circ$, with a drag coefficient of $0.35$, gives a range near $110\unit{m}$ instead of the $206\unit{m}$ of the formula. At $10\unit{m/s}$ the loss is only about $5\,\%$. Spin adds a sideways or upward force: the lift on a driven golf ball can carry it farther than it would go in vacuum at the same low launch angle.

**Flat Earth, constant $g$.** The model assumes heights and ranges much smaller than the Earth's radius. A long-range missile follows a piece of an ellipse, as in [orbits](../gravitation-and-central-forces/orbits.md), and the Earth's rotation deflects it through the [Coriolis force](coriolis-force.md).

## Common mistakes

- **"At the top the ball stops."** Only $v_y$ vanishes. The ball still moves horizontally at $v_0\cos\theta$, and its acceleration is still $g$ downwards.
- **"A force keeps pushing it forward."** After the launch nothing pushes the ball forward. The horizontal velocity persists because no force changes it.
- **Using $R = v_0^2\sin 2\theta/g$ on uneven ground.** It holds only when launch and landing are at the same height.
- **"A faster horizontal throw stays up longer."** From a given height the time of fall does not depend on the horizontal velocity.

## Connections

The page combines [uniform motion](uniform-rectilinear-motion.md) and [free fall](free-fall.md). How the constant acceleration divides into parts along and across the path is worked out in [tangential and normal acceleration](tangential-and-normal-acceleration.md). The impact speed is an instance of the [conservation of mechanical energy](../work-and-energy/conservation-of-mechanical-energy.md). Seen by an observer who moves along at $v_0\cos\theta$, the ball simply goes up and down, an example of [relative motion](relative-motion.md).
