---
id: mechanics/newtonian-dynamics/rocket-equation
title: "Rocket equation"
summary: "Tsiolkovsky's equation for the velocity of a rocket ejecting mass at constant exhaust speed."
prerequisites: [mechanics/newtonian-dynamics/variable-mass-systems]
tags: [dynamics, momentum]
references:
  - title: "Physics"
    author: "Paul Peter Urone, Roger Hinrichs (OpenStax)"
    url: "https://openstax.org/details/books/physics"
    license: "CC-BY-4.0"
    note: "Ch. 4.4 \"Newton's Third Law of Motion\": rocket propulsion as action and reaction."
aliases: [equazione del razzo, equazione di Tsiolkovsky]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
A rocket accelerates by throwing mass backwards. The **Tsiolkovsky rocket equation** gives the change in its velocity from the mass of propellant it burns.

## Derivation

In free space (no external forces), a rocket of mass $m$ and speed $v$ ejects in time $\dd t$ a mass $|\dd m| = -\dd m$ of gas with speed $v_\text{ex}$ **relative to the rocket**, backwards. From the [variable-mass equation](variable-mass-systems.md) with $u - v = -v_\text{ex}$:

$$
m\frac{\dd v}{\dd t} = -v_\text{ex}\frac{\dd m}{\dd t} \quad\Rightarrow\quad \dd v = -v_\text{ex}\frac{\dd m}{m}
$$

The same result follows directly from momentum conservation in the frame where the rocket is momentarily at rest. Integrating from initial mass $m_0$ to final mass $m_f$:

$$
\Delta v = v_\text{ex}\ln\frac{m_0}{m_f}
$$

## Consequences

- $\Delta v$ depends only on the exhaust speed and on the **mass ratio** $m_0/m_f$, not on how fast the fuel is burned (in the absence of gravity and drag).
- The dependence is logarithmic: to double $\Delta v$ the mass ratio must be squared. With $v_\text{ex} \approx 4.4\unit{km/s}$ (hydrogen–oxygen), reaching low Earth orbit, which needs $\Delta v \approx 9.4\unit{km/s}$ including losses, requires $m_0/m_f = e^{9.4/4.4} \approx 8.5$: more than $88\,\%$ of the launch mass must be propellant.
- This is why rockets have **stages**: dropping empty tanks reduces the dead mass that must still be accelerated.

![Velocity gained by a rocket as a function of the mass ratio $m_0/m_f$, in units of the exhaust speed: the growth is only logarithmic.](../../../figures/mechanics/newtonian-dynamics/rocket-equation.svg)

## Thrust and gravity

The thrust is $F = v_\text{ex}\,|\dot m|$. Launching vertically in a uniform field,

$$
m\frac{\dd v}{\dd t} = v_\text{ex}|\dot m| - mg
$$

so the rocket lifts off only if the thrust exceeds the weight. With constant burn rate over a burn time $t_b$, $\Delta v = v_\text{ex}\ln(m_0/m_f) - g t_b$: the "gravity loss" penalises slow burns.

## Not pushing on the air

A rocket does not push against the atmosphere; it works best in vacuum. The force on the rocket is the reaction to the force with which it expels its exhaust: a direct application of Newton's third law and of momentum conservation.
