---
id: plasma-physics/magnetohydrodynamics/magnetic-reconnection
title: Magnetic reconnection
summary: "Rearrangement of magnetic field topology that converts magnetic energy into heat and kinetic energy."
prerequisites: [plasma-physics/magnetohydrodynamics/frozen-in-flux]
tags: [plasma-physics, plasma, magnetohydrodynamics, magnetic-reconnection, current-sheet, solar-flares]
aliases: [riconnessione magnetica, modello di Sweet-Parker]
references:
- title: Magnetic reconnection
  author: Wikipedia contributors
  url: https://en.wikipedia.org/wiki/Magnetic_reconnection
  license: CC-BY-SA-4.0
  note: Checked the origin of the Sweet–Parker model (1956) and its assumptions, Petschek (1964), and that uniform resistivity gives long sheets unless it is locally enhanced.
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Twist a rubber band and it stores energy. As long as the rubber cannot be cut, much of that energy stays trapped, because untwisting would require the strands to pass through one another. Magnetic field lines in a perfectly conducting plasma are in the same situation: they are frozen into the fluid, and two lines can never exchange partners. The solar corona is so good a conductor that its field can be wound up for days. Then, within minutes, a flare releases the energy. Somewhere the lines must have been cut and joined in a new way.

This is **magnetic reconnection**. Two bundles of plasma carrying opposite fields are pressed together. Between them forms a thin sheet of intense current, where the frozen-in law fails. A line from above and a line from below merge at the centre of the sheet and separate as two new lines, sharply bent. Their tension snaps them outwards, like the elastic of a catapult, and the plasma goes with them. The failure is confined to a tiny region, but it changes the connections, and hence the energy, of the whole field.

## What must fail, and where

Take a two-dimensional field in the $xy$ plane, written with a flux function $A(x,y,t)$ (in $\mathrm{T\,m}$):

$$
B_x=\frac{\partial A}{\partial y},\qquad B_y=-\frac{\partial A}{\partial x} .
$$

Then $\vec B\cdot\nabla A=0$, so each field line is a curve of constant $A$. Faraday's law reads $\partial_tA=-E_z$ when $E_z$ is the electric field along the ignorable direction (a function of time alone is absorbed in $A$). Ohm's law of resistive MHD, $\vec E+\vec u\times\vec B=\eta\vec J$, with $\vec u$ the flow velocity, $\eta$ the resistivity and $\vec J$ the current density, has the $z$ component $E_z+u_xB_y-u_yB_x=\eta J_z$. Inserting the derivatives of $A$,

$$
\frac{\partial A}{\partial t}+\vec u\cdot\nabla A=-\eta J_z .
$$

With $\eta=0$ each parcel keeps its value of $A$, and so its field line: this is the [frozen-in theorem](frozen-in-flux.md) again. At a point where $\vec B=0$, an **X-point** where two field lines cross, $\nabla A=0$ and the flow term vanishes whatever $\vec u$ is. There

$$
\frac{\partial A}{\partial t}=-E_z=-\eta J_z .
$$

$E_z$ at the X-point is the flux reconnected per unit time and per unit length along $z$, in $\mathrm{V/m=Wb/(s\,m)}$. This is the **reconnection rate**. It is zero in ideal MHD. The question is how large it can be when $\eta$ is tiny.

## The Sweet–Parker layer

Peter Sweet and Eugene Parker answered it in the late 1950s with a simple balance. **Assumptions:** steady two-dimensional flow, incompressible plasma of density $\rho$, uniform resistivity, no viscosity, no field along $z$, equal fields $\pm B$ on the two sides. The layer has half-length $L$ and half-thickness $\delta\ll L$. Plasma enters at speed $u_\text{in}$ from above and below and leaves at $u_\text{out}$ through the two ends.

**Mass.** What enters through the faces leaves through the ends: $4Lu_\text{in}=4\delta u_\text{out}$, so

$$
u_\text{in}L=u_\text{out}\delta .
$$

**Ohm's law.** In a steady state $\nabla\times\vec E=0$, and in two dimensions $E_z$ is uniform. Outside the layer the current is negligible and $E_z=u_\text{in}B$ in size. At the centre the flow vanishes and $E_z=\eta J_z$, with $J_z\approx B/(\mu_0\delta)$ from Ampère's law. Equating the two, with $\eta_m=\eta/\mu_0$ the magnetic diffusivity,

$$
u_\text{in}=\frac{\eta_m}{\delta} .
$$

The layer has the thickness at which diffusion outwards balances the flow inwards.

**Momentum.** Across the layer the total pressure $p+B^2/2\mu_0$ is uniform, because the inflow is slow. The pressure at the centre, where $B=0$, therefore exceeds the outside pressure $p_0$ by $B^2/2\mu_0$. If the plasma leaves at pressure $p_0$, this excess accelerates it along the layer, and Bernoulli's relation gives $\frac12\rho u_\text{out}^2=B^2/2\mu_0$, so

$$
u_\text{out}=\frac{B}{\sqrt{\mu_0\rho}}=v_A,
$$

the **Alfvén speed**. (The tension of the bent lines has been left out; it gives a push of the same order, so $v_A$ should be read as the right scale, not an exact value.)

**Result.** Multiply the first two relations: $u_\text{in}^2=\eta_mv_A/L$. With the **Lundquist number** $S=Lv_A/\eta_m$,

$$
\frac{u_\text{in}}{v_A}=\frac{\delta}{L}=\frac1{\sqrt S} .
$$

**Energy.** Electromagnetic energy enters each unit of area at the rate $E_zB/\mu_0=u_\text{in}B^2/\mu_0$, in all $4Lu_\text{in}B^2/\mu_0$ per unit length along $z$. Kinetic energy leaves at the rate $4\delta v_A\cdot\frac12\rho v_A^2=4Lu_\text{in}\,B^2/2\mu_0$, which is half. In this model the other half becomes thermal energy: reconnection makes jets and heat in comparable amounts.

![Left: field lines (thin, with arrows) around a current sheet (grey, thickness exaggerated), traced in an exact field. Lines pointing right above and left below are carried in, reconnect in the sheet and leave at the ends as sharply bent lines; thick arrows show the flow. Right: inflow speed in units of the Alfvén speed against the Lundquist number, on logarithmic scales. The Sweet–Parker rate falls steadily, Petschek's maximum estimate (dashed) hardly at all; the dotted and thin solid lines are the approximate levels found in simulations with plasmoids and without collisions](../../../figures/plasma-physics/magnetohydrodynamics/reconnection-layer-and-rates.svg)

## Worked example: a solar flare

Use the coronal plasma of the earlier pages: hydrogen with $n=10^{15}\unit{m^{-3}}$, $B=0.01\unit{T}$, $T=10^6\unit{K}$ and $\eta_m=1.0\unit{m^2/s}$, on a scale $L=10^7\unit{m}$.

- $v_A=6.9\times10^6\unit{m/s}$, so a wave crosses in $L/v_A=1.4\unit{s}$. The Lundquist number is $S\approx7\times10^{13}$.
- **Pure diffusion** takes $L^2/\eta_m=10^{14}\unit{s}$, three million years.
- **Sweet–Parker:** $u_\text{in}=v_A/\sqrt S=0.83\unit{m/s}$, and the field is used up in $L/u_\text{in}=1.2\times10^7\unit{s}$, about $140$ days. This is an enormous improvement, the geometric mean of the two other times, but a flare lasts minutes to hours.
- **Energy available:** $B^2/2\mu_0=40\unit{J/m^3}$. In a volume $L^3$ this is $4\times10^{22}\unit{J}$. Shared among the ions it is about $250\unit{keV}$ each, some two thousand times their mean thermal energy $\frac32k_BT=0.13\unit{keV}$.

The numbers also show what is wrong. The layer would be $\delta=L/\sqrt S=1.2\unit{m}$ thick, thinner than the ion skin depth $d_i=7.2\unit{m}$, below which resistive MHD no longer holds. The current $B/(\mu_0\delta)$ would need electrons moving at $4\times10^7\unit{m/s}$, faster than their thermal speed. The model predicts a layer in which it cannot be valid.

## Faster reconnection

The bottleneck is the shape: all the plasma must squeeze out through a slot of width $\delta$. The faster models open the slot or make it shorter.

- **Petschek (1964)** made the diffusion region short and let most of the plasma be turned and accelerated by slow shocks spreading from its ends. The estimated maximum rate, about $\pi/(8\ln S)$, depends only weakly on $S$: $0.012$ in the example. In simulations with uniform resistivity this solution is not sustained and the layer lengthens again. A resistivity enhanced locally allows it.
- **Plasmoids.** For $S$ above about $10^4$ the long Sweet–Parker sheet is itself unstable. It breaks into a chain of magnetic islands separated by short, thin sheets. Two-dimensional resistive simulations then give an average rate of about $0.01\,v_AB$, almost independent of $S$.
- **Collisionless reconnection.** When $\delta$ falls below $d_i$, ions and electrons decouple, and electron inertia and the electron pressure tensor, not collisions, break the frozen-in law. Many simulations give rates of order $0.1\,v_AB$.

At a rate of $0.01$ the coronal field is consumed in $L/(0.01v_A)=145\unit{s}$, and at $0.1$ in $14\unit{s}$. These are fast enough. What starts reconnection after a long quiet build-up is a harder question.

## Worked example: the Earth's magnetic tail

On the night side of the Earth two regions of opposite field face each other. Take $B=20\unit{nT}$ and $n=10^5\unit{m^{-3}}$ as illustrative values. Then $v_A=1.4\times10^6\unit{m/s}$ and $d_i=720\unit{km}$. Collisions are practically absent, so use the rate $0.1$:

$$
E_z=0.1\,v_AB=2.8\times10^{-3}\unit{V/m} .
$$

A proton leaving at $v_A$ has an energy $\frac12m_pv_A^2=9.9\unit{keV}$, of the same order as the energies, some keV, of the electrons that light up the aurora.

## Checks

- **Dimensions.** $\eta_m/\delta$ is $\mathrm{(m^2/s)/m=m/s}$, and $v_AB$ is $\mathrm{(m/s)\,T=V/m}$.
- **Perfect conductor.** As $S\to\infty$ the Sweet–Parker rate vanishes, as the frozen-in theorem demands.
- **Poor conductor.** For $S\sim1$, $\delta\sim L$: there is no thin layer, only ordinary diffusion in a time $L^2/\eta_m$.

## Common mistakes and limits

- **Imagining that field lines are physically cut.** What changes is which plasma elements are joined by a line. $\vec B$ stays smooth and $\nabla\cdot\vec B=0$ throughout.
- **Placing the energy release at the X-point.** The diffusion region is tiny. Most of the energy is released where the bent lines accelerate the plasma, over a much larger region.
- **Assuming that more resistivity is all that is needed.** Diffusion alone is slow. It is the flow that keeps the layer thin and feeds it.
- **Taking the two-dimensional picture as general.** In three dimensions reconnection can take place without a null of $\vec B$, wherever $\vec E$ has a component along $\vec B$ in a localised region.
- **Confusing the local rate with the global one.** $B$ and $v_A$ must be taken just outside the layer, where they may differ from their distant values.

## Connections

The page describes how [frozen-in flux](frozen-in-flux.md) fails, using the resistive term of the [MHD equations](mhd-equations.md). Outflow at $v_A$ is the same tension that drives *Alfven waves*. In a tokamak, reconnection takes the form of *tearing modes*, among the *MHD instabilities* that resistivity permits. At the edge of *planetary magnetospheres* it lets solar wind plasma and energy in. In *dynamo theory* it, or plain diffusion, must rearrange the folded field for the growth to be lasting.
