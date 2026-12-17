---
id: thermodynamics/kinetic-theory-of-gases/mean-free-path-of-gas-molecules
title: "Mean free path"
summary: "The average distance between collisions, lambda = 1/(sqrt 2 n sigma)."
prerequisites: [thermodynamics/kinetic-theory-of-gases/molecular-model-of-an-ideal-gas]
tags: [kinetic-theory, collisions, transport]
aliases: [cammino libero medio]
status: ai-draft
generated_by: claude-opus-5-5
reviews: []
---
Molecules in a gas move fast but do not get far in a straight line: they collide with each other constantly. The average distance travelled between collisions is the **mean free path** $\lambda$.

## Estimate

Model molecules as spheres of diameter $d$. A molecule collides with any other whose centre comes within $d$ of its path: it sweeps out a cylinder of cross-section $\sigma = \pi d^2$. In travelling a distance $L$ it sweeps a volume $\sigma L$, containing $n\sigma L$ molecules ($n = N/V$). Setting this to one collision gives $\lambda = 1/(n\sigma)$. Taking into account that the other molecules also move (the relative speed is on average $\sqrt2$ times the speed),

$$
\lambda = \frac{1}{\sqrt2\,n\pi d^2} = \frac{k_\text{B}T}{\sqrt2\,\pi d^2p}
$$

![A molecule's path through a gas is a zig-zag of straight segments of average length $\lambda$; it collides with any molecule whose centre lies within the cylinder of radius $d$ around its path.](../../../figures/thermodynamics/kinetic-theory-of-gases/mean-free-path.svg)

## Numbers

Air at room conditions: $n \approx 2.5\times10^{25}\unit{m^{-3}}$, $d \approx 0.37\unit{nm}$, so $\lambda \approx 66\unit{nm}$, about 200 molecular diameters. With $\bar v \approx 470\unit{m/s}$ the collision frequency is $\bar v/\lambda \approx 7\times10^9\unit{s^{-1}}$.

The mean free path is inversely proportional to pressure: in a laboratory vacuum of $10^{-4}\unit{Pa}$ it is about $70\unit{m}$, larger than the chamber, so molecules travel from wall to wall without colliding (the molecular-flow regime used for evaporating thin films).

## Diffusion

Because each step is random in direction, a molecule wanders as in a random walk: after $N$ collisions its typical distance from the start is $\lambda\sqrt N$, not $\lambda N$. This is why a smell spreads across a still room in minutes, not milliseconds, even though molecules move at hundreds of metres per second. The diffusion coefficient is of order $D \sim \frac13\lambda\bar v \approx 10^{-5}\unit{m^2/s}$ for air.

## Transport properties

The mean free path sets the scale of the transport coefficients of gases, all of which kinetic theory estimates as $\frac13\lambda\bar v$ times a quantity per unit volume: the viscosity $\eta \sim \frac13\rho\lambda\bar v$ and the thermal conductivity $k \sim \frac13\rho c_V\lambda\bar v$. A surprising prediction of Maxwell, confirmed experimentally, is that the viscosity of a gas does **not** depend on its pressure: $\rho \propto p$ while $\lambda \propto 1/p$.
