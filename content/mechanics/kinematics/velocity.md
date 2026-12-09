---
id: mechanics/kinematics/velocity
title: Velocity
summary: Average and instantaneous velocity as the ratio of displacement to time and as the derivative of position; speed.
prerequisites: [mechanics/kinematics/position-and-displacement]
tags: [kinematics, vectors, derivatives]
aliases: [velocità]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---

Velocity measures how quickly the [position](position-and-displacement.md) of a point particle changes.

## Average velocity

Between times $t_1$ and $t_2 = t_1 + \Delta t$ the average velocity is the ratio of the displacement to the time interval:

$$
\vec v_\text{avg} = \frac{\Delta \vec r}{\Delta t} = \frac{\vec r(t_2) - \vec r(t_1)}{t_2 - t_1}
$$

It has the same direction as the displacement. Its dimensions are $[L][T]^{-1}$ and in SI units it is measured in $\mathrm{m/s}$.

## Instantaneous velocity

Letting the interval shrink to zero gives the instantaneous velocity, the time derivative of position:

$$
\vec v(t) = \lim_{\Delta t \to 0} \frac{\Delta \vec r}{\Delta t} = \frac{\dd \vec r}{\dd t} = \dot x\,\uI + \dot y\,\uJ + \dot z\,\uK
$$

As $\Delta t \to 0$ the vector $\Delta \vec r$ becomes an ever shorter chord of the trajectory and lines up with the tangent: **the instantaneous velocity is always tangent to the trajectory**.

The average velocity describes a whole interval, while the instantaneous velocity describes a single moment, so the two generally differ; they agree at every instant of the interval only when the velocity is constant. The average is in fact the time average of the instantaneous velocity, $\vec v_\text{avg} = \frac{1}{\Delta t}\int_{t_1}^{t_2} \vec v(t)\,\dd t$, which follows from integrating $\dd \vec r / \dd t$ over the interval.

![For motion along a line, the average velocity between $t_1$ and $t_2$ is the slope $\Delta x / \Delta t$ of the chord of $x(t)$; as $t_2 \to t_1$ the chord turns into the tangent at $t_1$, whose slope is the instantaneous velocity $v(t_1)$.](../../../figures/mechanics/kinematics/velocity-secant-tangent.svg)

## Speed

The magnitude of the instantaneous velocity equals the rate at which the distance travelled $s$ along the trajectory grows:

$$
v = |\vec v| = \frac{\dd s}{\dd t}
$$

Over finite intervals, however, the average speed $s/\Delta t$ can be larger than $|\vec v_\text{avg}|$, because $|\Delta \vec r| \le s$.

**Example.** A particle moves along the $x$ axis with $x(t) = 3\unit{m/s^2}\cdot t^2$. Its instantaneous velocity is $v_x(t) = 6\unit{m/s^2}\cdot t$, so at $t = 2\unit{s}$ it is $12\unit{m/s}$. The average velocity between $0$ and $2\unit{s}$ is instead $\Delta x/\Delta t = 12\unit{m}/2\unit{s} = 6\unit{m/s}$.
