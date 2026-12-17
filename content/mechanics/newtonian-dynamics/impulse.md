---
id: mechanics/newtonian-dynamics/impulse
title: Impulse
summary: Impulse is the time integral of a force and equals the change in momentum; it describes brief, intense interactions where only the total effect is known.
prerequisites: [mechanics/newtonian-dynamics/momentum]
tags: [dynamics, momentum, impulse]
aliases: [impulso]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

When a bat hits a ball or a hammer hits a nail, the force is huge but lasts only a fraction of a second, and its exact time dependence is usually unknown. What can be known and measured is the total effect of the force over the interaction, the impulse.

## Definition and the impulse-momentum theorem

The **impulse** of a force $\vec F(t)$ acting between times $t_1$ and $t_2$ on a body is

$$
\vec J = \int_{t_1}^{t_2} \vec F(t)\,\dd t
$$

Its dimensions are $[M][L][T]^{-1}$ and its unit is $\mathrm{N\,s} = \mathrm{kg\,m/s}$, the same as momentum. Integrating Newton's second law, $\vec F = \dd\vec p/\dd t$, over the interval, with $\vec F$ the net force on the body, gives the **impulse-momentum theorem**:

$$
\vec J = \vec p(t_2) - \vec p(t_1) = \Delta\vec p
$$

The impulse of the net force equals the change of [momentum](momentum.md). Graphically, $|\vec J|$ is the area under the $F(t)$ curve for a one-dimensional force.

## Average force

The average force over the interval is $\vec F_\text{avg} = \vec J/\Delta t$, where $\Delta t = t_2 - t_1$. For a given $\Delta p$, a longer contact time means a smaller average force, which is the principle behind airbags, crumple zones and bending the knees when landing.

**Example 1.** A baseball of mass $0.145\unit{kg}$ arrives at $40\unit{m/s}$ and leaves the bat in the opposite direction at $50\unit{m/s}$. Taking the outgoing direction as positive, $\Delta p = 0.145\,(50 - (-40)) = 13.05\unit{N\,s}$. If the contact lasts $1.0\unit{ms}$, the average force is $13.05/0.001 \approx 1.3\times 10^4\unit{N}$, around $9\times 10^3$ times the ball's weight $1.42\unit{N}$. For this reason weight can be neglected during the impact.

**Example 2.** A $70\unit{kg}$ person lands at $5\unit{m/s}$ and stops. Stopping in $0.02\unit{s}$ (stiff legs) needs an average force of $70\cdot 5/0.02 = 17\,500\unit{N}$; stopping in $0.2\unit{s}$ (bent knees) needs $1750\unit{N}$, ten times less.

## The impulse approximation

If a force is large compared with all other forces acting during a short time, those other forces contribute negligibly to the impulse: their contribution is of order $F_\text{other}\Delta t \to 0$ as $\Delta t \to 0$. In the idealised limit of an instantaneous force, the position does not change during the interaction but the momentum jumps by $\vec J$. This approximation justifies applying momentum conservation to [collisions](collisions.md), even in the presence of gravity or friction.

For a variable-force example, $F(t) = F_0\sin(\pi t/\Delta t)$ for $0 \le t \le \Delta t$ gives $J = 2F_0\Delta t/\pi$, so the average force is $2F_0/\pi \approx 0.64\,F_0$.
