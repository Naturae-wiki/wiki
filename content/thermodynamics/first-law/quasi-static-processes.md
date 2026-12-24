---
id: thermodynamics/first-law/quasi-static-processes
title: "Quasi-static processes"
summary: "Processes made of a succession of equilibrium states, and reversible versus irreversible processes."
prerequisites: [thermodynamics/temperature-and-heat/thermodynamic-systems-and-states]
tags: [thermodynamics, processes, reversibility]
aliases: [trasformazioni quasistatiche, processi quasistatici]
references:
  - title: "Quasistatic process"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Quasistatic_process"
    license: "CC-BY-SA-4.0"
    note: "Definition, relation to reversibility, and the two examples of slow but irreversible processes."
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Rest a brick on the piston of a cylinder of gas and the piston drops, bounces and finally settles. In between, the gas is a mess of sound waves and eddies: it has no single pressure, and no point on a $p$–$V$ diagram represents it. Now put the same load on as sand, one grain at a time. Each grain moves the piston by a hair, the gas settles at once, and at every moment it has a definite pressure and temperature. The second way is a **quasi-static process**: a change so gradual that the system passes through a sequence of equilibrium states. The idea matters because almost every formula in thermodynamics, beginning with work as the area under a curve, silently assumes it.

## Definition

[State variables](../temperature-and-heat/thermodynamic-systems-and-states.md) such as the pressure $p$ and the temperature $T$ describe a whole system only when it is in equilibrium. A process is quasi-static when the system stays arbitrarily close to equilibrium throughout. It can then be drawn as a continuous curve on a $p$–$V$ diagram, and the equation of state holds at each point of it. A sudden process has well-defined end points, but no curve joins them.

"Gradual" is relative. Every system has a **relaxation time** $\tau_\text{rel}$, the time it needs to settle after a small disturbance. If the change takes a time $t_\text{proc}$, the condition is

$$
t_\text{proc} \gg \tau_\text{rel} .
$$

A real quasi-static process is an idealised limit, like a frictionless surface: never exact, often excellent.

## How slow is slow enough?

Pressure evens out at the speed of sound. In a container of size $\ell$ this takes $\tau_\text{rel} \sim \ell/c$, with $c = 343\unit{m/s}$ in air at room temperature: $29\unit{\mu s}$ for $1\unit{cm}$.

We can also estimate the error. A piston moving at speed $v$ into a gas of density $\rho$ sends out a sound wave whose excess pressure is $\Delta p = \rho cv$. Since $c^2 = \gamma p/\rho$, where $\gamma$ is the ratio of the specific heats ($1.4$ for air),

$$
\frac{\Delta p}{p} = \frac{\rho cv}{p} = \gamma\,\frac vc .
$$

The pressure on the piston differs from the equilibrium value by a fraction of order $v/c$. The piston of a car engine with a stroke of $86\unit{mm}$ at $3000$ revolutions per minute covers two strokes in $0.020\unit{s}$, so its mean speed is $8.6\unit{m/s}$ and the error is about $1.4\times8.6/343 = 3.5\%$. An engine that looks furiously fast to us is slow for the gas.

Temperature is a different matter. Heat spreads through still air by diffusion, in a time of order $\ell^2/D$ with $D \approx 2.1\times10^{-5}\unit{m^2/s}$: about $5\unit{s}$ for $1\unit{cm}$. So the compression stroke is quasi-static for pressure but far too quick for heat to leave. It is close to an [adiabatic process](adiabatic-process.md), not an [isothermal](isothermal-process.md) one.

## Worked example: from a brick to sand

Take $n = 1\unit{mol}$ of ideal gas at $T = 300\unit{K}$, kept at that temperature by a large bath. The load on the piston raises the external pressure from $p_1 = 1\unit{bar}$ to $2p_1$ in $N$ equal steps, so after step $i$ it is $p_i = p_1(1 + i/N)$. After each step we wait for the gas to settle at $V_i = RT/p_i$.

**Compression.** During step $i$ the external pressure is constant at $p_i$, so the work done on the gas is

$$
p_i\,(V_{i-1} - V_i) = RT\left(\frac{p_i}{p_{i-1}} - 1\right) = \frac{RT}{N + i - 1}.
$$

**Expansion.** Now remove the weights one at a time. When the pressure drops from $p_i$ to $p_{i-1}$, the gas pushes back the external pressure $p_{i-1}$, and the work recovered is

$$
p_{i-1}\,(V_{i-1} - V_i) = RT\left(1 - \frac{p_{i-1}}{p_i}\right) = \frac{RT}{N + i}.
$$

**The loss.** Sum over $i$ from $1$ to $N$ and subtract. All terms cancel except the first of the first sum and the last of the second:

$$
W_\text{lost} = RT\left(\frac1N - \frac1{2N}\right) = \frac{RT}{2N}.
$$

With $RT = 2494\unit{J}$:

| Steps $N$ | Spent (J) | Recovered (J) | Lost (J) |
|---|---|---|---|
| $1$ | $2494$ | $1247$ | $1247$ |
| $4$ | $1894$ | $1583$ | $312$ |
| $100$ | $1735$ | $1723$ | $12$ |
| $\infty$ | $1729$ | $1729$ | $0$ |

The common limit is $RT\ln2 = 1729\unit{J}$, the area under the isotherm.

![Left: external pressure against volume when one mole of gas at 300 K is compressed from 1 to 2 bar by one weight (dashed) or by four (solid steps); the more steps, the closer to the isotherm. Right: work spent on compression (circles) and recovered on expansion (squares) against the number of weights. Both approach RT ln 2, and the gap between them is RT/2N.](../../../figures/thermodynamics/first-law/work-in-steps.svg)

After the round trip the gas is back where it started, so its [internal energy](internal-energy.md) is unchanged and the lost work has gone into the bath as heat. The bath's [entropy](../second-law/entropy.md) has grown by $W_\text{lost}/T = R/2N$. With one brick this is $4.2\unit{J/K}$; with sand it tends to zero. **Check:** the loss is positive for every finite $N$, never negative, as the second law demands.

## Reversible and irreversible processes

A process is **reversible** if an infinitesimal change in the conditions can make it run backwards, returning both the system *and its surroundings* to their initial states. The sand experiment, in the limit, is reversible: remove a grain instead of adding one and the gas retraces its path, giving all the work back.

A reversible process must be quasi-static, since any departure from equilibrium settles by itself in one direction only. The converse is false. Two examples of processes that are slow yet irreversible:

- **A piston with friction, pushed slowly.** The gas goes through equilibrium states, but on the way back friction opposes the motion again. Work is lost both ways, however slowly the piston moves.
- **Heat leaking slowly through a poor conductor** from a hot body to a cold one. Each body stays in equilibrium internally, but the two are at different temperatures, and heat will not flow back.

So a reversible process needs two things: it is quasi-static, *and* nothing is dissipated. That rules out friction, heat flow across a finite temperature difference, [free expansion](free-expansion.md) and mixing.

All real processes are irreversible to some degree. Reversible ones are worth studying because they set the limits: between given states and with surroundings at a single temperature, they deliver the most work, as the table shows for one case.

## Common mistakes

- **"Quasi-static means reversible."** Reversible implies quasi-static, not the other way round.
- **"Slow means quasi-static."** Gas seeping through a tiny hole into a vacuum may take hours, and each vessel may be nearly in equilibrium, but the gas as a whole is not: the two pressures differ.
- **Drawing a curve for a sudden process.** Only the end points exist. In the figure the steps show the *external* pressure, not the state of the gas between two settled points.
- **Using $W = \int p\,\dd V$ with the gas pressure for a sudden change.** In that case the external pressure must be used, as in the example.
- **"State functions cannot be computed for irreversible processes."** They can: choose any quasi-static path between the same end states.

## Connections

This page builds on [thermodynamic systems and states](../temperature-and-heat/thermodynamic-systems-and-states.md). It is the assumption behind [thermodynamic work](thermodynamic-work.md) and the standard [ideal gas processes](ideal-gas-processes.md). Reversible cycles lead to the [Carnot cycle](../second-law/carnot-cycle.md) and its efficiency limit, and [entropy and irreversibility](../second-law/entropy-and-irreversibility.md) turns the lost work of this page into a general measure.
