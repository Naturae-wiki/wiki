---
id: mechanics/kinematics/velocity
title: Velocity
summary: Average and instantaneous velocity as the ratio of displacement to time and as the derivative of position; speed.
prerequisites: [mechanics/kinematics/position-and-displacement]
tags: [kinematics, vectors, derivatives]
references:
  - title: "Velocity"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Velocity"
    license: "CC-BY-SA-4.0"
    note: "Average and instantaneous velocity, speed as magnitude, average speed at least the magnitude of average velocity, harmonic mean for equal distances, area under v(t)."
aliases: [velocità, velocità media, velocità istantanea]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

Velocity measures how quickly the [position](position-and-displacement.md) of a point particle changes, and in which direction. It answers two questions at once: how fast, and which way. The picture to keep in mind is an arrow attached to the moving particle, pointing where the particle is heading at that moment, with a length proportional to how fast it goes. Because it has a direction, velocity is a [vector](../../geometry/vector-algebra/vectors.md); its size alone is the **speed**, a scalar. Telling the two apart is the first step of kinematics, and almost everything later (acceleration, momentum, kinetic energy) is built on velocity.

## Average velocity

Between times $t_1$ and $t_2 = t_1 + \Delta t$ the particle moves from $\vec r(t_1)$ to $\vec r(t_2)$. The average velocity is the ratio of the displacement to the time interval:

$$
\vec v_\text{avg} = \frac{\Delta \vec r}{\Delta t} = \frac{\vec r(t_2) - \vec r(t_1)}{t_2 - t_1}
$$

Here $\Delta\vec r$ is the displacement in metres and $\Delta t > 0$ the elapsed time in seconds. Dividing a vector by a positive number keeps its direction, so the average velocity points along the displacement. Its dimensions are $[L][T]^{-1}$ and in SI units it is measured in $\mathrm{m/s}$; for everyday speeds the kilometre per hour is common, with $1\unit{m/s} = 3.6\unit{km/h}$.

The average velocity depends only on where the particle starts and ends, not on what it does in between. A runner who completes a lap of a track and stops at the start line has zero average velocity over the lap, however fast they ran.

## Instantaneous velocity

To describe a single moment we let the interval shrink. The instantaneous velocity is the limit of the average velocity as $\Delta t \to 0$, which is the time derivative of position:

$$
\vec v(t) = \lim_{\Delta t \to 0} \frac{\vec r(t+\Delta t) - \vec r(t)}{\Delta t} = \frac{\dd \vec r}{\dd t} = \dot x\,\uI + \dot y\,\uJ + \dot z\,\uK
$$

The last form follows because the unit vectors $\uI$, $\uJ$, $\uK$ of a fixed Cartesian frame do not change in time, so the derivative acts on the coordinates alone (see [vector functions of a scalar](../../geometry/vector-algebra/vector-functions-of-a-scalar.md)). Each component is the rate of change of one coordinate: $v_x = \dd x/\dd t$, and so on.

As $\Delta t \to 0$ the vector $\Delta \vec r$ becomes an ever shorter chord of the trajectory and lines up with the tangent. Hence **the instantaneous velocity is always tangent to the trajectory** and points in the direction of motion.

![For motion along a line, the average velocity between $t_1$ and $t_2$ is the slope $\Delta x / \Delta t$ of the chord of $x(t)$; as $t_2 \to t_1$ the chord turns into the tangent at $t_1$, whose slope is the instantaneous velocity $v(t_1)$.](../../../figures/mechanics/kinematics/velocity-secant-tangent.svg)

The figure shows the same limit for motion along a line: the slope of the chord is the average velocity, and the slope of the tangent it turns into is the instantaneous velocity.

## Average and instantaneous velocity together

The average describes a whole interval and the instantaneous velocity a single moment, so the two generally differ. They are linked by integration. Integrating $\dd\vec r/\dd t$ from $t_1$ to $t_2$ gives back the displacement,

$$
\Delta\vec r = \int_{t_1}^{t_2} \vec v(t)\,\dd t, \qquad \text{so} \qquad \vec v_\text{avg} = \frac{1}{\Delta t}\int_{t_1}^{t_2} \vec v(t)\,\dd t
$$

The average velocity is the time average of the instantaneous velocity. For motion along a line this says that the displacement is the signed area under the graph of $v(t)$, an idea used throughout [rectilinear motion](rectilinear-motion.md). The two velocities agree at every instant of an interval only when the velocity is constant, which is [uniform rectilinear motion](uniform-rectilinear-motion.md).

## Speed

The speed is the magnitude of the instantaneous velocity. Over a short time $\dd t$ the particle moves a distance $\dd s$ along the trajectory, and for an infinitesimal step the chord and the arc have the same length, $|\dd\vec r| = \dd s$. Dividing by $\dd t$:

$$
v = |\vec v| = \frac{\dd s}{\dd t}
$$

So the speed is the rate at which the distance travelled $s$ grows; it is what a car's speedometer shows. Over a finite interval the **average speed** is $s/\Delta t$. Because $|\Delta \vec r| \le s$, the average speed is never smaller than the magnitude of the average velocity, and the two are equal only for motion along a straight line without reversing.

## Worked examples

**Motion along a line.** A particle moves along the $x$ axis with $x(t) = 3\unit{m/s^2}\cdot t^2$. Its instantaneous velocity is $v_x(t) = 6\unit{m/s^2}\cdot t$, so at $t = 2\unit{s}$ it is $12\unit{m/s}$. The average velocity between $0$ and $2\unit{s}$ is instead $\Delta x/\Delta t = 12\unit{m}/2\unit{s} = 6\unit{m/s}$, half the final value.

**Motion in a plane.** A particle has position $\vec r(t) = (2\unit{m/s})\,t\,\uI + (1\unit{m/s^2})\,t^2\,\uJ$, a parabola. Differentiating, $\vec v(t) = 2\unit{m/s}\,\uI + (2\unit{m/s^2})\,t\,\uJ$. At $t = 1\unit{s}$ the velocity is $(2, 2)\unit{m/s}$, of magnitude $2\sqrt 2 \approx 2.83\unit{m/s}$, pointing at $45^\circ$ above the $x$ axis. Between $t = 0$ and $t = 2\unit{s}$ the displacement is $(4, 4)\unit{m}$, so $\vec v_\text{avg} = (2, 2)\unit{m/s}$, with magnitude $2.83\unit{m/s}$. The distance travelled is the arc length,

$$
s = \int_0^2 \sqrt{4 + 4t^2}\,\dd t = 2\sqrt5 + \operatorname{arsinh} 2 \approx 5.92\unit{m}
$$

(lengths in metres, $t$ in seconds), so the average speed is $2.96\unit{m/s}$, slightly more than $|\vec v_\text{avg}|$, as it must be on a curved path. Here the average velocity happens to equal the instantaneous velocity at the midpoint $t = 1\unit{s}$: this is true whenever position is a quadratic function of time, that is at constant acceleration, but not in general.

**A round trip.** A car drives $60\unit{km}$ at $30\unit{km/h}$ and comes back at $60\unit{km/h}$. The average velocity is zero, since it ends where it started. The average speed is not the mean of the two speeds, $45\unit{km/h}$: the trip takes $2\unit{h} + 1\unit{h} = 3\unit{h}$ for $120\unit{km}$, so it is $40\unit{km/h}$. Averaging over equal distances gives the harmonic mean, because the car spends more time at the lower speed.

## Checks

- **Dimensions.** Every expression above is a length divided by a time; in the plane example, $(2\unit{m/s^2})\,t$ is in $\mathrm{m/s}$ when $t$ is in seconds.
- **Constant velocity.** If $\vec r(t) = \vec r_0 + \vec v_0 t$, then $\dd\vec r/\dd t = \vec v_0$ and $\vec v_\text{avg} = \vec v_0$ over any interval: the average and the instantaneous velocity coincide, as they should.
- **Short intervals.** Over a very short interval the chord hugs the curve, so $|\Delta\vec r| \to s$ and the average speed tends to $|\vec v_\text{avg}|$.

## Common mistakes

- **Velocity and speed are not the same.** A car going round a bend at a steady $50\unit{km/h}$ has constant speed but changing velocity, because the direction changes. That change is an [acceleration](acceleration.md).
- **Average speed is not the average of speeds.** The round trip above shows that the result depends on whether equal times or equal distances are spent at each speed.
- **Velocity is not always along the position vector.** $\vec v$ is tangent to the trajectory; $\vec r$ points from the origin, which is an arbitrary choice. Moving the origin changes $\vec r$ but not $\vec v$.
- **A negative velocity component is not slowing down.** The sign of $v_x$ only says which way along the axis the particle moves.

## Where it fits

Velocity is defined relative to a [frame of reference](reference-frames.md): the velocity of a passenger walking in a train is different for someone on the platform, and how velocities combine between frames is the subject of [relative motion](relative-motion.md) and [Galilean transformations](galilean-transformations.md). The rate of change of velocity is the [acceleration](acceleration.md), and together they describe [rectilinear motion](rectilinear-motion.md), [projectile motion](projectile-motion.md) and [uniform circular motion](uniform-circular-motion.md). In dynamics, velocity enters [Newton's laws](../newtonian-dynamics/newtons-laws.md) through momentum, $\vec p = m\vec v$.
