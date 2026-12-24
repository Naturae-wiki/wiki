---
id: mechanics/work-and-energy/gravitational-potential-energy-near-the-earth
title: "Gravitational potential energy near the Earth"
summary: "U = mgh for a uniform gravitational field, with its range of validity."
prerequisites: [mechanics/work-and-energy/potential-energy, mechanics/newtonian-dynamics/weight]
tags: [dynamics, energy, gravity]
references:
  - title: "Light and Matter"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/lm/"
    license: "CC-BY-SA-3.0"
    note: "Section \"An equation for gravitational potential energy\"."
  - title: "Simple Nature"
    author: "Benjamin Crowell"
    url: "https://www.lightandmatter.com/sn/"
    license: "CC-BY-SA-3.0"
    note: "Ch. 2, section \"Gravitational energy\"."
aliases: [energia potenziale gravitazionale, energia potenziale della forza peso]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Climbing stairs is tiring and walking along a corridor much less so, although both cover distance. Gravity makes the difference: it charges for height and for nothing else. Every metre gained costs the same, wherever on the staircase it is and whichever way the stairs turn, and every metre lost pays the same amount back. The energy stored in this way is the **gravitational potential energy**. Close to the ground, where the pull of the Earth is practically the same everywhere, it is simply weight times height.

## The formula

A body of mass $m$, in kilograms, at height $y$, in metres, has the gravitational potential energy

$$
U = mgy ,
$$

in joules, where $g \approx 9.81\unit{m/s^2}$ is the acceleration of gravity and $y$ is measured **upwards** from a level where $U$ is set to zero. That level is arbitrary: the floor, sea level, a tabletop. Below it $U$ is negative. What can be measured is the change

$$
\Delta U = mg\,\Delta y ,
$$

and that does not depend on the level chosen, as shown under [potential energy](potential-energy.md). **Dimensions:** $[M][L][T]^{-2}\cdot[L]$ is a force times a length, an energy.

## Where it comes from

The [weight](../newtonian-dynamics/weight.md) of the body is $\vec F = -mg\,\uJ$, with $\uJ$ pointing up. Let the body move from $A$ to $B$ along any curve, and cut the curve into small steps $\dd\vec r = \dd x\,\uI + \dd y\,\uJ + \dd z\,\uK$. The work of the weight in one step is

$$
\vec F\cdot\dd\vec r = -mg\,\uJ\cdot(\dd x\,\uI + \dd y\,\uJ + \dd z\,\uK) = -mg\,\dd y .
$$

The sideways parts of the step have dropped out, because the weight is perpendicular to them. Since $mg$ is constant, adding up the steps gives

$$
W_{A\to B} = -mg\int_{y_A}^{y_B}\dd y = -mg\,(y_B - y_A) .
$$

Only the two heights are left, so the force is [conservative](conservative-forces.md), and by definition $\Delta U = -W = mg\,(y_B - y_A)$. Up and down stretches along the way cancel: a step up by $\dd y$ costs what the step down by $\dd y$ returns.

## Worked example: three routes for a hiker

A $60\unit{kg}$ hiker goes from a hut $A$ at $800\unit{m}$ to a hut $B$ at $1500\unit{m}$.

![Three routes from A at 800 m to B at 1500 m, drawn over lines of equal height. The direct route climbs 700 m, the winding one 800 m with 100 m of descent, the one over the summit 900 m with 200 m of descent. For a 60 kg hiker the potential energy rises by 412 kJ on all three.](../../../figures/mechanics/work-and-energy/routes-between-two-heights.svg)

The weight is $60\cdot9.81 = 589\unit{N}$, and on every route

$$
\Delta U = 589\unit{N}\cdot700\unit{m} = 4.12\times10^5\unit{J} = 412\unit{kJ} .
$$

Over the summit, the first $900\unit{m}$ of ascent raise $U$ by $530\unit{kJ}$ and the $200\unit{m}$ of descent lower it by $118\unit{kJ}$. The balance is again $412\unit{kJ}$.

**The hiker does not feel it that way.** Muscles convert about a quarter of the chemical energy they use into work, so $412\unit{kJ}$ of climbing takes about $1.65\unit{MJ}$ from food, close to $400\unit{kcal}$. On the way down the potential energy that is given back does not refill the muscles. It ends up as heat in the legs, the shoes and the ground. The route over the summit is therefore more tiring, although $\Delta U$ is the same.

## Turning height into speed

If only gravity does work, [mechanical energy is conserved](conservation-of-mechanical-energy.md): a body that starts from rest and descends by $h$ gains $\tfrac12mv^2 = mgh$, so $v = \sqrt{2gh}$. The mass cancels, and so does the shape of a frictionless track.

The same count sets the scale of water power. One cubic metre of water, $1000\unit{kg}$, descending $100\unit{m}$ releases $1000\cdot9.81\cdot100 = 9.81\times10^5\unit{J}$, or $0.27\unit{kWh}$. That is little for a tonne of water, which is why hydroelectric plants need large flows or great heights.

## Extended bodies

Which height should be used for a body that is not small? Divide it into parts of mass $m_i$ at heights $y_i$ and add:

$$
U = \sum_i m_i g y_i = g\sum_i m_i y_i = Mg\,y_\text{cm} ,
$$

where $M$ is the total mass and $y_\text{cm} = \sum_i m_iy_i/M$ is the height of the [centre of mass](../newtonian-dynamics/center-of-mass.md). The whole mass counts as if it were there, however the body is shaped or turned.

**Example.** A uniform ladder of $12\unit{kg}$ and $4.0\unit{m}$ lies on the ground and is set upright. Its top rises by $4.0\unit{m}$ but its centre of mass only by $2.0\unit{m}$, so $\Delta U = 12\cdot9.81\cdot2.0 = 235\unit{J}$. A jumper who arches over a bar gains from the same rule: the body passes over the bar piece by piece, and the centre of mass can stay a little below it.

## How far up it holds

The formula assumes a constant $g$. Gravity really weakens with the distance from the centre of the Earth, and for a spherical Earth the exact [potential energy](../gravitation-and-central-forces/gravitational-potential.md) is $-GMm/r$, where in this section $M$ is the mass of the Earth and $G$ the gravitational constant. Rising from the surface, at $r = R$, to a height $y$ gives

$$
\Delta U = GMm\left(\frac1R - \frac1{R + y}\right) = \frac{GMm\,y}{R\,(R + y)} = \frac{mgy}{1 + y/R}, \qquad g = \frac{GM}{R^2} .
$$

For $y \ll R$ the denominator is close to $1$ and $mgy$ returns. In general $mgy$ is too large, by the fraction $y/R$ of the exact value. With $R = 6371\unit{km}$ the excess is

| height $y$ | excess of $mgy$ |
|---|---|
| $1\unit{km}$ | $0.016\,\%$ |
| $10\unit{km}$ | $0.16\,\%$ |
| $100\unit{km}$ | $1.6\,\%$ |
| $400\unit{km}$, a low orbit | $6.3\,\%$ |

For a climb of a few kilometres another approximation matters more: the measured $g$ at sea level varies from $9.780\unit{m/s^2}$ at the equator to $9.832\unit{m/s^2}$ at the poles, so using $9.81$ everywhere can be off by up to $0.3\,\%$.

The direction of gravity changes from place to place as well, by about $1^\circ$ for every $111\unit{km}$ along the surface. Over such distances the levels of equal $U$ are no longer flat planes but follow the curve of the Earth. The formula survives if $y$ is understood as the height above sea level and not above a flat plane.

## Common mistakes

- **Using the length of the path.** On a slope of length $L$ and angle $\theta$, $\Delta y = L\sin\theta$, not $L$.
- **Pointing $y$ downwards.** Then the sign changes: $U = -mgy$. It is safer to keep $y$ upwards.
- **Counting gravity twice.** Use $\Delta U$ or the work of the weight in a balance, not both.
- **Reading $mg\,\Delta y$ as the work of the hand.** They are equal when the kinetic energy is the same at the start and at the end and no other force does work. If the body is also set in motion, the hand does more.
- **"The body has it."** The energy belongs to the body and the Earth together.

## Connections

The page applies the definition of potential energy to the weight. Differentiating the result gives the force back, $F_y = -\dd U/\dd y = -mg$, as in [force from potential energy](force-and-potential-energy.md). Far from the surface $mgy$ is replaced by $-GMm/r$, which leads to the [escape velocity](../gravitation-and-central-forces/escape-velocity.md).
