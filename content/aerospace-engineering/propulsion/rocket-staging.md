---
id: aerospace-engineering/propulsion/rocket-staging
title: "Rocket staging"
summary: "Why single stages struggle to reach orbit, mass ratios and structural fractions, and how to share velocity between stages."
prerequisites: [mechanics/newtonian-dynamics/rocket-equation, aerospace-engineering/propulsion/rocket-engines]
tags: [rockets, staging, mass-ratio, launch-vehicles]
aliases: [razzo multistadio, stadi di un razzo]
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
references:
  - title: "Multistage rocket"
    author: Wikipedia contributors
    url: https://en.wikipedia.org/wiki/Multistage_rocket
    license: CC-BY-SA-4.0
    note: "Checked: structural ratio, mass ratio (after converting its different payload ratio), product of payload ratios, equal velocity for similar stages, diminishing returns. No optimum formula there."
---
Imagine crossing a desert with water in heavy steel cans. If you keep every empty can on your back, much of the water you drink serves to carry empty cans. If you drop each can when it is finished, the same water takes you further. A rocket has the same problem with its tanks and engines. **Staging** means building the rocket as a stack of smaller rockets and dropping each one when its propellant is used up. It does not give the engines more energy. It stops the remaining propellant from accelerating mass that no longer has a use.

## Mass bookkeeping for one stage

A rocket stage starts its burn with total mass $m_0$, made of three parts, all in $\mathrm{kg}$: propellant $m_p$, structure $m_s$ (tanks, engines, everything dropped with them) and the load $m_L$ carried on top. For a lower stage, the load includes all the stages above it. Three dimensionless ratios describe it:

$$
\varepsilon = \frac{m_s}{m_s + m_p}, \qquad \lambda = \frac{m_L}{m_0}, \qquad r = \frac{m_0}{m_0 - m_p} .
$$

Here $\varepsilon$ is the **structural fraction** of the stage alone, $\lambda$ is its **payload ratio** and $r$ is the **mass ratio**. Textbooks define these ratios in several ways, so check the definition before using a table.

By the [rocket equation](../../mechanics/newtonian-dynamics/rocket-equation.md), a stage with constant exhaust speed $c$ (in $\mathrm{m/s}$) gains $\Delta v = c\ln r$ when external forces are left out. To connect $r$ with the other two ratios, note that the stage without its load has mass $(1 - \lambda)m_0$, of which the fraction $\varepsilon$ is structure. The mass at burnout is load plus structure:

$$
\frac1r = \lambda + \varepsilon(1 - \lambda) = \varepsilon + (1-\varepsilon)\lambda .
$$

Solve for $\lambda$ and use $1/r = e^{-\Delta v/c}$:

$$
\lambda = \frac{e^{-\Delta v/c} - \varepsilon}{1 - \varepsilon} .
$$

This is the payload that one stage can carry, as a fraction of its initial mass.

## Why one stage struggles

The payload ratio must be positive, so $e^{-\Delta v/c} > \varepsilon$, or

$$
\Delta v < c\ln\frac1\varepsilon .
$$

A stage with no load at all cannot exceed this speed, **however large it is**. Making the rocket bigger at the same $\varepsilon$ changes nothing.

Reaching a low orbit takes about $9.4\unit{km/s}$, losses to gravity and drag included. Take $c = 3.5\unit{km/s}$ and $\varepsilon = 0.10$. The limit is $3.5\ln10 = 8.06\unit{km/s}$: this stage cannot reach orbit even empty. With a lighter structure, $\varepsilon = 0.06$, the limit is $9.85\unit{km/s}$ and orbit is possible, but the payload ratio is only $0.9\,\%$. At $\varepsilon = 0.05$ it is $1.9\,\%$, about twice as much. A single stage to orbit is therefore not forbidden by physics. It has a payload that is a small difference between two larger numbers, and a small excess of structural mass can remove it completely.

## Several stages

The load of stage 1 is the whole of stage 2 with its own load, and so on. The final payload divided by the launch mass is a product, while the velocity gains add up:

$$
\pi = \lambda_1\lambda_2\cdots\lambda_n, \qquad \Delta v = \sum_{i=1}^{n} c_i\ln r_i .
$$

Take first $n$ stages with the same $c$ and $\varepsilon$. Each then gives $\Delta v/n$, as shown in the next section, and

$$
\pi_n = \left(\frac{e^{-\Delta v/(nc)} - \varepsilon}{1-\varepsilon}\right)^{n} .
$$

For $\Delta v = 9.4\unit{km/s}$, $c = 3.5\unit{km/s}$ and $\varepsilon = 0.10$:

| Stages $n$ | Payload fraction $\pi_n$ |
|---|---|
| 1 | impossible |
| 2 | 3.20 % |
| 3 | 4.03 % |
| 4 | 4.35 % |
| 10 | 4.81 % |

The first separation changes the result from impossible to useful. Later ones bring less and less. For many stages, $e^{-\Delta v/(nc)} \approx 1 - \Delta v/(nc)$, each factor becomes $1 - \frac{\Delta v}{nc(1-\varepsilon)}$, and the product tends to

$$
\pi_\infty = \exp\left(-\frac{\Delta v}{c(1-\varepsilon)}\right) = 5.06\,\% .
$$

This is a rocket that throws away its structure continuously. Every real separation adds engines, connections and a possible failure, and small stages usually have a larger $\varepsilon$, so designers stop after a few stages.

![Left: payload as a percentage of launch mass against the velocity change, for one, two and three equal stages with exhaust speed 3.5 km/s and structural fraction 0.10, and for the limit of very many stages; the scale is logarithmic. Right: payload of a two-stage rocket reaching 9.4 km/s against the velocity given by the first stage. Dashed: equal stages. Solid: a first stage with exhaust speed 3.0 km/s and structural fraction 0.07, under a second stage with 4.4 km/s and 0.10. Dots mark the best share.](../../../figures/aerospace-engineering/propulsion/staging-payload-fraction.svg)

## How to share the velocity

Let $\Delta v_i$ be the gain of stage $i$. We want the largest $\pi$ for a fixed sum of the $\Delta v_i$. It is easier to maximise $\ln\pi = \sum\ln\lambda_i$, because each term depends on one $\Delta v_i$. From the formula for $\lambda$,

$$
\frac{\dd\ln\lambda_i}{\dd\Delta v_i} = -\frac{1}{c_i}\,\frac{e^{-\Delta v_i/c_i}}{e^{-\Delta v_i/c_i} - \varepsilon_i} = -\frac{1}{c_i(1 - \varepsilon_ir_i)} .
$$

This is the relative loss of payload for each extra metre per second asked of stage $i$. If it were larger for one stage than for another, moving some velocity to the other would increase the payload. At the best share the losses are therefore equal, which is the condition of [Lagrange multipliers](../../analysis/variational-and-asymptotic-methods/lagrange-multipliers.md):

$$
c_1(1 - \varepsilon_1r_1) = c_2(1 - \varepsilon_2r_2) = \cdots = c_n(1 - \varepsilon_nr_n) .
$$

It is a maximum, because each slope becomes steeper as $\Delta v_i$ grows. For identical stages the condition gives equal $r_i$, hence **equal velocity gains**. Equal gains do not mean equal masses: each stage is smaller than the one below it by the same factor $\lambda$.

For different stages, more velocity goes to the one with the higher exhaust speed or the lighter structure. Take $c_1 = 3.0\unit{km/s}$, $\varepsilon_1 = 0.07$, $c_2 = 4.4\unit{km/s}$ and $\varepsilon_2 = 0.10$. The best share is $2.86\unit{km/s}$ from the first stage and $6.54\unit{km/s}$ from the second, with $\pi = 4.76\,\%$. An equal split would give $4.04\,\%$. The right-hand panel shows that the maximum is flat, so a designer can move away from it a little at low cost.

## Worked example

A payload of $5.0\unit{t}$ must gain $9.4\unit{km/s}$ with two identical-technology stages, $c = 3.5\unit{km/s}$ and $\varepsilon = 0.10$. Each stage gives $4.7\unit{km/s}$.

1. Mass ratio: $r = e^{4.7/3.5} = 3.83$, so $1/r = 0.261$.
2. Payload ratio: $\lambda = (0.261 - 0.10)/0.90 = 0.179$.
3. Second stage with payload: $5.0/0.179 = 27.9\unit{t}$. The stage itself is $22.9\unit{t}$: $2.3\unit{t}$ of structure and $20.6\unit{t}$ of propellant.
4. Launch mass: $27.9/0.179 = 156\unit{t}$. The first stage is $128.1\unit{t}$: $12.8\unit{t}$ of structure and $115.3\unit{t}$ of propellant.

**Check.** At first-stage burnout the mass is $156.1 - 115.3 = 40.7\unit{t}$ from unrounded values, and $3.5\ln(156.1/40.7) = 4.70\unit{km/s}$, as required.

**Without separation.** If the same rocket kept its first stage attached, its final mass would be $5.0 + 2.3 + 12.8 = 20.1\unit{t}$ and it would gain $3.5\ln(156.1/20.1) = 7.17\unit{km/s}$. Dropping $12.8\unit{t}$ at the right moment is worth $2.2\unit{km/s}$.

## Checks

**Dimensions.** The ratios $\varepsilon$, $\lambda$, $r$ are pure numbers, and $\Delta v/c$ is a ratio of velocities, so the exponentials make sense.

**No structure.** If $\varepsilon = 0$, then $\pi_n = e^{-\Delta v/c}$ for every $n$. With no dead mass there is nothing to drop, and staging brings no advantage.

**Small velocity.** For $\Delta v \ll c$ all curves in the left-hand panel approach one another: staging matters when $\Delta v$ is well above $c$.

## Common mistakes and limits

- **"The stages give more thrust or energy."** Staging helps even when every stage burns the same propellant with the same exhaust speed. The gain comes from the mass left behind.
- **Adding payload ratios.** Velocities add, payload ratios multiply.
- **Measuring $\varepsilon$ against the total mass.** Here it refers to the stage without its load. Using $m_s/m_0$ in the same formulas gives wrong results.
- **Ignoring losses.** The formulas treat $\Delta v$ as a fixed budget. In reality gravity and drag losses depend on thrust and trajectory, and so on the split itself. The first stage also works in air, where $c$ is lower.
- **Least mass is not least cost.** A first stage that is recovered keeps propellant for landing and carries extra equipment, which lowers the payload but can still be worthwhile.
- **Boosters.** Stages that burn side by side need a mean exhaust speed for the common phase.

## Connections

The page builds on the [rocket equation](../../mechanics/newtonian-dynamics/rocket-equation.md), while $c$ and thrust come from [rocket engines](rocket-engines.md). Upper stages can use the large area ratios described in [converging-diverging nozzles](converging-diverging-nozzles.md). Once in orbit, the remaining $\Delta v$ is spent in [orbital manoeuvres](../spaceflight/orbital-manoeuvres.md). [Electric propulsion](electric-propulsion.md) attacks the same exponential from the other side, by raising $c$.
