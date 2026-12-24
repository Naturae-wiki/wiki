---
id: fluid-dynamics/instabilities-and-turbulence/kolmogorov-cascade
title: Kolmogorov cascade
summary: "Turbulent energy transferred from large to small scales, giving the universal five-thirds spectrum."
prerequisites: [fluid-dynamics/instabilities-and-turbulence/transition-to-turbulence]
tags: [fluid-dynamics, turbulence, energy-cascade, spectrum, dimensional-analysis]
aliases: [cascata di Kolmogorov, cascata di energia, legge dei cinque terzi]
references:
  - title: "Turbulence"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Turbulence"
    license: "CC-BY-SA-4.0"
    note: "Energy cascade, Kolmogorov's hypotheses of 1941 (small-scale isotropy, dependence on viscosity and dissipation rate), inertial range, -5/3 spectrum, intermittency at high orders."
  - title: "Energy cascade"
    author: "Wikipedia contributors"
    url: "https://en.wikipedia.org/wiki/Energy_cascade"
    license: "CC-BY-SA-4.0"
    note: "Richardson's 1922 description of whirls passing energy down to viscosity, inertial subrange between large and dissipative scales, observed spectrum constant C = 1.5."
status: ai-draft
generated_by: claude-opus-5-6
reviews: []
---

Stir coffee with one slow turn of the spoon and pour in a little milk. The spoon makes one swirl a few centimetres wide, yet within a second or two the milk is drawn into threads as fine as a hair. Nobody made the thin threads: the large swirl broke up into smaller ones, and these into smaller ones still. Turbulence works like this everywhere, from a cup to a storm. In 1941 Andrei Kolmogorov found that, whatever does the stirring, the way energy is shared among the sizes should be nearly the same.

## The idea in words

Energy enters a turbulent flow at the size of whatever stirs it: a spoon, a mountain, the width of a pipe. Eddies of that size are far too large for friction to matter. They are unstable, and they pass their energy to smaller eddies. These are still too large for friction, and they pass it on. The chain ends at a size so small that viscosity can turn the motion into heat.

Think of a staircase of fountains, in which water runs from one basin into the next. In a steady state the same amount of water passes every basin each second. The flow is set by the tap at the top. The drain at the bottom does not decide how much leaves, only at which level the staircase ends. This is the **energy cascade**. Lewis Richardson had described the passage from large whirls to smaller and smaller ones, down to viscosity, in 1922.

## The budget of energy

Take an incompressible fluid of kinematic viscosity $\nu$ in a statistically steady turbulent state. Let $\vec u$ be the departure of the velocity from its mean, and angle brackets an average. As shown in [transition to turbulence](transition-to-turbulence.md), the nonlinear term of the equations neither makes nor destroys the total energy of the fluctuations. In a steady state, the power that they receive is therefore equal to the one that friction destroys. Per unit mass this **dissipation rate** is

$$
\varepsilon = \nu\sum_{ij}\left\langle\left(\frac{\partial u_i}{\partial x_j}\right)^2\right\rangle ,
$$

in $\mathrm{W/kg = m^2/s^3}$. (This form holds when the statistics are the same everywhere, or nearly so at small scales.)

How large is $\varepsilon$? The big eddies, of size $L$ and typical velocity $u$, have energy of order $u^2$ per unit mass and give it up in about one turnover, a time $L/u$. So

$$
\varepsilon \sim \frac{u^3}{L} .
$$

Viscosity does not appear. This is an estimate supported by experiments, not a theorem: at high Reynolds number the factor of proportionality is of order 1 and becomes nearly independent of $\nu$. If viscosity is lowered, the gradients grow until friction again destroys all that arrives.

## The scales

Consider eddies of an intermediate size $\ell$, much smaller than $L$, with typical velocity $u_\ell$. Kolmogorov assumed that after many steps they have forgotten how the fluid was stirred: they are *statistically isotropic*, with no preferred direction, and know the large scales only through the power $\varepsilon$ that flows through them. If viscosity does not yet matter, $u_\ell$ can depend only on $\varepsilon$ and $\ell$. The only combination with the units of velocity is

$$
u_\ell \sim (\varepsilon\ell)^{1/3} .
$$

This is the same as saying that $u_\ell^3/\ell = \varepsilon$ at every step. The time of turnover is $\ell/u_\ell \sim \varepsilon^{-1/3}\ell^{2/3}$, shorter and shorter for small eddies. If sizes are halved at each step, the times form a geometric series with ratio $2^{-2/3} = 0.63$. Its sum is only $2.7$ times the first term. The whole descent, however many steps it has, lasts a few turnovers of the largest eddies.

**Where it ends.** The Reynolds number of the eddies, $u_\ell\ell/\nu = \varepsilon^{1/3}\ell^{4/3}/\nu$, decreases with $\ell$. Friction takes over when it is about 1. This defines the **Kolmogorov length**

$$
\ell_\text{K} = \left(\frac{\nu^3}{\varepsilon}\right)^{1/4},
$$

often written $\eta$. It is an order of magnitude: friction is already felt by larger eddies. In the model spectrum of the figure, half of the dissipation occurs at wavelengths above about $19\,\ell_\text{K}$. The corresponding velocity is $(\nu\varepsilon)^{1/4}$ and the time $(\nu/\varepsilon)^{1/2}$. Insert $\varepsilon = u^3/L$, and let $\mathrm{Re} = uL/\nu$ be the [Reynolds number](../viscous-fluids/reynolds-number.md) of the large eddies:

$$
\frac{L}{\ell_\text{K}} = \left(\frac{\varepsilon L^4}{\nu^3}\right)^{1/4} = \left(\frac{u^3L^3}{\nu^3}\right)^{1/4} = \mathrm{Re}^{3/4} .
$$

The sizes between the two, $\ell_\text{K} \ll \ell \ll L$, form the **inertial range**.

## The five-thirds law

An eddy of size $\ell$ corresponds to a wavenumber $k \sim 2\pi/\ell$, in $\mathrm{rad/m}$. The **energy spectrum** $E(k)$ says how the energy per unit mass is divided:

$$
\int_0^\infty E(k)\,\dd k = \tfrac12\left\langle u^2\right\rangle ,
$$

so $E(k)$ is in $\mathrm{m^3/s^2}$. In the inertial range it can depend only on $\varepsilon$ and $k$. Let $E = C\,\varepsilon^ak^b$, with $C$ a pure number, and compare the units.

- Seconds: $-2 = -3a$, so $a = \tfrac23$.
- Metres: $3 = 2a - b$, so $b = \tfrac43 - 3 = -\tfrac53$.

$$
E(k) = C\,\varepsilon^{2/3}k^{-5/3} .
$$

This is the **five-thirds law**. Dimensional analysis cannot give $C$. Experiments give about $1.5$, similar in very different flows. If viscosity is also allowed to matter, still with $k \gg 1/L$, the same reasoning gives $E = \varepsilon^{2/3}k^{-5/3}F(k\ell_\text{K})$, with one function $F$ for all flows. It tends to $C$ for small arguments and falls very steeply for arguments of order 1.

![Left: sketch of the cascade; eddies of half the size take over the same power at each step, until viscosity turns it into heat. Right: model spectra at two Reynolds numbers. In Kolmogorov units the small scales fall on one curve. Raising the Reynolds number only extends the straight part, of slope minus five thirds, towards large scales](../../../figures/fluid-dynamics/instabilities-and-turbulence/energy-cascade-and-spectrum.svg)

**Where the energy is, and where it is lost.** Suppose that the law holds from a wavenumber $k_0$ up. The energy beyond $k$ is $\int_k^\infty E\,\dd k' = \tfrac32C\varepsilon^{2/3}k^{-2/3}$. The share in eddies more than ten times smaller than the largest is thus $10^{-2/3} = 22$ per cent. Friction, on the other hand, acts on gradients. For isotropic turbulence $\varepsilon = 2\nu\int k^2E\,\dd k$, whose integrand grows as $k^{1/3}$ in the inertial range. The big eddies hold the energy, and the small ones destroy it.

## Worked examples

**Wind.** Near the ground let $u = 1.0\unit{m/s}$ and $L = 100\unit{m}$, with $\nu = 1.5\times10^{-5}\unit{m^2/s}$. Then

- $\varepsilon \approx u^3/L = 0.010\unit{W/kg}$. All of it becomes heat, but it would warm the air by only $0.04\unit{K}$ in an hour.
- $\mathrm{Re} = 6.7\times10^6$ and $L/\ell_\text{K} = \mathrm{Re}^{3/4} = 1.3\times10^5$.
- $\ell_\text{K} = 0.76\unit{mm}$. Eddies of this smallest size turn in about $0.04\unit{s}$, while the largest take $100\unit{s}$.
- Between two points $1\unit{m}$ apart the velocities typically differ by $(\varepsilon\ell)^{1/3} = 0.2\unit{m/s}$.

**The price of computing it.** A simulation that resolves everything needs points about $\ell_\text{K}$ apart in three dimensions, some $\mathrm{Re}^{9/4} = 2\times10^{15}$ of them for this wind. This is why turbulence is usually *modelled*.

**The cup.** With $u = 0.10\unit{m/s}$, $L = 3\unit{cm}$ and $\nu = 1.0\times10^{-6}\unit{m^2/s}$, $\varepsilon \approx 0.033\unit{W/kg}$ and $\ell_\text{K} = 0.07\unit{mm}$. The large eddies turn in $0.3\unit{s}$. Here $\mathrm{Re}$ is only $3000$, too low for a clear inertial range, so these are rough figures.

## Checks

- **Dimensions.** $\varepsilon^{2/3}k^{-5/3}$ is in $\mathrm{(m^2/s^3)^{2/3}\,m^{5/3} = m^{4/3 + 5/3}\,s^{-2} = m^3/s^2}$.
- **Consistency.** The energy near $k \sim 1/\ell$ is of order $kE(k) \sim \varepsilon^{2/3}\ell^{2/3} = u_\ell^2$, as found for the eddies.
- **Low Reynolds number.** For $\mathrm{Re} \sim 1$, $\ell_\text{K} \sim L$: there is no room for a cascade.
- **Frictionless limit.** As $\nu \to 0$ at fixed $u$ and $L$, $\ell_\text{K} \to 0$ but $\varepsilon$ stays finite. The limit is not the same as a fluid with $\nu = 0$ from the outset and smooth flow.

## How exact is it?

The hypotheses were a bold guess, and they are not quite right. Dissipation is not spread evenly: at any moment it is concentrated in thin, scattered regions, a property called **intermittency**. The scaling $u_\ell \sim (\varepsilon\ell)^{1/3}$ would make the mean of the $n$-th power of the velocity difference grow as $\ell^{n/3}$. For $n = 3$, and the velocity component along the line joining the two points, this follows from the equations of motion, given isotropy and finite dissipation. For $n = 2$, which corresponds to the spectrum, the deviation is small. For large $n$ it is clear: for $n = 6$ measurements give an exponent of about $1.8$ instead of $2$.

## Common mistakes and limits

- **Looking for the law at every wavenumber.** It needs $1/L \ll k \ll 1/\ell_\text{K}$. The large eddies depend on the particular flow and are not universal.
- **Thinking that friction controls the rate of dissipation.** It controls the *size* at which dissipation occurs. The rate is set by the large eddies.
- **Taking eddies as separate objects.** They are a way of speaking of motions with a certain range of $k$. The transfer is an average: at a given place and moment energy may also pass from small to large.
- **Applying it to two-dimensional flow.** There vortex tubes cannot be stretched, and energy tends to go towards *larger* scales. Strong rotation, density layers and magnetic fields also change the picture.
- **Comparing constants without care.** A probe that measures one component along one line gives a spectrum with the same slope but a constant of about $0.5$.

## Connections

The page starts where the [transition to turbulence](transition-to-turbulence.md) ends. In three dimensions, the stretching of vortex tubes described with *vorticity* is one of the main mechanisms of the transfer. The universality of small scales is the basis of *turbulence modeling*: large-eddy simulation computes the large eddies and replaces the small ones by a simple drain of energy. The spectrum is the *Fourier* description of a random velocity field, and similar cascades are studied in plasmas and in waves on the sea.
