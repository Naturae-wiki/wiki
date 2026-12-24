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
A copper bar joins a hot body to a cold one. Energy enters at one end and leaves at the other, joule for joule, and the bar itself never changes. Entropy behaves differently: more of it comes out of the cold end than went in at the hot end. The difference was not carried from anywhere. It was *made* inside the bar. **Entropy production** is the rate at which this happens, and it is the most precise measure of how irreversible a process is. The picture to keep in mind is a bank account that earns interest: deposits and withdrawals move money across the counter, but the balance also grows by itself. For entropy, the second law says that the interest is never negative.

## The global balance

The entropy $S$ of a body, in $\mathrm{J/K}$, changes for two reasons:

$$
\frac{\dd S}{\dd t} = \frac{\dd_eS}{\dd t} + \frac{\dd_iS}{\dd t}, \qquad \frac{\dd_iS}{\dd t} \ge 0 .
$$

- $\dd_eS$ is *exchanged* with the surroundings and can have either sign. For a closed system that absorbs heat $\delta Q$ through a boundary at temperature $T$, $\dd_eS = \delta Q/T$.
- $\dd_iS$ is *produced internally*. It is zero for a reversible process and positive for any other.

This is the [Clausius inequality](../second-law/clausius-inequality.md) in the form of a rate: over a cycle $S$ returns to its value, so $\oint\delta Q/T = -\oint\dd_iS \le 0$. In a **steady state** $\dd S/\dd t = 0$, and the body must get rid of entropy as fast as it makes it.

## The local balance

If the body is in [local equilibrium](local-equilibrium.md), the same accounts can be kept at every point. Let $s$ now be the entropy per unit *volume*, in $\mathrm{J/(m^3\,K)}$, and $\vec J_s$ the **entropy flux**, the entropy crossing a unit area per second, in $\mathrm{W/(m^2\,K)}$. For a body at rest,

$$
\frac{\partial s}{\partial t} + \nabla\cdot\vec J_s = \sigma, \qquad \sigma \ge 0 .
$$

The **entropy production** $\sigma$ is the entropy created per unit volume and time, in $\mathrm{W/(m^3\,K)}$. Integrating over the whole volume and using the [divergence theorem](../../geometry/vector-and-tensor-calculus/divergence-theorem.md) turns the flux term into a flow through the surface and recovers the global balance, with $\dd_iS/\dd t = \int\sigma\,\dd V$.

The local law says more than the global one. It forbids entropy from being destroyed here even if more is created over there.

## Deriving it for heat conduction

Take a solid at rest, with energy density $u$ in $\mathrm{J/m^3}$ and heat flux $\vec q$ in $\mathrm{W/m^2}$.

**Step 1: energy.** Energy is conserved, so it accumulates only where more flows in than out: $\partial u/\partial t = -\nabla\cdot\vec q$.

**Step 2: local equilibrium.** At fixed volume $\dd s = \dd u/T$, hence

$$
\frac{\partial s}{\partial t} = \frac1T\frac{\partial u}{\partial t} = -\frac1T\,\nabla\cdot\vec q .
$$

**Step 3: separate flow from source.** The product rule gives $\nabla\cdot(\vec q/T) = (1/T)\nabla\cdot\vec q + \vec q\cdot\nabla(1/T)$. Therefore

$$
\frac{\partial s}{\partial t} + \nabla\cdot\left(\frac{\vec q}{T}\right) = \vec q\cdot\nabla\left(\frac1T\right) .
$$

Comparing with the balance, we read off

$$
\vec J_s = \frac{\vec q}{T}, \qquad \sigma = \vec q\cdot\nabla\left(\frac1T\right) = -\frac{\vec q\cdot\nabla T}{T^2} .
$$

**Step 4: the material.** With Fourier's law from [thermal conduction](../temperature-and-heat/thermal-conduction.md), $\vec q = -k\nabla T$, where $k$ is the thermal conductivity,

$$
\sigma = \frac{k\,|\nabla T|^2}{T^2} \ge 0 .
$$

The second law therefore requires $k \ge 0$: when conduction is the only process, heat flows down the temperature gradient, never up.

**Dimensional check.** $\mathrm{W/(m\,K)}\times\mathrm{(K/m)^2}/\mathrm{K^2} = \mathrm{W/(m^3\,K)}$, as it should be.

## Worked example: a copper bar

A bar with $k = 400\unit{W/(m\,K)}$, cross-section $A = 1\unit{cm^2}$ and length $2\unit{cm}$ joins bodies at $350$ and $300\unit{K}$. The gradient is $50/0.02 = 2500\unit{K/m}$ and the power $P = 400\times10^{-4}\times2500 = 100\unit{W}$.

**From the ends.** Entropy enters at the rate $100/350 = 0.286\unit{W/K}$ and leaves at $100/300 = 0.333\unit{W/K}$. In the steady state the difference is what is produced:

$$
P\left(\frac1{T_c} - \frac1{T_h}\right) = 0.0476\unit{W/K} .
$$

**From the inside.** The local formula gives $\sigma = 400\times2500^2/T^2$: $2.04\times10^4\unit{W/(m^3\,K)}$ at the hot end and $2.78\times10^4$ at the cold end. Integrate over the volume, with $T$ falling uniformly from $T_h$ to $T_c$ along $x$:

$$
\int_0^\ell\frac{kA}{T^2}\left(\frac{\dd T}{\dd x}\right)^2\dd x = -P\int_{T_h}^{T_c}\frac{\dd T}{T^2} = P\left(\frac1{T_c} - \frac1{T_h}\right) .
$$

The two routes agree. The figure follows the entropy current $P/T$ along the bar: it swells steadily as the temperature falls.

![Top: a copper bar carries 100 W from 350 K to 300 K. The energy current is the same at both ends, while the entropy current grows from 0.286 to 0.333 W/K. Bottom: the entropy current P/T at each point of the bar. The shaded rise above the dashed line is entropy produced inside.](../../../figures/thermodynamics/irreversible-thermodynamics/entropy-current-along-bar.svg)

**What it costs.** Multiply by the lower temperature: $300\unit{K}\times0.0476\unit{W/K} = 14.3\unit{W}$. This is exactly the power that a Carnot engine would have extracted from the same $100\unit{W}$, since $1 - 300/350 = 14.3\,\%$. Entropy production is lost opportunity, measured in watts per kelvin.

## Other processes

When several processes occur together, each adds a term of the same shape, a flux times the force that drives it. Diffusion shows how. If particles also flow, with $n$ particles per unit volume, chemical potential $\mu$ per particle and particle flux $\vec J$, then $T\,\dd s = \dd u - \mu\,\dd n$ and $\partial n/\partial t = -\nabla\cdot\vec J$. Repeating steps 2 and 3, with $\vec J_u$ the total energy flux,

$$
\sigma = \vec J_u\cdot\nabla\left(\frac1T\right) - \vec J\cdot\nabla\left(\frac\mu T\right), \qquad \vec J_s = \frac{\vec J_u - \mu\vec J}{T} .
$$

| Process | Flux | Force |
|---|---|---|
| heat conduction | heat flux $\vec q$ (with diffusion, $\vec J_u$) | $\nabla(1/T)$ |
| diffusion | particle flux $\vec J$ | $-\nabla(\mu/T)$ |
| electric conduction | current density $\vec j$ | $\vec E/T$ |
| chemical reaction | reaction rate per unit volume | affinity $\mathcal A/T$ |
| viscous flow | shear stress | velocity gradient $/T$ |

In electric conduction, for instance, $\sigma = \vec j\cdot\vec E/T$ is the Joule heat per unit volume over the temperature. A resistor at $300\unit{K}$ that dissipates $1\unit{W}$ produces $3.3\unit{mW/K}$. The affinity $\mathcal A$ is defined in [chemical equilibrium](../open-and-chemical-systems/chemical-equilibrium.md).

## Common mistakes

- **"Steady state means no entropy production."** The bar is steady and produces entropy all the time. What stays constant is the entropy it *contains*.
- **"The entropy of a system can never fall."** It can, if it exports more than it produces. A cooling cup of tea does so. Only $\dd_iS$ has a definite sign.
- **Treating the entropy flux as conserved.** The heat flux through the bar is the same at each section; $\vec q/T$ is not.
- **Dropping the minus sign.** $\nabla(1/T) = -\nabla T/T^2$ points towards the *cold* side, along the heat flux, so the product is positive.

**Limits.** The derivation needs local equilibrium. In the limit $\nabla T \to 0$ at fixed power, which requires an ever better conductor or a wider bar, $\sigma \to 0$ and the transfer becomes reversible.

## Connections

This page rests on [local equilibrium](local-equilibrium.md); the finite version, with total changes in place of rates, is in [entropy change in irreversible processes](../second-law/entropy-change-in-irreversible-processes.md). The table above is the starting point of [fluxes and forces](fluxes-and-forces.md), where each flux is related to the forces, and [minimum entropy production](minimum-entropy-production.md) asks when the steady state is the state that produces least.
