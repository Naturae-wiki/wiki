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
  - title: "Tsiolkovsky rocket equation"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Tsiolkovsky_rocket_equation"
    license: "CC-BY-SA-4.0"
    note: "History (Tsiolkovsky 1903), specific impulse and standard gravity, velocity change needed for low Earth orbit, staging."
aliases: [equazione del razzo, equazione di Tsiolkovsky]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Sit on a frictionless cart with a pile of stones and throw them backwards, one after another. Each throw pushes you forwards. The first stones do little, because you must also accelerate the rest of the pile; the last ones do a lot, because the cart is nearly empty. A rocket does the same with gas, continuously. The **rocket equation**, published by Konstantin Tsiolkovsky in 1903, says how much speed is gained in total. The picture to keep in mind is that **most of the propellant is spent on accelerating other propellant**, and that is why rockets are almost all fuel and why they come in stages.

## Statement and derivation

At some instant a rocket in free space, with no external forces, has mass $m$, in $\mathrm{kg}$, and velocity $v$, in $\mathrm{m/s}$. It expels gas backwards at the **exhaust speed** $v_\text{ex}$, measured *relative to the rocket* and taken as constant. In a time $\dd t$ the mass of the rocket changes by $\dd m$, a negative number, and a mass $-\dd m$ of gas is released with velocity $v - v_\text{ex}$. The total momentum is conserved:

$$
mv = (m + \dd m)(v + \dd v) + (-\dd m)(v - v_\text{ex}) .
$$

Expand the right-hand side. The terms $v\,\dd m$ cancel, and the second-order product $\dd m\,\dd v$ is dropped:

$$
mv = mv + m\,\dd v + v_\text{ex}\,\dd m \quad\Rightarrow\quad \dd v = -v_\text{ex}\,\frac{\dd m}{m} .
$$

The general equation for [variable-mass systems](variable-mass-systems.md) gives the same result. Integrate from the initial mass $m_0$, propellant included, to the final mass $m_f$:

$$
\Delta v = -v_\text{ex}\int_{m_0}^{m_f}\frac{\dd m}{m} = v_\text{ex}\ln\frac{m_0}{m_f} .
$$

**Checks.** The logarithm acts on a ratio of masses, a pure number, so $\Delta v$ has the dimensions of $v_\text{ex}$. If no propellant is burnt, $m_f = m_0$ and $\Delta v = 0$. If only a little is burnt, $m_f = m_0 - \delta$, then $\Delta v \approx v_\text{ex}\delta/m_0$: the recoil from a single small throw.

## What the equation says

**Only two things matter**: the exhaust speed and the **mass ratio** $m_0/m_f$. The size of the rocket and the rate of burning do not appear, as long as no external force acts.

**The dependence on mass is logarithmic.** To double $\Delta v$ with the same engine, the mass ratio must be *squared*.

![Velocity gained by a rocket as a function of the mass ratio $m_0/m_f$, in units of the exhaust speed: the growth is only logarithmic.](../../../figures/mechanics/newtonian-dynamics/rocket-equation.svg)

**Turned around, it is exponential.** The fraction of the initial mass that must be propellant is

$$
\frac{m_0 - m_f}{m_0} = 1 - e^{-\Delta v/v_\text{ex}} .
$$

Reaching a low Earth orbit takes $\Delta v \approx 9.4\unit{km/s}$, including what is lost to gravity and air resistance; quoted values vary by a few hundred meters per second. With hydrogen and oxygen, $v_\text{ex} \approx 4.4\unit{km/s}$, the mass ratio is $e^{9.4/4.4} = 8.5$, so $88\,\%$ of the launch mass must be propellant. With $v_\text{ex} = 3.5\unit{km/s}$, in the range of kerosene engines, it is $93\,\%$.

**Burns add up.** If the engine is stopped at mass $m_1$ and restarted later, the two gains are $v_\text{ex}\ln(m_0/m_1)$ and $v_\text{ex}\ln(m_1/m_f)$, and their sum is $v_\text{ex}\ln(m_0/m_f)$, the same as for a single burn. This is why mission planners treat $\Delta v$ as a budget: each maneuver has a price in $\mathrm{km/s}$, and the total decides how much propellant must be carried.

Engineers often quote the *specific impulse* $I_\text{sp} = v_\text{ex}/g_0$, with $g_0 = 9.80665\unit{m/s^2}$. It is measured in seconds, and $3.5\unit{km/s}$ corresponds to $357\unit{s}$.

## Worked example: why rockets have stages

Tanks and engines have mass too, and once empty they are dead weight. Take a $100\unit{t}$ rocket with a $3\unit{t}$ payload and $v_\text{ex} = 3.5\unit{km/s}$. Suppose that $10\,\%$ of the mass of every stage is structure and the rest propellant.

**One stage.** The stage has $97\unit{t}$, of which $87.3\unit{t}$ is propellant. The final mass is $12.7\unit{t}$, so

$$
\Delta v = 3.5\,\ln\frac{100}{12.7} = 7.2\unit{km/s} ,
$$

which is not enough for orbit.

**Two stages.** Split the same $97\unit{t}$ into a first stage of $82.7\unit{t}$ and a second of $14.3\unit{t}$. The first burns $74.4\unit{t}$, and $25.6\unit{t}$ is left. The gain is $3.5\ln(100/25.6) = 4.8\unit{km/s}$. Its empty shell, $8.3\unit{t}$, is dropped. The second stage starts at $17.3\unit{t}$, burns $12.9\unit{t}$ and ends at $4.4\unit{t}$, a mass ratio of $3.9$ again and another $4.8\unit{km/s}$. The gains add up:

$$
\Delta v = 4.77 + 4.77 = 9.5\unit{km/s} .
$$

The propellant is the same, $87.3\unit{t}$. Throwing away $8.3\unit{t}$ of empty tanks at the right moment is worth $2.3\unit{km/s}$.

![Velocity gained against propellant burnt for the two rockets of the example. They are identical until the first stage is empty, at 74 t. The two-stage rocket (solid) then drops its empty tanks and climbs steeply to 9.5 km/s, above the dotted line needed for low Earth orbit; the one-stage rocket (dashed) burns the same propellant and ends at 7.2 km/s. No gravity or drag.](../../../figures/mechanics/newtonian-dynamics/rocket-staging.svg)

## Thrust and gravity

The force that the gas exerts on the rocket is the **thrust**, $F = v_\text{ex}\,|\dot m|$, in newtons, where $|\dot m|$ is the mass burnt per second. In a vertical launch, with uniform gravity $g$ and no air,

$$
m\,\frac{\dd v}{\dd t} = v_\text{ex}\,|\dot m| - mg .
$$

The rocket leaves the ground only if the thrust exceeds the weight. If the rocket of the example burns $500\unit{kg/s}$, its thrust is $3500\times500 = 1.75\unit{MN}$ against a weight of $0.98\unit{MN}$. The initial acceleration is $(1.75 - 0.98)\times10^6/10^5 = 7.7\unit{m/s^2}$, and it grows as the tanks empty.

Dividing by $m$ and integrating over the burn time $t_b$,

$$
\Delta v = v_\text{ex}\ln\frac{m_0}{m_f} - g\,t_b .
$$

The last term is the *gravity loss*. Here the rate of burning does matter. The first stage burns for $74\,400/500 = 149\unit{s}$, and in a purely vertical flight it would lose $9.81\times149 = 1.5\unit{km/s}$ of its $4.8$. Real rockets turn towards the horizontal early, which reduces the loss.

## Common mistakes and limits

- **"The rocket pushes against the air."** It pushes against its own exhaust, by [Newton's third law](newtons-laws.md). Air only hinders it, and rockets work best in a vacuum.
- **"A rocket cannot go faster than its exhaust."** It can, as soon as $m_0/m_f > e \approx 2.72$. The exhaust speed is relative to the rocket, and the last gas then moves forwards as seen from the ground.
- **Reading $m_f$ as the payload.** It is everything left at the end of the burn: payload, tanks, engines and unburnt propellant.
- **Forgetting the assumptions.** The equation assumes constant $v_\text{ex}$ and speeds far below that of light. In practice $v_\text{ex}$ rises somewhat as the outside pressure falls, and gravity, drag and steering are charged to $\Delta v$ as losses.

## Connections

This page is the main application of [variable-mass systems](variable-mass-systems.md) and rests on [conservation of momentum](conservation-of-momentum.md). The $\Delta v$ that a mission needs comes from [orbital energy](../gravitation-and-central-forces/orbital-energy.md) and [escape velocity](../gravitation-and-central-forces/escape-velocity.md). A [gravitational slingshot](center-of-mass-frame.md) is a way to gain speed without paying this price.
