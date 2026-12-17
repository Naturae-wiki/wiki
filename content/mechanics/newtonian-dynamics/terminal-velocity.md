---
id: mechanics/newtonian-dynamics/terminal-velocity
title: "Terminal velocity"
summary: "The limiting speed of a body falling through a fluid, with the full velocity-time solution for linear and quadratic drag."
prerequisites: [mechanics/newtonian-dynamics/drag-forces, mechanics/kinematics/free-fall]
tags: [dynamics, fluids, differential-equations]
references:
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Section \"Fluid friction\"."
aliases: [velocità limite, velocità terminale]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A body falling through air or water does not accelerate forever: as its speed grows, so does the [drag](drag-forces.md), until drag balances the weight and the body falls at constant speed. That speed is the **terminal velocity**.

## Terminal velocity

Setting the net force to zero, with $y$ pointing down:

- linear drag, $mg = b v_t$: $\quad v_t = \dfrac{mg}{b}$;
- quadratic drag, $mg = \frac12 C_\text{D}\rho A v_t^2$: $\quad v_t = \sqrt{\dfrac{2mg}{C_\text{D}\rho A}}$.

For bodies of the same shape and density, $m \propto L^3$ and $A \propto L^2$, so in the quadratic regime $v_t \propto \sqrt L$: large bodies fall faster. A raindrop of $2\unit{mm}$ falls at about $6.5\unit{m/s}$; a skydiver in a belly-down position at about $55\unit{m/s}$.

## Linear drag: the full solution

Newton's second law, $m\dot v = mg - bv$, with $v(0) = 0$, is a first-order linear equation. Its solution is

$$
v(t) = v_t\left(1 - e^{-t/\tau}\right), \qquad \tau = \frac{m}{b}
$$

The velocity approaches $v_t$ exponentially with time constant $\tau$; after $3\tau$ it is within $5\,\%$ of the limit. For $t \ll \tau$, $v \approx gt$: ordinary free fall.

## Quadratic drag: the full solution

Now $m\dot v = mg - c v^2$ with $c = \frac12 C_\text{D}\rho A$. Separating variables,

$$
\int_0^v \frac{\dd v'}{1 - v'^2/v_t^2} = g t \quad\Rightarrow\quad v(t) = v_t\tanh\left(\frac{g t}{v_t}\right)
$$

which again starts as $gt$ and saturates at $v_t$, now on the time scale $v_t/g$.

![Velocity of a body falling from rest with linear and with quadratic drag, compared with free fall: both approach the terminal velocity $v_t$.](../../../figures/mechanics/newtonian-dynamics/terminal-velocity.svg)

**Example.** A skydiver with $v_t = 55\unit{m/s}$: $v_t/g \approx 5.6\unit{s}$. After $5.6\unit{s}$ the speed is $\tanh 1 \approx 76\,\%$ of $v_t$, after $11\unit{s}$ about $96\,\%$. Opening the parachute increases $C_\text{D}A$ by a factor of order 30, lowering $v_t$ to about $5\unit{m/s}$.

## Check

Both solutions have the right dimensions ($\tau$ is a time, $v_t/g$ is a time) and the right limits: $v \to gt$ for short times and $v \to v_t$ for long times.
