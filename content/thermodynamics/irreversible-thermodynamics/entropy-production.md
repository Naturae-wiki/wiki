---
id: thermodynamics/irreversible-thermodynamics/entropy-production
title: "Entropy production"
summary: "The local entropy balance and the positive entropy production rate."
prerequisites: [thermodynamics/irreversible-thermodynamics/local-equilibrium]
tags: [thermodynamics, non-equilibrium, entropy]
aliases: [produzione di entropia]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
In a system out of equilibrium, entropy changes for two reasons: it flows in and out across the boundaries, and it is **produced** inside by irreversible processes. The second law states that the production is never negative.

## Global balance

For any system,

$$
\frac{\dd S}{\dd t} = \frac{\dd_eS}{\dd t} + \frac{\dd_iS}{\dd t}, \qquad \frac{\dd_iS}{\dd t} \ge 0
$$

$\dd_eS$ is exchanged with the surroundings (for heat $\delta Q$ at boundary temperature $T$, $\dd_eS = \delta Q/T$) and can have either sign. $\dd_iS$ is produced internally and is zero only for reversible processes. This is the [Clausius inequality](../second-law/clausius-inequality.md) in rate form.

## Local balance

With [local equilibrium](local-equilibrium.md), the entropy density $s$ obeys

$$
\frac{\partial s}{\partial t} + \nabla\cdot\vec J_s = \sigma, \qquad \sigma \ge 0
$$

where $\vec J_s$ is the entropy flux and $\sigma$ the **entropy production per unit volume and time**.

## Heat conduction

For pure heat conduction with heat flux $\vec q$, the entropy flux is $\vec J_s = \vec q/T$, and combining energy conservation with $\dd s = \dd u/T$ gives

$$
\sigma = \vec q\cdot\nabla\left(\frac1T\right) = -\frac{\vec q\cdot\nabla T}{T^2}
$$

With [Fourier's law](../temperature-and-heat/thermal-conduction.md) $\vec q = -k\nabla T$:

$$
\sigma = \frac{k\,|\nabla T|^2}{T^2} \ge 0
$$

The second law requires $k \ge 0$: heat flows down the temperature gradient.

**Example.** A copper bar ($k = 400\unit{W/(m\,K)}$) carries $100\unit{W}$ through a cross-section of $1\unit{cm^2}$ between $350$ and $300\unit{K}$. The entropy produced per second is $P(1/T_c - 1/T_h) = 100\cdot(1/300 - 1/350) \approx 0.048\unit{W/K}$.

## Other processes

Each irreversible process contributes a term of the form (flux) × (force):

| Process | Flux | Force |
|---|---|---|
| heat conduction | heat flux $\vec q$ | $\nabla(1/T)$ |
| diffusion | particle flux $\vec J_i$ | $-\nabla(\mu_i/T)$ |
| electric conduction | current density $\vec j$ | $\vec E/T$ |
| chemical reaction | reaction rate $\dot\xi$ | affinity $\mathcal A/T$ |
| viscous flow | momentum flux | velocity gradients $/T$ |

This structure is the starting point of [fluxes and forces](fluxes-and-forces.md).
